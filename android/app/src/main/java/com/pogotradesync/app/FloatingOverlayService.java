package com.pogotradesync.app;

import android.app.Activity;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.Service;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.ServiceInfo;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.graphics.PixelFormat;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.hardware.display.DisplayManager;
import android.hardware.display.VirtualDisplay;
import android.media.Image;
import android.media.ImageReader;
import android.media.projection.MediaProjection;
import android.media.projection.MediaProjectionManager;
import android.os.Build;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.IBinder;
import android.os.Looper;
import android.os.SystemClock;
import android.text.Editable;
import android.text.InputType;
import android.text.TextWatcher;
import android.util.DisplayMetrics;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowManager;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;
import androidx.core.app.NotificationCompat;
import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Native Android floating overlay (PokeGenie-style) that hovers over Pokémon GO:
 * - Draggable team-colored "IV" / "XXL" bubble
 * - Battery-optimized on-demand capture: VirtualDisplay surface is detached (null) while idle
 *   (0 fps, 0 GPU mirroring) and attached ONLY for ~200ms during an active scan, with continuous
 *   background draining via OnImageAvailableListener so frames are ALWAYS fresh (never stale!).
 * - Auto-detects Pokémon GO's XXL badge (unchecked if not read), detects leader occlusion
 *   (e.g. Candela covering height digits) and surfaces explicit warnings, with zero hardcoded
 *   default Pokémon values.
 */
public class FloatingOverlayService extends Service {

    public static final String ACTION_START = "com.pogotradesync.app.OVERLAY_START";
    public static final String ACTION_STOP = "com.pogotradesync.app.OVERLAY_STOP";
    public static final String ACTION_UPDATE_CONFIG = "com.pogotradesync.app.OVERLAY_CONFIG";
    public static final String ACTION_SET_PROJECTION = "com.pogotradesync.app.OVERLAY_PROJECTION";

    private static final String CHANNEL_ID = "pogo-overlay-service";
    private static final int NOTIFICATION_ID = 4401;
    private static final String PREFS_OVERLAY_UI = "pogo_overlay_ui_prefs";
    private static final String KEY_BUBBLE_X = "bubble_pos_x";
    private static final String KEY_BUBBLE_Y = "bubble_pos_y";

    private static final String[] SUPERSCRIPTS = {"⁰", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸", "⁹"};
    private static final String[] CIRCLED = {
        "⓪", "①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨", "⑩", "⑪", "⑫", "⑬", "⑭", "⑮"
    };

    private static final float BUBBLE_IDLE_ALPHA = 0.82f;
    private static final long CHAIN_POLL_INTERVAL_MS = 600L;
    private static final long CHAIN_TIMEOUT_MS = 15_000L;

    public static volatile boolean isRunning = false;
    public static volatile boolean hasProjection = false;

    private WindowManager windowManager;
    private FrameLayout bubbleView;
    private TextView bubbleModeBadge;
    private WindowManager.LayoutParams bubbleParams;
    private View panelView;
    private WindowManager.LayoutParams panelParams;
    private View chainBannerView;
    private int savedPanelX = Integer.MIN_VALUE;
    private int savedPanelY = -1;
    private boolean compactMode = false;
    private boolean showAdvancedInputs = false;
    private boolean showHistoryDrawer = false;
    // "scanner" (compact bottom PokeGenie-style) vs "menu" (Game Turbo / Telegram quick menu)
    private String surfaceViewMode = "scanner";
    private final OverlayScanHistory scanHistory = new OverlayScanHistory();

    // 1-tap auto-chained XXL polling state (reuses single MediaProjection, 600ms ticks, 15s max)
    private boolean xxlChainActive = false;
    private boolean xxlChainNeedsIv = false;
    private long xxlChainDeadlineMs = 0L;
    private boolean xxlChainTickInFlight = false;
    private AppraisalScanner.ScanResult xxlChainPendingIv = null;
    private int xxlChainIvConfirmAttempts = 0;
    private final Runnable xxlChainPollRunnable = this::runXxlChainPollTick;

    private MediaProjection mediaProjection;
    private ImageReader persistentReader;
    private VirtualDisplay persistentVirtualDisplay;
    private HandlerThread captureThread;
    private Handler captureHandler;
    private int captureWidth = 0;
    private int captureHeight = 0;
    private final Handler mainHandler = new Handler(Looper.getMainLooper());

    private volatile boolean captureRequested = false;
    private volatile long captureNotBeforeMs = 0L;
    private boolean captureInProgress = false;

    private final Runnable captureTimeoutRunnable = () -> {
        captureRequested = false;
        captureInProgress = false;
        detachCaptureSurfaceAsync();
        restoreBubbleVisible();
        openFloatingPanel(
            null,
            "No llegó imagen nueva de pantalla. Toca 'Escanear' de nuevo o reactiva el permiso OCR en la app.",
            true
        );
    };

    // Active overlay mode ("iv", "xxl", or "catch")
    private String activeTab = "iv";

    // Rename config
    private String ivStyle = "superscript";
    private String tickSymbol = "✓";
    private int level40Threshold = 40;
    private int level50Threshold = 50;
    private int maxLength = 12;
    private String teamColor = "mystic";

    // Current scanned/edited Pokémon state — starts completely EMPTY (no Garchomp defaults!)
    private String currentSpecies = "";
    private int currentAtk = 0;
    private int currentDef = 0;
    private int currentSta = 0;
    private int currentLevel = 25;
    private boolean hasIvData = false;

    // XXL Showcase state — starts completely EMPTY & unchecked
    private double currentHeightM = 0.0;
    private double currentWeightKg = 0.0;
    private boolean currentIsXxl = false;
    private boolean currentBuddyMode = false;

    // Experimental Catch-Screen IV Estimator state
    private int currentCatchCp = 0;
    private CatchRingScanner.RingResult currentRing = CatchRingScanner.RingResult.none();
    private double currentBallMult = 1.0; // 1.0 Poké, 1.5 Super, 2.0 Ultra
    private boolean currentWeatherBoost = false;
    // v3.1.0 Raid/Research fixed-level mode (15 = Research, 20 = Raid default, 25 = Weather Raid)
    private boolean catchRaidMode = true;
    private int catchFixedLevel = 20;
    private OverlayTop5Store.EvalResult lastTop5Eval = null;
    private String lastAutoCopiedText = "";
    private String lastRawNickname = null;
    private FriendshipOcrParser.FriendshipScanResult lastFriendshipScan = null;
    private PostcardVivillonResolver.PostcardResult lastPostcardScan = null;

    // Last clean scan cache — links Normal Screen <-> Appraisal Screen of the SAME Pokémon
    // by EITHER species name OR CP (handles renamed Pokémon like "XXL 1072" seamlessly!)
    private int lastCleanCp = 0;
    private String lastCleanSpecies = "";
    private double lastCleanHeightM = 0.0;
    private double lastCleanWeightKg = 0.0;
    private boolean lastCleanIsXxl = false;
    private boolean lastCleanHasIv = false;
    private int lastCleanAtk = 0;
    private int lastCleanDef = 0;
    private int lastCleanSta = 0;
    private long lastCleanTimeMs = 0L;
    private TextView activeWarnBoxRef = null;

    @Override
    public void onCreate() {
        super.onCreate();
        ShowcaseCalculator.ensureLoaded(this);
        CatchIvEstimator.ensureLoaded(this);
        PvpQuickRank.ensureLoaded(this);
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        if (intent == null) return START_NOT_STICKY;
        String action = intent.getAction();

        if (ACTION_STOP.equals(action)) {
            stopSelf();
            return START_NOT_STICKY;
        }

        readConfigExtras(intent);

        if (ACTION_SET_PROJECTION.equals(action)) {
            int resultCode = intent.getIntExtra("resultCode", Activity.RESULT_CANCELED);
            Intent data = intent.getParcelableExtra("resultData");
            if (resultCode == Activity.RESULT_OK && data != null) {
                startForegroundWithType(true);
                releaseProjectionResources();
                MediaProjectionManager mpm = (MediaProjectionManager) getSystemService(MEDIA_PROJECTION_SERVICE);
                mediaProjection = mpm.getMediaProjection(resultCode, data);
                if (mediaProjection != null) {
                    mediaProjection.registerCallback(new MediaProjection.Callback() {
                        @Override
                        public void onStop() {
                            releaseProjectionResources();
                        }
                    }, mainHandler);
                    setupPersistentCapture();
                }
                hasProjection = mediaProjection != null && persistentVirtualDisplay != null;
                String activeModeToast;
                if ("friendship".equals(activeTab)) {
                    activeModeToast = "Escáner de Amistad XP activado";
                } else if ("postcard".equals(activeTab)) {
                    activeModeToast = "Escáner de Postales Vivillon activado";
                } else if ("pvp".equals(activeTab)) {
                    activeModeToast = "Escáner PvP activado";
                } else if ("xxl".equals(activeTab)) {
                    activeModeToast = "Escáner de Exhibiciones XXL activado";
                } else if ("catch".equals(activeTab)) {
                    activeModeToast = "Escáner de Captura β activado";
                } else {
                    activeModeToast = "Escáner automático (IV · PvP · XXL) activado";
                }
                Toast.makeText(
                    this,
                    hasProjection
                        ? activeModeToast
                        : "No se pudo iniciar la captura de pantalla",
                    Toast.LENGTH_SHORT
                ).show();
            }
            return START_NOT_STICKY;
        }

        if (ACTION_UPDATE_CONFIG.equals(action)) {
            refreshBubbleAppearance();
            return START_NOT_STICKY;
        }

        // ACTION_START
        startForegroundWithType(hasProjection);
        if (bubbleView == null) {
            createFloatingBubble();
        } else {
            refreshBubbleAppearance();
        }
        isRunning = true;
        return START_NOT_STICKY;
    }

    private void readConfigExtras(Intent intent) {
        if (intent.hasExtra("ivStyle")) ivStyle = intent.getStringExtra("ivStyle");
        if (intent.hasExtra("tickSymbol")) tickSymbol = intent.getStringExtra("tickSymbol");
        if (intent.hasExtra("level40Threshold")) level40Threshold = intent.getIntExtra("level40Threshold", 40);
        if (intent.hasExtra("level50Threshold")) level50Threshold = intent.getIntExtra("level50Threshold", 50);
        if (intent.hasExtra("maxLength")) maxLength = intent.getIntExtra("maxLength", 12);
        if (intent.hasExtra("defaultSpecies")) {
            String sp = intent.getStringExtra("defaultSpecies");
            if (sp != null && !sp.trim().isEmpty()) {
                currentSpecies = sp.trim();
            }
        }
        if (intent.hasExtra("team")) {
            String t = intent.getStringExtra("team");
            if (t != null && !t.isEmpty()) teamColor = t;
        }
        if (intent.hasExtra("initialTab")) {
            String tab = intent.getStringExtra("initialTab");
            if ("xxl".equals(tab) || "iv".equals(tab) || "pvp".equals(tab) || "catch".equals(tab) || "friendship".equals(tab) || "postcard".equals(tab)) {
                activeTab = tab;
            }
        }
        if (intent.hasExtra("defaultHeightM")) {
            double h = intent.getDoubleExtra("defaultHeightM", -1.0);
            if (h > 0) currentHeightM = h;
        }
        if (intent.hasExtra("defaultWeightKg")) {
            double w = intent.getDoubleExtra("defaultWeightKg", -1.0);
            if (w > 0) currentWeightKg = w;
        }
        if (intent.hasExtra("defaultIsXxl")) {
            currentIsXxl = intent.getBooleanExtra("defaultIsXxl", false);
        }
    }

    private void startForegroundWithType(boolean withMediaProjection) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel ch = new NotificationChannel(
                CHANNEL_ID,
                "Botón flotante IV + XXL",
                NotificationManager.IMPORTANCE_LOW
            );
            NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            nm.createNotificationChannel(ch);
        }

        Notification notif = new NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("TradeSync PG · Flotante IV + XXL activo")
            .setContentText("Toca el logo flotante sobre Pokémon GO para evaluar IVs, PvP o XXL")
            .setSmallIcon(R.mipmap.ic_launcher)
            .setOngoing(true)
            .build();

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            int fgsType = withMediaProjection
                ? (ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE | ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PROJECTION)
                : ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE;
            startForeground(NOTIFICATION_ID, notif, fgsType);
        } else if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q && withMediaProjection) {
            startForeground(NOTIFICATION_ID, notif, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PROJECTION);
        } else {
            startForeground(NOTIFICATION_ID, notif);
        }
    }

    private int getTeamPrimaryColor() {
        if ("valor".equals(teamColor)) return Color.parseColor("#F23F43");
        if ("instinct".equals(teamColor)) return Color.parseColor("#F0B232");
        return Color.parseColor("#5865F2");
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private void createFloatingBubble() {
        windowManager = (WindowManager) getSystemService(WINDOW_SERVICE);

        // ~10% smaller bubble (50dp vs 56dp) with lower idle opacity
        int size = dp(50);
        FrameLayout container = new FrameLayout(this);
        container.setElevation(dp(6));
        container.setAlpha(BUBBLE_IDLE_ALPHA);

        // Official TradeSync PG App Logo inside circular floating bubble
        ImageView logoImg = new ImageView(this);
        logoImg.setImageResource(R.mipmap.ic_launcher_round);
        logoImg.setScaleType(ImageView.ScaleType.CENTER_CROP);
        int inset = dp(3);
        FrameLayout.LayoutParams imgLp = new FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.MATCH_PARENT,
            FrameLayout.LayoutParams.MATCH_PARENT
        );
        imgLp.setMargins(inset, inset, inset, inset);
        logoImg.setLayoutParams(imgLp);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.LOLLIPOP) {
            logoImg.setClipToOutline(true);
            logoImg.setOutlineProvider(new android.view.ViewOutlineProvider() {
                @Override
                public void getOutline(View view, android.graphics.Outline outline) {
                    outline.setOval(0, 0, view.getWidth(), view.getHeight());
                }
            });
        }
        container.addView(logoImg);

        // Compact bottom-right mode badge (IV / XXL / PC)
        TextView badge = new TextView(this);
        badge.setTextColor(Color.WHITE);
        badge.setTextSize(8.5f);
        badge.setTypeface(Typeface.DEFAULT_BOLD);
        badge.setGravity(Gravity.CENTER);
        badge.setPadding(dp(4), dp(1), dp(4), dp(1));
        FrameLayout.LayoutParams badgeLp = new FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.WRAP_CONTENT,
            FrameLayout.LayoutParams.WRAP_CONTENT,
            Gravity.BOTTOM | Gravity.END
        );
        badge.setLayoutParams(badgeLp);
        container.addView(badge);
        bubbleModeBadge = badge;

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;

        bubbleParams = new WindowManager.LayoutParams(
            size,
            size,
            type,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,
            PixelFormat.TRANSLUCENT
        );
        bubbleParams.gravity = Gravity.TOP | Gravity.START;
        int[] savedPos = loadSavedBubblePosition(size);
        bubbleParams.x = savedPos[0];
        bubbleParams.y = savedPos[1];

        container.setOnTouchListener(new View.OnTouchListener() {
            private int initialX, initialY;
            private float initialTouchX, initialTouchY;
            private long downTime;

            @Override
            public boolean onTouch(View v, MotionEvent event) {
                switch (event.getAction()) {
                    case MotionEvent.ACTION_DOWN:
                        initialX = bubbleParams.x;
                        initialY = bubbleParams.y;
                        initialTouchX = event.getRawX();
                        initialTouchY = event.getRawY();
                        downTime = System.currentTimeMillis();
                        container.setAlpha(1.0f);
                        return true;
                    case MotionEvent.ACTION_MOVE:
                        bubbleParams.x = initialX + (int) (event.getRawX() - initialTouchX);
                        bubbleParams.y = initialY + (int) (event.getRawY() - initialTouchY);
                        if (windowManager != null && bubbleView != null) {
                            windowManager.updateViewLayout(bubbleView, bubbleParams);
                        }
                        return true;
                    case MotionEvent.ACTION_UP:
                        container.setAlpha(BUBBLE_IDLE_ALPHA);
                        float dx = Math.abs(event.getRawX() - initialTouchX);
                        float dy = Math.abs(event.getRawY() - initialTouchY);
                        long elapsed = System.currentTimeMillis() - downTime;
                        if (dx < dp(8) && dy < dp(8) && elapsed < 450) {
                            onBubbleTapped();
                        } else {
                            saveBubblePosition();
                        }
                        return true;
                }
                return false;
            }
        });

        bubbleView = container;
        refreshBubbleAppearance();
        windowManager.addView(bubbleView, bubbleParams);
    }

    private int[] loadSavedBubblePosition(int bubbleSize) {
        int defaultX = dp(12);
        int defaultY = dp(220);
        try {
            SharedPreferences prefs = getSharedPreferences(PREFS_OVERLAY_UI, MODE_PRIVATE);
            int x = prefs.getInt(KEY_BUBBLE_X, defaultX);
            int y = prefs.getInt(KEY_BUBBLE_Y, defaultY);
            DisplayMetrics dm = getResources().getDisplayMetrics();
            int maxX = Math.max(0, dm.widthPixels - bubbleSize);
            int maxY = Math.max(dp(24), dm.heightPixels - bubbleSize - dp(24));
            x = Math.max(0, Math.min(x, maxX));
            y = Math.max(dp(24), Math.min(y, maxY));
            return new int[]{x, y};
        } catch (Exception ignored) {
            return new int[]{defaultX, defaultY};
        }
    }

    private void saveBubblePosition() {
        if (bubbleParams == null) return;
        try {
            int bubbleSize = bubbleParams.width > 0 ? bubbleParams.width : dp(54);
            DisplayMetrics dm = getResources().getDisplayMetrics();
            int maxX = Math.max(0, dm.widthPixels - bubbleSize);
            int maxY = Math.max(dp(24), dm.heightPixels - bubbleSize - dp(24));
            int clampedX = Math.max(0, Math.min(bubbleParams.x, maxX));
            int clampedY = Math.max(dp(24), Math.min(bubbleParams.y, maxY));
            getSharedPreferences(PREFS_OVERLAY_UI, MODE_PRIVATE)
                .edit()
                .putInt(KEY_BUBBLE_X, clampedX)
                .putInt(KEY_BUBBLE_Y, clampedY)
                .apply();
        } catch (Exception ignored) {}
    }

    private void refreshBubbleAppearance() {
        if (bubbleView == null) return;
        boolean isXxlMode = "xxl".equals(activeTab);
        boolean isCatchMode = "catch".equals(activeTab);
        boolean isPvpMode = "pvp".equals(activeTab);
        boolean isFriendMode = "friendship".equals(activeTab);
        boolean isPostcardMode = "postcard".equals(activeTab);
        int ringColor = isXxlMode
            ? Color.parseColor("#F0B232")
            : (isCatchMode
                ? Color.parseColor("#23A55A")
                : (isPvpMode
                    ? Color.parseColor("#818CF8")
                    : (isPostcardMode
                        ? Color.parseColor("#38BDF8")
                        : (isFriendMode ? Color.parseColor("#34D399") : getTeamPrimaryColor()))));

        GradientDrawable ringBg = new GradientDrawable();
        ringBg.setShape(GradientDrawable.OVAL);
        ringBg.setColor(Color.parseColor("#181A22"));
        ringBg.setStroke(dp(2), ringColor);
        bubbleView.setBackground(ringBg);

        if (bubbleModeBadge != null) {
            String badgeLabel = isXxlMode
                ? "XXL"
                : (isCatchMode
                    ? "PC"
                    : (isPvpMode
                        ? "PvP"
                        : (isPostcardMode ? "VIV" : (isFriendMode ? "XP" : "IV"))));
            bubbleModeBadge.setText(badgeLabel);
            GradientDrawable badgeBg = new GradientDrawable();
            badgeBg.setColor(ringColor);
            badgeBg.setCornerRadius(dp(6));
            badgeBg.setStroke(dp(1), Color.parseColor("#181A22"));
            bubbleModeBadge.setBackground(badgeBg);
        }
    }

    private void restoreBubbleVisible() {
        if (bubbleView != null) {
            bubbleView.setAlpha(BUBBLE_IDLE_ALPHA);
            bubbleView.setVisibility(View.VISIBLE);
        }
    }

    private void onBubbleTapped() {
        if (xxlChainActive) {
            stopXxlAutoChain(false);
            openFloatingPanel(null, "Escaneo automático cancelado · paso 1/2 guardado en caché.", false);
            return;
        }
        if (captureInProgress) return;
        if (panelView != null) {
            closePanel();
            return;
        }
        if ("scanner".equals(surfaceViewMode)
            && mediaProjection != null
            && persistentVirtualDisplay != null
            && persistentReader != null) {
            captureAndScanThenOpenPanel();
        } else {
            openFloatingPanel(null, null, false);
        }
    }

    private void setupPersistentCapture() {
        if (mediaProjection == null) return;
        try {
            WindowManager wm = (WindowManager) getSystemService(WINDOW_SERVICE);
            DisplayMetrics dm = new DisplayMetrics();
            int density = getResources().getDisplayMetrics().densityDpi;
            int rawW;
            int rawH;
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && wm != null) {
                android.graphics.Rect bounds = wm.getMaximumWindowMetrics().getBounds();
                rawW = bounds.width();
                rawH = bounds.height();
            } else if (wm != null) {
                wm.getDefaultDisplay().getRealMetrics(dm);
                rawW = dm.widthPixels;
                rawH = dm.heightPixels;
                density = dm.densityDpi;
            } else {
                DisplayMetrics fallback = getResources().getDisplayMetrics();
                rawW = fallback.widthPixels;
                rawH = fallback.heightPixels;
            }

            // Cap capture width at 1080px to cut RAM/CPU/battery on QHD screens while keeping OCR & IV bars razor-sharp
            if (rawW > 1080) {
                float scale = 1080f / (float) rawW;
                captureWidth = 1080;
                captureHeight = Math.max(1, Math.round(rawH * scale));
                density = Math.max(120, Math.round(density * scale));
            } else {
                captureWidth = rawW;
                captureHeight = rawH;
            }

            captureThread = new HandlerThread("PoGOScreenCapture");
            captureThread.start();
            captureHandler = new Handler(captureThread.getLooper());

            persistentReader = ImageReader.newInstance(captureWidth, captureHeight, PixelFormat.RGBA_8888, 2);
            persistentReader.setOnImageAvailableListener(this::onImageAvailable, captureHandler);

            // Start with surface = null so SurfaceFlinger does ZERO mirroring & consumes ZERO battery when idle!
            persistentVirtualDisplay = mediaProjection.createVirtualDisplay(
                "PoGOScreenScanPersistent",
                captureWidth,
                captureHeight,
                density,
                DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR,
                null,
                null,
                captureHandler
            );
        } catch (Exception e) {
            releaseProjectionResources();
        }
    }

    private void onImageAvailable(ImageReader reader) {
        Image img = null;
        try {
            img = reader.acquireLatestImage();
            if (img == null) return;

            long now = SystemClock.uptimeMillis();
            if (!captureRequested || now < captureNotBeforeMs) {
                // Drain stale/pre-hide frame immediately so BufferQueue never blocks
                return;
            }

            captureRequested = false;
            mainHandler.removeCallbacks(captureTimeoutRunnable);
            mainHandler.removeCallbacks(staticFrameNudgeRunnable);

            final Bitmap bmp = imageToBitmap(img);

            // Detach surface immediately after grabbing 1 crisp frame -> 0% idle GPU/battery drain!
            detachCaptureSurfaceLocked();

            if (bmp == null) {
                mainHandler.post(() -> {
                    captureInProgress = false;
                    restoreBubbleVisible();
                    openFloatingPanel(null, "No se pudo leer la imagen capturada. Reintenta.", true);
                });
                return;
            }

            // Run pixel IV bar scan only on IV/PvP/XXL tabs, and catch-ring HSV scan only on Catch tab (saves CPU & battery)
            final boolean isSocialTab = "friendship".equals(activeTab) || "postcard".equals(activeTab);
            final AppraisalScanner.ScanResult ivRes =
                ("catch".equals(activeTab) || isSocialTab)
                    ? new AppraisalScanner.ScanResult(false, 0, 0, 0)
                    : AppraisalScanner.scanAppraisalBitmap(bmp);
            final CatchRingScanner.RingResult ringRes =
                "catch".equals(activeTab)
                    ? CatchRingScanner.scanEncounterBitmap(bmp)
                    : CatchRingScanner.RingResult.none();

            mainHandler.post(() -> {
                restoreBubbleVisible();
                if (xxlChainActive && xxlChainTickInFlight) {
                    handleXxlChainFrame(bmp, ivRes);
                } else {
                    runOcrAndShowResult(bmp, ivRes, ringRes);
                }
            });
        } catch (Exception ignored) {
            // Keep service resilient
        } finally {
            if (img != null) {
                try { img.close(); } catch (Exception ignored) {}
            }
        }
    }

    private Bitmap imageToBitmap(Image img) {
        try {
            Image.Plane[] planes = img.getPlanes();
            ByteBuffer buffer = planes[0].getBuffer();
            int pixelStride = planes[0].getPixelStride();
            int rowStride = planes[0].getRowStride();
            int rowPadding = rowStride - pixelStride * captureWidth;
            int paddedWidth = captureWidth + (rowPadding / pixelStride);
            Bitmap padded = Bitmap.createBitmap(paddedWidth, captureHeight, Bitmap.Config.ARGB_8888);
            padded.copyPixelsFromBuffer(buffer);
            if (paddedWidth != captureWidth) {
                Bitmap cropped = Bitmap.createBitmap(padded, 0, 0, captureWidth, captureHeight);
                padded.recycle();
                return cropped;
            }
            return padded;
        } catch (Exception ignored) {
            return null;
        }
    }

    private void detachCaptureSurfaceLocked() {
        if (persistentVirtualDisplay != null) {
            try {
                persistentVirtualDisplay.setSurface(null);
            } catch (Exception ignored) {}
        }
    }

    private void detachCaptureSurfaceAsync() {
        if (captureHandler != null) {
            captureHandler.post(this::detachCaptureSurfaceLocked);
        } else {
            detachCaptureSurfaceLocked();
        }
    }

    private void releaseProjectionResources() {
        stopXxlAutoChain(false);
        captureRequested = false;
        captureInProgress = false;
        mainHandler.removeCallbacks(captureTimeoutRunnable);
        mainHandler.removeCallbacks(staticFrameNudgeRunnable);

        if (persistentVirtualDisplay != null) {
            try { persistentVirtualDisplay.setSurface(null); } catch (Exception ignored) {}
            try { persistentVirtualDisplay.release(); } catch (Exception ignored) {}
            persistentVirtualDisplay = null;
        }
        if (persistentReader != null) {
            try { persistentReader.setOnImageAvailableListener(null, null); } catch (Exception ignored) {}
            try { persistentReader.close(); } catch (Exception ignored) {}
            persistentReader = null;
        }
        if (captureThread != null) {
            try { captureThread.quitSafely(); } catch (Exception ignored) {}
            captureThread = null;
            captureHandler = null;
        }
        if (mediaProjection != null) {
            try { mediaProjection.stop(); } catch (Exception ignored) {}
            mediaProjection = null;
        }
        hasProjection = false;
    }

    private int socialRetryCount = 0;

    private void captureAndScanThenOpenPanel() {
        socialRetryCount = 0;
        captureAndScanThenOpenPanelInternal();
    }

    private final Runnable staticFrameNudgeRunnable = () -> {
        if (!captureInProgress || !captureRequested) return;
        // Micro-nudge compositor on HyperOS/MIUI static screens (e.g. non-Lucky Friendship popups)
        // by toggling a 1-frame tiny alpha change and immediately hiding again.
        if (bubbleView != null) {
            bubbleView.setVisibility(View.VISIBLE);
            bubbleView.setAlpha(0.01f);
            mainHandler.postDelayed(() -> {
                if (bubbleView != null && captureInProgress) {
                    bubbleView.setAlpha(0f);
                    bubbleView.setVisibility(View.INVISIBLE);
                }
            }, 24);
        }
    };

    private void captureAndScanThenOpenPanelInternal() {
        if (mediaProjection == null || persistentReader == null || persistentVirtualDisplay == null || captureHandler == null) {
            openFloatingPanel(null, "Activa 'Escaneo en pantalla (OCR)' dentro de la app.", true);
            return;
        }

        captureInProgress = true;
        captureRequested = false;
        mainHandler.removeCallbacks(captureTimeoutRunnable);
        mainHandler.removeCallbacks(staticFrameNudgeRunnable);
        closePanel();

        // Hide bubble completely right away so SurfaceFlinger clears both panel & bubble before attaching capture surface
        if (bubbleView != null) {
            bubbleView.setAlpha(0f);
            bubbleView.setVisibility(View.INVISIBLE);
        }

        // Wait 110ms (~6-7 frames at 60Hz) for panel & bubble to be 100% gone, THEN arm & attach the VirtualDisplay
        // surface (null -> Surface unconditionally triggers an immediate fresh frame even on 100% static screens!).
        mainHandler.postDelayed(() -> {
            if (!captureInProgress) return;
            captureNotBeforeMs = SystemClock.uptimeMillis() - 5;
            captureRequested = true;
            captureHandler.post(() -> {
                if (persistentReader == null || persistentVirtualDisplay == null) return;
                try {
                    Image stale;
                    while ((stale = persistentReader.acquireLatestImage()) != null) {
                        stale.close();
                    }
                    persistentVirtualDisplay.setSurface(persistentReader.getSurface());
                } catch (Exception e) {
                    mainHandler.post(() -> {
                        captureInProgress = false;
                        captureRequested = false;
                        restoreBubbleVisible();
                        openFloatingPanel(null, "La captura se pausó en Android. Reactiva el permiso OCR en la app.", true);
                    });
                }
            });
            // Safety nudge at +280ms if a vendor compositor still hasn't emitted a frame on a 100% static screen
            mainHandler.postDelayed(staticFrameNudgeRunnable, 280);
            mainHandler.postDelayed(captureTimeoutRunnable, 1100);
        }, 110);
    }

    private void runOcrAndShowResult(
        Bitmap capturedBmp,
        AppraisalScanner.ScanResult ivRes,
        CatchRingScanner.RingResult ringRes
    ) {
        runOcrAndShowResult(capturedBmp, ivRes, ringRes, false);
    }

    private void runOcrAndShowResult(
        Bitmap capturedBmp,
        AppraisalScanner.ScanResult ivRes,
        CatchRingScanner.RingResult ringRes,
        boolean fromAutoChain
    ) {
        if ("postcard".equals(activeTab)) {
            PostcardVivillonResolver.scanBitmap(this, capturedBmp, pRes -> {
                try {
                    if (!capturedBmp.isRecycled()) capturedBmp.recycle();
                } catch (Exception ignored) {}
                captureInProgress = false;

                if (pRes != null && pRes.found) {
                    lastPostcardScan = pRes;
                    lastFriendshipScan = null;
                    PostcardVivillonResolver.appendPendingPostcardScan(this, pRes);
                    String status = pRes.primaryPatternEs.isEmpty()
                        ? ("Postal: " + pRes.locationText)
                        : ("🦋 " + pRes.primaryPatternEs + " · " + pRes.locationText);
                    scanHistory.record("VIV", status);
                    mainHandler.post(() -> openFloatingPanel(status, null, false));
                    return;
                }
                mainHandler.post(() ->
                    openFloatingPanel("No se detectó ubicación en la postal", null, false)
                );
            });
            return;
        }

        if ("friendship".equals(activeTab)) {
            FriendshipOcrParser.scanBitmap(capturedBmp, fRes -> {
                try {
                    if (!capturedBmp.isRecycled()) capturedBmp.recycle();
                } catch (Exception ignored) {}
                captureInProgress = false;

                String raw = fRes != null ? fRes.rawText : "";
                PostcardVivillonResolver.PostcardResult pRes = PostcardVivillonResolver.parse(this, raw);

                if (fRes != null && fRes.found) {
                    if (fRes.trainerName.isEmpty()) {
                        // Never pretend it saved if the trainer nickname wasn't read: retry once, then warn clearly
                        if (socialRetryCount < 1 && mediaProjection != null && persistentVirtualDisplay != null) {
                            socialRetryCount++;
                            mainHandler.postDelayed(this::captureAndScanThenOpenPanelInternal, 220);
                            return;
                        }
                        lastFriendshipScan = fRes;
                        lastPostcardScan = null;
                        String warn = "⚠️ Nick no leído · pulsa Escanear de nuevo ("
                            + fRes.tierLabelEs() + " · " + fRes.pointsRemaining + " pt"
                            + (fRes.pointsRemaining == 1 ? "" : "s") + ")";
                        mainHandler.post(() -> openFloatingPanel(warn, null, false));
                        return;
                    }
                    lastFriendshipScan = fRes;
                    lastPostcardScan = null;
                    FriendshipOcrParser.appendPendingScan(this, fRes);
                    String status = fRes.trainerName
                        + " · " + fRes.tierLabelEs()
                        + " (" + fRes.pointsRemaining + " pt" + (fRes.pointsRemaining == 1 ? "" : "s") + ")";
                    scanHistory.record("XP", status);
                    mainHandler.post(() -> openFloatingPanel(status, null, false));
                    return;
                }

                if (pRes != null && pRes.found) {
                    lastPostcardScan = pRes;
                    lastFriendshipScan = null;
                    PostcardVivillonResolver.appendPendingPostcardScan(this, pRes);
                    String status = pRes.primaryPatternEs.isEmpty()
                        ? ("Postal: " + pRes.locationText)
                        : ("🦋 " + pRes.primaryPatternEs + " · " + pRes.locationText);
                    scanHistory.record("VIV", status);
                    mainHandler.post(() -> openFloatingPanel(status, null, false));
                    return;
                }

                // If frame 1 missed due to animated golden Lucky bokeh or HyperOS panel fade-out,
                // automatically grab 1 fresh frame after 220ms before ever reporting failure!
                if (socialRetryCount < 1 && mediaProjection != null && persistentVirtualDisplay != null) {
                    socialRetryCount++;
                    mainHandler.postDelayed(this::captureAndScanThenOpenPanelInternal, 220);
                    return;
                }
                socialRetryCount = 0;
                lastFriendshipScan = null;
                lastPostcardScan = null;
                mainHandler.post(() -> openFloatingPanel(
                    null,
                    "No se detectó pantalla de amistad ni postal. Abre los corazones de un amigo o un regalo y pulsa Escanear.",
                    true
                ));
            });
            return;
        }

        final boolean ivFound = ivRes != null && ivRes.found;

        PokemonScreenOcr.scanBitmap(capturedBmp, ocrRes -> {
            try {
                if (!capturedBmp.isRecycled()) capturedBmp.recycle();
            } catch (Exception ignored) {}
            captureInProgress = false;

            boolean anythingDetected = ivFound
                || ocrRes.species != null
                || ocrRes.cp != null
                || ocrRes.hasSizeData()
                || ocrRes.heightOccluded
                || ocrRes.weightOccluded
                || ocrRes.xxlBadgeDetected
                || (ringRes != null && ringRes.detected);

            if (!anythingDetected) {
                // Never leave stale data from a previous Pokémon when screen had nothing readable
                resetScannedState();
                TelemetryLogger.append(
                    this, activeTab, 0, "", "", 0.0, 0.0, "", "no_detection", false,
                    ocrRes.rawNicknameLine, ocrRes.rawOcrExcerpt
                );
                mainHandler.post(() ->
                    openFloatingPanel(
                        null,
                        "No se leyó ningún Pokémon en pantalla. Abre la ficha, la Valoración o la captura y pulsa Escanear.",
                        true
                    )
                );
                return;
            }

            if (ocrRes.storageGridDetected && !ivFound) {
                mainHandler.post(() ->
                    openFloatingPanel(
                        null,
                        "Estás en el listado de Pokémon. Abre la ficha de un Pokémon antes de escanear.",
                        true
                    )
                );
                return;
            }

            if (ocrRes.catchScreenDetected && !"catch".equals(activeTab) && !ivFound) {
                mainHandler.post(() ->
                    openFloatingPanel(
                        ocrRes.species != null ? ocrRes.species.name : null,
                        "Estás en la pantalla de captura. Cambia a la pestaña Captura o abre la Valoración de un Pokémon ya capturado.",
                        true
                    )
                );
                return;
            }

            lastRawNickname = ocrRes.rawNicknameLine;
            if ("catch".equals(activeTab)) {
                if (ocrRes.weatherBoostDetected) {
                    catchFixedLevel = 25;
                    currentWeatherBoost = true;
                } else {
                    currentWeatherBoost = false;
                }
            }

            // Update Catch-Screen state on every scan
            final int scannedCp = (ocrRes.cp != null && ocrRes.cp >= 10) ? ocrRes.cp : 0;
            if (scannedCp >= 10) {
                currentCatchCp = scannedCp;
            } else if ("catch".equals(activeTab)) {
                currentCatchCp = 0;
            }
            currentRing = (ringRes != null && ringRes.detected) ? ringRes : CatchRingScanner.RingResult.none();

            long nowMs = SystemClock.uptimeMillis();
            boolean recentCache = lastCleanTimeMs > 0L && (nowMs - lastCleanTimeMs) < 180_000L;

            // Detect switching to a DIFFERENT Pokémon (by CP or by Dex ID so regional refinement keeps cached IVs!)
            boolean cpDiffers = recentCache && scannedCp >= 10 && lastCleanCp >= 10 && scannedCp != lastCleanCp;
            ShowcaseCalculator.SpeciesSize prevSpObj = ShowcaseCalculator.findForUserInput(currentSpecies);
            boolean speciesDiffers = ocrRes.species != null
                && !currentSpecies.isEmpty()
                && (prevSpObj == null
                    ? !ocrRes.species.name.equalsIgnoreCase(currentSpecies)
                    : prevSpObj.dexId != ocrRes.species.dexId);
            boolean differentPokemon = cpDiffers || speciesDiffers;

            if (differentPokemon) {
                currentSpecies = "";
                currentHeightM = 0.0;
                currentWeightKg = 0.0;
                currentIsXxl = false;
                hasIvData = false;
                currentAtk = 0;
                currentDef = 0;
                currentSta = 0;
                clearCleanCache();
            }

            ShowcaseCalculator.SpeciesSize lastCleanSpObj = ShowcaseCalculator.findForUserInput(lastCleanSpecies);
            boolean sameByCp = !differentPokemon && recentCache && scannedCp >= 10 && scannedCp == lastCleanCp;
            boolean sameBySpecies = !differentPokemon && recentCache && ocrRes.species != null
                && !lastCleanSpecies.isEmpty()
                && (lastCleanSpObj == null
                    ? ocrRes.species.name.equalsIgnoreCase(lastCleanSpecies)
                    : lastCleanSpObj.dexId == ocrRes.species.dexId);
            // If we just completed a 1-tap auto-chain transition (e.g. Appraisal <-> Summary),
            // keep linking the cached Pokémon even when Pokémon GO's "Tarjeta de capturas" banner
            // hides the CP header and the Pokémon has a custom nickname!
            boolean sameByActiveChain = !differentPokemon && recentCache && fromAutoChain;
            boolean sameAsLastClean = sameByCp || sameBySpecies || sameByActiveChain;

            // Species resolution (direct OCR -> or inherited from prior scan of same CP if nicknamed!)
            if (ocrRes.species != null) {
                currentSpecies = ocrRes.species.name;
            } else if (sameAsLastClean && !lastCleanSpecies.isEmpty()) {
                currentSpecies = lastCleanSpecies;
            } else if (differentPokemon) {
                currentSpecies = "";
            }

            // Auto-refine regional/alternate form using visible OCR types even on custom-nicknamed Pokémon!
            if (!currentSpecies.isEmpty() && ocrRes.detectedTypes != null && !ocrRes.detectedTypes.isEmpty()) {
                ShowcaseCalculator.SpeciesSize baseForTypes = ShowcaseCalculator.findForUserInput(currentSpecies);
                ShowcaseCalculator.SpeciesSize refined = ShowcaseCalculator.refineByOcrTypes(baseForTypes, ocrRes.detectedTypes);
                if (refined != null && !refined.name.equalsIgnoreCase(currentSpecies)) {
                    currentSpecies = refined.name;
                    lastCleanSpecies = refined.name;
                }
            }

            // IV resolution
            if (ivFound) {
                currentAtk = ivRes.atk;
                currentDef = ivRes.def;
                currentSta = ivRes.sta;
                hasIvData = true;
            } else if (sameAsLastClean && lastCleanHasIv) {
                currentAtk = lastCleanAtk;
                currentDef = lastCleanDef;
                currentSta = lastCleanSta;
                hasIvData = true;
            } else if (differentPokemon) {
                hasIvData = false;
            }

            // Height & Weight resolution with bidirectional 2-step memory (Normal <-> Appraisal)
            // Strict safety rule in XXL mode: NEVER trust height/weight/XXL read while the appraisal overlay
            // (leader/IV card) is visible on screen — leader hair/badge frequently truncates leading digits!
            // Always require a clean non-appraisal summary frame for height/weight/XXL.
            final boolean isAppraisalFrame = ivFound || ocrRes.appraisalScreenDetected;
            final boolean trustSizeOnThisFrame = !("xxl".equals(activeTab) && isAppraisalFrame);
            boolean reusedCleanHeight = false;
            boolean reusedCleanWeight = false;

            if (trustSizeOnThisFrame && ocrRes.heightM != null) {
                currentHeightM = ocrRes.heightM;
            } else if (sameAsLastClean && lastCleanHeightM > 0) {
                currentHeightM = lastCleanHeightM;
                reusedCleanHeight = true;
            } else if (!trustSizeOnThisFrame || ocrRes.heightOccluded || ivFound || differentPokemon) {
                currentHeightM = 0.0;
            }

            if (trustSizeOnThisFrame && ocrRes.weightKg != null) {
                currentWeightKg = ocrRes.weightKg;
            } else if (sameAsLastClean && lastCleanWeightKg > 0) {
                currentWeightKg = lastCleanWeightKg;
                reusedCleanWeight = true;
            } else if (!trustSizeOnThisFrame || ocrRes.weightOccluded || ivFound || differentPokemon) {
                currentWeightKg = 0.0;
            }

            // Explicit XXL badge rule: ONLY mark XXL if Pokémon GO's XXL badge was read on a clean summary screen,
            // or inherited from a clean normal-screen scan of the EXACT same Pokémon (CP/species).
            if (trustSizeOnThisFrame && ocrRes.xxlBadgeDetected) {
                currentIsXxl = true;
            } else if (sameAsLastClean && lastCleanHeightM > 0 && (!trustSizeOnThisFrame || (!ocrRes.otherSizeBadgeDetected && (ocrRes.heightOccluded || ivFound)))) {
                currentIsXxl = lastCleanIsXxl;
            } else {
                currentIsXxl = false;
            }

            // Refine same-type size/form variants (e.g. Pumpkaboo 4 sizes, Gourgeist, Lycanroc)
            // after merging species (from Appraisal) with height/weight (from Summary)!
            if (!currentSpecies.isEmpty() && currentHeightM > 0 && currentWeightKg > 0) {
                ShowcaseCalculator.SpeciesSize mergedBase = ShowcaseCalculator.findForUserInput(currentSpecies);
                ShowcaseCalculator.SpeciesSize mergedForm = ShowcaseCalculator.inferFormByMeasurements(
                    mergedBase, currentHeightM, currentWeightKg, currentIsXxl
                );
                if (mergedForm != null && !mergedForm.name.equalsIgnoreCase(currentSpecies)) {
                    currentSpecies = mergedForm.name;
                    lastCleanSpecies = mergedForm.name;
                }
            }

            // Update clean cache so Normal Screen <-> Appraisal Screen link seamlessly even on renamed Pokémon
            // or when Pokémon GO's temporary "Tarjeta de capturas" banner hides the CP header!
            // NEVER store height/weight/XXL into clean cache from an appraisal screen!
            boolean hasCleanSizeNow = trustSizeOnThisFrame && ocrRes.heightM != null && !ocrRes.heightOccluded
                && ocrRes.weightKg != null && !ocrRes.weightOccluded;
            if (scannedCp >= 10
                || ocrRes.species != null
                || hasCleanSizeNow
                || ivFound) {
                if (scannedCp >= 10) lastCleanCp = scannedCp;
                if (ocrRes.species != null) lastCleanSpecies = ocrRes.species.name;
                if (trustSizeOnThisFrame && ocrRes.heightM != null && !ocrRes.heightOccluded) {
                    lastCleanHeightM = ocrRes.heightM;
                }
                if (trustSizeOnThisFrame && ocrRes.weightKg != null && !ocrRes.weightOccluded) {
                    lastCleanWeightKg = ocrRes.weightKg;
                }
                if (hasCleanSizeNow) {
                    lastCleanIsXxl = ocrRes.xxlBadgeDetected;
                } else if (trustSizeOnThisFrame && ocrRes.xxlBadgeDetected) {
                    lastCleanIsXxl = true;
                }
                if (ivFound) {
                    lastCleanHasIv = true;
                    lastCleanAtk = ivRes.atk;
                    lastCleanDef = ivRes.def;
                    lastCleanSta = ivRes.sta;
                }
                lastCleanTimeMs = nowMs;
            }

            // Build success header & strictly tab-relevant warnings/errors
            StringBuilder okBanner = new StringBuilder();
            List<String> warnings = new ArrayList<>();
            boolean hasHardError = false;

            if (!currentSpecies.isEmpty()) {
                okBanner.append(currentSpecies);
            } else if (scannedCp >= 10 && currentHeightM > 0 && currentWeightKg > 0 && "xxl".equals(activeTab)) {
                okBanner.append("PC ").append(scannedCp);
                warnings.add(
                    "Pokémon con mote personalizado · abre Valoración y vuelve a escanear para detectar la especie (ya guardados " +
                    String.format(Locale.US, "%.2fm / %.2fkg", currentHeightM, currentWeightKg) +
                    (currentIsXxl ? " · XXL" : "") + ")"
                );
            } else {
                warnings.add("No se pudo leer el nombre del Pokémon" + (ivFound ? "" : " (si tiene mote, abre Valoración)"));
                hasHardError = true;
            }

            if (ivFound) {
                if (okBanner.length() > 0) okBanner.append(" · ");
                okBanner.append("IV ").append(currentAtk).append("/")
                    .append(currentDef).append("/").append(currentSta);
                if ("iv".equals(activeTab) && !currentSpecies.isEmpty()) {
                    copyNicknameToClipboard();
                } else if ("pvp".equals(activeTab) && !currentSpecies.isEmpty()) {
                    copyPvpNicknameToClipboard();
                }
            } else if ("iv".equals(activeTab) || "pvp".equals(activeTab)) {
                warnings.add("No se leyeron las barras IV (abre Valoración en Pokémon GO)");
                hasHardError = true;
            }

            if ("catch".equals(activeTab)) {
                if (currentCatchCp > 0) {
                    if (okBanner.length() > 0) okBanner.append(" · ");
                    okBanner.append("PC ").append(currentCatchCp);
                } else {
                    warnings.add("No se pudo leer el PC del Pokémon en captura");
                    hasHardError = true;
                }
                if (currentRing.detected) {
                    okBanner.append(" · Círculo ").append(currentRing.colorLabel);
                } else {
                    warnings.add("No se detectó el color del círculo (puedes elegirlo abajo o escanear manteniendo la Poké Ball)");
                }
            }

            if (currentHeightM > 0 && currentWeightKg > 0 && !"catch".equals(activeTab)) {
                if (okBanner.length() > 0) okBanner.append(" · ");
                okBanner.append(String.format(Locale.US, "%.2fm / %.2fkg", currentHeightM, currentWeightKg));
                if (currentIsXxl) okBanner.append(" · XXL");
            }

            // Show height/weight occlusion warnings ONLY on the XXL tab (never spam the IV tab when IVs already succeeded!)
            if ("xxl".equals(activeTab)) {
                if (ocrRes.heightOccluded) {
                    if (reusedCleanHeight) {
                        warnings.add(
                            "Altura tapada por el líder ('" + safeRaw(ocrRes.occludedHeightRaw) +
                            "') · usando " + String.format(Locale.US, "%.2fm", currentHeightM) + " del escaneo previo"
                        );
                    } else {
                        warnings.add(
                            "Altura ilegible ('" + safeRaw(ocrRes.occludedHeightRaw) +
                            "' — el líder tapa parte del dato). Escanea primero la ficha normal sin valoración o introdúcela abajo."
                        );
                        hasHardError = true;
                    }
                } else if (currentHeightM <= 0) {
                    warnings.add("No se pudo leer la altura (m)" + (ivFound ? " — el líder puede estar tapándola" : ""));
                    hasHardError = true;
                }

                if (ocrRes.weightOccluded) {
                    if (reusedCleanWeight) {
                        warnings.add(
                            "Peso tapado ('" + safeRaw(ocrRes.occludedWeightRaw) +
                            "') · usando " + String.format(Locale.US, "%.2fkg", currentWeightKg) + " previo"
                        );
                    } else {
                        warnings.add("Peso ilegible ('" + safeRaw(ocrRes.occludedWeightRaw) + "'). Corrígelo abajo.");
                        hasHardError = true;
                    }
                } else if (currentWeightKg <= 0) {
                    warnings.add("No se pudo leer el peso (kg)");
                    hasHardError = true;
                }
            }

            final String statusText = okBanner.length() > 0 ? okBanner.toString() : null;
            final String warningText = warnings.isEmpty() ? null : joinLines(warnings);
            final boolean isError = hasHardError;

            // Record clean scan into bounded recent scan history (last 10)
            if (statusText != null && !currentSpecies.isEmpty()) {
                scanHistory.record(activeTab.toUpperCase(Locale.ROOT), statusText);
            }

            // 1-Tap Auto-Chained XXL Scan (max 1 automatic hop per user tap to prevent any ping-pong loop!):
            // If we're in XXL mode and have EITHER (size without IV) OR (IV without size),
            // keep the same MediaProjection alive polling lightly every 600ms (max 15s) until screen 2 opens!
            if (!fromAutoChain && "xxl".equals(activeTab) && mediaProjection != null && persistentVirtualDisplay != null) {
                boolean hasSizeNow = currentHeightM > 0 && currentWeightKg > 0;
                if (hasSizeNow && !hasIvData && !ivFound) {
                    mainHandler.post(() -> startXxlAutoChain(true));
                    return;
                }
                if (hasIvData && !hasSizeNow) {
                    mainHandler.post(() -> startXxlAutoChain(false));
                    return;
                }
            }

            // Auto-copy XXL result & evaluate Top 5 + log diagnostic telemetry
            ShowcaseCalculator.SpeciesSize resolvedSp = ShowcaseCalculator.findForUserInput(currentSpecies);
            lastTop5Eval = null;
            lastAutoCopiedText = "";
            String telemetryResult = statusText != null ? statusText : "";
            String ivText = hasIvData ? (currentAtk + "/" + currentDef + "/" + currentSta) : "";

            if ("xxl".equals(activeTab) && resolvedSp != null && currentHeightM > 0 && currentWeightKg > 0) {
                ShowcaseCalculator.ScoreResult xxlRes = ShowcaseCalculator.calculate(
                    resolvedSp, currentHeightM, currentWeightKg,
                    currentAtk, currentDef, currentSta,
                    hasIvData, currentIsXxl, currentBuddyMode
                );
                if (xxlRes.exactPoints > 0) {
                    lastTop5Eval = OverlayTop5Store.evaluateAndRecord(this, resolvedSp.dexId, xxlRes.exactPoints);
                    String copyTag = ShowcaseCalculator.formatAutoCopyLabel(xxlRes);
                    if (!copyTag.isEmpty()) {
                        copyRawToClipboard("PoGO XXL Score", copyTag, false);
                        lastAutoCopiedText = copyTag;
                    }
                    telemetryResult = xxlRes.rangeText() + " pts";
                }
            } else if ("iv".equals(activeTab) && !currentSpecies.isEmpty() && hasIvData) {
                lastAutoCopiedText = formatNickname();
                telemetryResult = lastAutoCopiedText;
            } else if ("pvp".equals(activeTab) && !currentSpecies.isEmpty() && hasIvData) {
                PvpQuickRank.SmartOverlayResult pvpEval = evaluateCurrentPvpOverlay();
                lastAutoCopiedText = pvpEval != null ? pvpEval.bestNickname : "";
                telemetryResult = pvpEval != null ? (pvpEval.bestNickname + " | " + pvpEval.summaryText) : "";
            } else if ("catch".equals(activeTab) && resolvedSp != null && currentCatchCp >= 10) {
                CatchIvEstimator.EstimateResult cEst = catchRaidMode
                    ? CatchIvEstimator.estimateFixedLevel(resolvedSp.dexId, resolvedSp.formId, currentCatchCp, catchFixedLevel, 10)
                    : CatchIvEstimator.estimate(
                        resolvedSp.dexId, currentCatchCp,
                        currentRing.detected ? currentRing.catchProb : null,
                        currentBallMult, currentWeatherBoost
                    );
                telemetryResult = "CP " + currentCatchCp + " -> " + (cEst != null && cEst.valid ? cEst.rangeText() : "invalid");
            }

            TelemetryLogger.append(
                this,
                activeTab,
                resolvedSp != null ? resolvedSp.dexId : 0,
                resolvedSp != null ? resolvedSp.name : currentSpecies,
                resolvedSp != null ? resolvedSp.formId : "",
                currentHeightM,
                currentWeightKg,
                ivText,
                telemetryResult,
                !isError,
                lastRawNickname,
                isError ? ocrRes.rawOcrExcerpt : null
            );

            mainHandler.post(() -> {
                surfaceViewMode = "scanner";
                openFloatingPanel(statusText, warningText, isError);
            });
        });
    }

    private void startXxlAutoChain(boolean needsIv) {
        stopXxlAutoChain(false);
        xxlChainActive = true;
        xxlChainNeedsIv = needsIv;
        xxlChainDeadlineMs = SystemClock.uptimeMillis() + CHAIN_TIMEOUT_MS;
        xxlChainTickInFlight = false;
        showChainStatusBanner(
            needsIv
                ? "Tamaño leído → abre Valoración (1 toque)"
                : "IVs leídos → vuelve a la ficha del Pokémon"
        );
        mainHandler.postDelayed(xxlChainPollRunnable, CHAIN_POLL_INTERVAL_MS);
    }

    private void stopXxlAutoChain(boolean keepBanner) {
        xxlChainActive = false;
        xxlChainTickInFlight = false;
        xxlChainPendingIv = null;
        xxlChainIvConfirmAttempts = 0;
        captureInProgress = false;
        captureRequested = false;
        mainHandler.removeCallbacks(xxlChainPollRunnable);
        if (captureHandler != null) {
            captureHandler.post(() -> {
                try {
                    if (persistentVirtualDisplay != null) {
                        persistentVirtualDisplay.setSurface(null);
                    }
                } catch (Exception ignored) {}
            });
        }
        if (!keepBanner) {
            removeChainStatusBanner();
        }
    }

    private void runXxlChainPollTick() {
        if (!xxlChainActive) return;
        long now = SystemClock.uptimeMillis();
        if (now >= xxlChainDeadlineMs || mediaProjection == null || persistentVirtualDisplay == null || persistentReader == null || captureHandler == null) {
            stopXxlAutoChain(false);
            openFloatingPanel(
                currentSpecies.isEmpty() ? null : currentSpecies,
                "Paso 1/2 guardado en caché · abre la otra pantalla y pulsa Escanear.",
                false
            );
            return;
        }
        if (xxlChainTickInFlight || captureInProgress) {
            mainHandler.postDelayed(xxlChainPollRunnable, CHAIN_POLL_INTERVAL_MS);
            return;
        }
        xxlChainTickInFlight = true;
        captureInProgress = true;
        captureRequested = false;
        captureHandler.post(() -> {
            if (persistentReader == null || persistentVirtualDisplay == null) {
                mainHandler.post(() -> {
                    xxlChainTickInFlight = false;
                    captureInProgress = false;
                    stopXxlAutoChain(false);
                });
                return;
            }
            try {
                Image stale;
                while ((stale = persistentReader.acquireLatestImage()) != null) {
                    stale.close();
                }
                persistentVirtualDisplay.setSurface(persistentReader.getSurface());
                captureNotBeforeMs = SystemClock.uptimeMillis() + 30L;
                captureRequested = true;
            } catch (Exception e) {
                mainHandler.post(() -> {
                    xxlChainTickInFlight = false;
                    captureInProgress = false;
                    stopXxlAutoChain(false);
                });
            }
        });
    }

    private void handleXxlChainFrame(Bitmap bmp, AppraisalScanner.ScanResult ivRes) {
        final boolean ivFound = ivRes != null && ivRes.found;
        if (xxlChainNeedsIv && !ivFound) {
            // Appraisal bars not visible yet — recycle bitmap immediately and keep waiting lightly
            try { if (!bmp.isRecycled()) bmp.recycle(); } catch (Exception ignored) {}
            xxlChainPendingIv = null;
            xxlChainIvConfirmAttempts = 0;
            xxlChainTickInFlight = false;
            captureInProgress = false;
            if (xxlChainActive) {
                mainHandler.postDelayed(xxlChainPollRunnable, CHAIN_POLL_INTERVAL_MS);
            }
            return;
        }
        if (xxlChainNeedsIv && ivFound) {
            // Animation settle guard: Pokémon GO animates IV bars filling from 0 -> 15 over ~400ms.
            // Never accept the very first frame while bars may still be growing (prevents 1/1/1 or 2/2/2 reads!).
            boolean stable = xxlChainPendingIv != null
                && xxlChainPendingIv.atk == ivRes.atk
                && xxlChainPendingIv.def == ivRes.def
                && xxlChainPendingIv.sta == ivRes.sta;
            if (!stable && xxlChainIvConfirmAttempts < 2) {
                xxlChainPendingIv = ivRes;
                xxlChainIvConfirmAttempts++;
                try { if (!bmp.isRecycled()) bmp.recycle(); } catch (Exception ignored) {}
                xxlChainTickInFlight = false;
                captureInProgress = false;
                if (xxlChainActive) {
                    mainHandler.postDelayed(xxlChainPollRunnable, 380L);
                }
                return;
            }
        }
        if (!xxlChainNeedsIv && ivFound) {
            // Still on appraisal screen — wait for user to close appraisal back to summary card
            try { if (!bmp.isRecycled()) bmp.recycle(); } catch (Exception ignored) {}
            xxlChainTickInFlight = false;
            captureInProgress = false;
            if (xxlChainActive) {
                mainHandler.postDelayed(xxlChainPollRunnable, CHAIN_POLL_INTERVAL_MS);
            }
            return;
        }
        // Complementary screen detected! Complete the scan and stop the chain cleanly (fromAutoChain=true).
        stopXxlAutoChain(false);
        runOcrAndShowResult(bmp, ivRes, CatchRingScanner.RingResult.none(), true);
    }

    private void showChainStatusBanner(String msg) {
        removeChainStatusBanner();
        if (windowManager == null) return;
        LinearLayout bar = new LinearLayout(this);
        bar.setOrientation(LinearLayout.HORIZONTAL);
        bar.setGravity(Gravity.CENTER_VERTICAL);
        bar.setPadding(dp(12), dp(8), dp(8), dp(8));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#F0181A22"));
        bg.setCornerRadius(dp(14));
        bg.setStroke(dp(1), Color.parseColor("#F0B232"));
        bar.setBackground(bg);

        TextView tv = new TextView(this);
        tv.setText("⏳ " + msg);
        tv.setTextColor(Color.parseColor("#FDE68A"));
        tv.setTextSize(11.5f);
        tv.setTypeface(Typeface.DEFAULT_BOLD);
        tv.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        bar.addView(tv);

        Button cancelBtn = new Button(this);
        cancelBtn.setText("✕");
        cancelBtn.setTextColor(Color.WHITE);
        cancelBtn.setBackgroundColor(Color.TRANSPARENT);
        cancelBtn.setMinWidth(dp(28));
        cancelBtn.setMinimumWidth(dp(28));
        cancelBtn.setOnClickListener(v -> {
            stopXxlAutoChain(false);
            openFloatingPanel(null, "Paso 1/2 guardado en caché · toca Escanear cuando estés listo.", false);
        });
        bar.addView(cancelBtn);

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;
        DisplayMetrics dm = getResources().getDisplayMetrics();
        int bannerW = Math.min(dp(304), dm.widthPixels - dp(24));
        WindowManager.LayoutParams lp = new WindowManager.LayoutParams(
            bannerW,
            WindowManager.LayoutParams.WRAP_CONTENT,
            type,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
            PixelFormat.TRANSLUCENT
        );
        // Position in the clear upper-middle sky zone (below CP / "Tarjeta de capturas" banner,
        // and completely clear of the leader's bottom speech bubble & IV bars!)
        lp.gravity = Gravity.TOP | Gravity.CENTER_HORIZONTAL;
        lp.y = Math.max(getSafeTopInsetPx() + dp(104), (int) (dm.heightPixels * 0.20f));
        chainBannerView = bar;
        try {
            windowManager.addView(chainBannerView, lp);
        } catch (Exception ignored) {
            chainBannerView = null;
        }
    }

    private void removeChainStatusBanner() {
        if (windowManager != null && chainBannerView != null) {
            try {
                windowManager.removeView(chainBannerView);
            } catch (Exception ignored) {}
            chainBannerView = null;
        }
    }

    private void copyRawToClipboard(String label, String text, boolean showToast) {
        if (text == null || text.trim().isEmpty()) return;
        ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
        if (cm != null) {
            cm.setPrimaryClip(ClipData.newPlainText(label, text));
        }
        if (showToast) {
            Toast.makeText(this, "Copiado: " + text, Toast.LENGTH_SHORT).show();
        }
    }

    private void setPanelFocusable(boolean focusable) {
        if (windowManager == null || panelView == null || panelParams == null) return;
        int nextFlags = focusable
            ? WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL
            : (WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL);
        if (panelParams.flags != nextFlags) {
            panelParams.flags = nextFlags;
            try {
                windowManager.updateViewLayout(panelView, panelParams);
            } catch (Exception ignored) {}
        }
    }

    private void launchMainAppSection(String section) {
        try {
            getSharedPreferences(TelemetryLogger.PREFS_NAME, MODE_PRIVATE)
                .edit()
                .putString("pending_deep_link", section != null ? section : "home")
                .apply();
            Intent launch = getPackageManager().getLaunchIntentForPackage(getPackageName());
            if (launch != null) {
                launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
                startActivity(launch);
            }
            closePanel();
        } catch (Exception ignored) {}
    }

    private void clearCleanCache() {
        lastCleanCp = 0;
        lastCleanSpecies = "";
        lastCleanHeightM = 0.0;
        lastCleanWeightKg = 0.0;
        lastCleanIsXxl = false;
        lastCleanHasIv = false;
        lastCleanAtk = 0;
        lastCleanDef = 0;
        lastCleanSta = 0;
        lastCleanTimeMs = 0L;
    }

    private void resetScannedState() {
        currentSpecies = "";
        currentAtk = 0;
        currentDef = 0;
        currentSta = 0;
        hasIvData = false;
        currentHeightM = 0.0;
        currentWeightKg = 0.0;
        currentIsXxl = false;
        currentCatchCp = 0;
        currentRing = CatchRingScanner.RingResult.none();
        clearCleanCache();
    }

    private static String safeRaw(String s) {
        return (s != null && !s.trim().isEmpty()) ? s.trim() : "?";
    }

    private static String joinLines(List<String> items) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < items.size(); i++) {
            if (i > 0) sb.append("\n");
            sb.append("• ").append(items.get(i));
        }
        return sb.toString();
    }

    private void openFloatingPanel(String scanStatusNote, String scanWarningNote, boolean isHardError) {
        if (panelView != null) closePanel();
        refreshBubbleAppearance();

        ScrollView scrollView = new ScrollView(this);
        scrollView.setVerticalScrollBarEnabled(false);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(12), dp(8), dp(12), dp(10));
        GradientDrawable cardBg = new GradientDrawable();
        cardBg.setColor(Color.parseColor("#EB1E2028"));
        cardBg.setCornerRadius(dp(16));
        cardBg.setStroke(
            dp(1),
            isHardError
                ? Color.parseColor("#F23F43")
                : ("xxl".equals(activeTab)
                    ? Color.parseColor("#F0B232")
                    : ("pvp".equals(activeTab)
                        ? Color.parseColor("#818CF8")
                        : ("postcard".equals(activeTab)
                            ? Color.parseColor("#38BDF8")
                            : ("friendship".equals(activeTab) ? Color.parseColor("#34D399") : getTeamPrimaryColor()))))
        );
        root.setBackground(cardBg);

        // Top Drag Handle Pill
        LinearLayout dragHandleWrap = new LinearLayout(this);
        dragHandleWrap.setOrientation(LinearLayout.VERTICAL);
        dragHandleWrap.setGravity(Gravity.CENTER_HORIZONTAL);
        dragHandleWrap.setPadding(0, dp(2), 0, dp(6));

        View handlePill = new View(this);
        GradientDrawable pillBg = new GradientDrawable();
        pillBg.setColor(Color.parseColor("#6D717C"));
        pillBg.setCornerRadius(dp(4));
        handlePill.setBackground(pillBg);
        handlePill.setLayoutParams(new LinearLayout.LayoutParams(dp(40), dp(4)));
        dragHandleWrap.addView(handlePill);
        root.addView(dragHandleWrap);

        // Compact Top Bar: [Menú / Escáner]  [Escanear]  [↗ App]  [✕]
        LinearLayout header = new LinearLayout(this);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);

        Button modeSwitchBtn = new Button(this);
        modeSwitchBtn.setText("menu".equals(surfaceViewMode) ? "Escáner" : "Menú");
        modeSwitchBtn.setTextSize(10);
        modeSwitchBtn.setAllCaps(false);
        modeSwitchBtn.setTypeface(Typeface.DEFAULT_BOLD);
        modeSwitchBtn.setTextColor(Color.WHITE);
        GradientDrawable msBg = new GradientDrawable();
        msBg.setColor(Color.parseColor("#2B2D37"));
        msBg.setCornerRadius(dp(8));
        modeSwitchBtn.setBackground(msBg);
        LinearLayout.LayoutParams msLp = new LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.WRAP_CONTENT,
            dp(28)
        );
        msLp.setMargins(0, 0, dp(6), 0);
        modeSwitchBtn.setLayoutParams(msLp);
        modeSwitchBtn.setPadding(dp(8), 0, dp(8), 0);
        modeSwitchBtn.setOnClickListener(v -> {
            surfaceViewMode = "menu".equals(surfaceViewMode) ? "scanner" : "menu";
            openFloatingPanel(null, null, false);
        });
        header.addView(modeSwitchBtn);

        TextView title = new TextView(this);
        if ("menu".equals(surfaceViewMode)) {
            title.setText("TradeSync PG · Menú rápido");
            title.setTextColor(Color.parseColor("#F2F3F5"));
        } else if (scanStatusNote != null) {
            title.setText((isHardError ? "⚠ " : "✓ ") + scanStatusNote);
            title.setTextColor(isHardError ? Color.parseColor("#FBBF24") : Color.parseColor("#4ADE80"));
        } else if (isHardError) {
            title.setText("⚠ Error de lectura");
            title.setTextColor(Color.parseColor("#FCA5A5"));
        } else {
            title.setText("Escáner rápido");
            title.setTextColor(Color.parseColor("#B5BAC1"));
        }
        title.setTextSize(11.5f);
        title.setMaxLines(1);
        title.setEllipsize(android.text.TextUtils.TruncateAt.END);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        title.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        header.addView(title);

        if (!"menu".equals(surfaceViewMode) && mediaProjection != null && persistentVirtualDisplay != null) {
            Button rescanBtn = new Button(this);
            rescanBtn.setText("Escanear");
            rescanBtn.setTextSize(10);
            rescanBtn.setAllCaps(false);
            rescanBtn.setTextColor(Color.WHITE);
            GradientDrawable rsBg = new GradientDrawable();
            rsBg.setColor(Color.parseColor("#2B2D37"));
            rsBg.setCornerRadius(dp(8));
            rsBg.setStroke(dp(1), getTeamPrimaryColor());
            rescanBtn.setBackground(rsBg);
            LinearLayout.LayoutParams rsLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                dp(28)
            );
            rsLp.setMargins(dp(4), 0, dp(2), 0);
            rescanBtn.setLayoutParams(rsLp);
            rescanBtn.setPadding(dp(8), 0, dp(8), 0);
            rescanBtn.setOnClickListener(v -> captureAndScanThenOpenPanel());
            header.addView(rescanBtn);
        }

        Button openAppBtn = new Button(this);
        openAppBtn.setText("↗");
        openAppBtn.setTextSize(12);
        openAppBtn.setTextColor(Color.parseColor("#CBD5E1"));
        openAppBtn.setBackgroundColor(Color.TRANSPARENT);
        openAppBtn.setMinWidth(dp(26));
        openAppBtn.setMinimumWidth(dp(26));
        openAppBtn.setPadding(dp(3), 0, dp(3), 0);
        openAppBtn.setOnClickListener(v -> launchMainAppSection("home"));
        header.addView(openAppBtn);

        Button closeBtn = new Button(this);
        closeBtn.setText("✕");
        closeBtn.setTextColor(Color.WHITE);
        closeBtn.setBackgroundColor(Color.TRANSPARENT);
        closeBtn.setMinWidth(dp(28));
        closeBtn.setMinimumWidth(dp(28));
        closeBtn.setOnClickListener(v -> closePanel());
        header.addView(closeBtn);
        root.addView(header);

        // Explicit Warning / Error Box (when leader covers data or fields are missing)
        activeWarnBoxRef = null;
        if (scanWarningNote != null && !scanWarningNote.trim().isEmpty()) {
            TextView warnBox = new TextView(this);
            warnBox.setText("⚠ " + scanWarningNote);
            warnBox.setTextColor(isHardError ? Color.parseColor("#FECACA") : Color.parseColor("#FDE68A"));
            warnBox.setTextSize(11);
            warnBox.setPadding(dp(9), dp(6), dp(9), dp(6));
            GradientDrawable warnBg = new GradientDrawable();
            warnBg.setColor(isHardError ? Color.parseColor("#3B161B") : Color.parseColor("#332510"));
            warnBg.setCornerRadius(dp(10));
            warnBg.setStroke(dp(1), isHardError ? Color.parseColor("#F23F43") : Color.parseColor("#F0B232"));
            warnBox.setBackground(warnBg);
            LinearLayout.LayoutParams warnLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            );
            warnLp.setMargins(0, dp(6), 0, dp(2));
            warnBox.setLayoutParams(warnLp);
            activeWarnBoxRef = warnBox;
            root.addView(warnBox);
        }

        if ("menu".equals(surfaceViewMode)) {
            buildQuickMenuBody(root);
        } else if (compactMode) {
            buildCompactBody(root);
        } else {
            // Mode Switch Tabs: [ IV ]  [ PvP ]  [ XXL ]  [ Captura β ]
            LinearLayout tabRow = new LinearLayout(this);
            tabRow.setOrientation(LinearLayout.HORIZONTAL);
            tabRow.setPadding(0, dp(6), 0, dp(6));

            Button ivTabBtn = buildTabButton("IV", "iv".equals(activeTab), getTeamPrimaryColor());
            ivTabBtn.setOnClickListener(v -> {
                if (!"iv".equals(activeTab)) {
                    activeTab = "iv";
                    openFloatingPanel(null, null, false);
                }
            });

            Button pvpTabBtn = buildTabButton("PvP", "pvp".equals(activeTab), Color.parseColor("#818CF8"));
            pvpTabBtn.setOnClickListener(v -> {
                if (!"pvp".equals(activeTab)) {
                    activeTab = "pvp";
                    openFloatingPanel(null, null, false);
                }
            });

            Button xxlTabBtn = buildTabButton("XXL", "xxl".equals(activeTab), Color.parseColor("#F0B232"));
            xxlTabBtn.setOnClickListener(v -> {
                if (!"xxl".equals(activeTab)) {
                    activeTab = "xxl";
                    openFloatingPanel(null, null, false);
                }
            });

            Button catchTabBtn = buildTabButton("Captura", "catch".equals(activeTab), Color.parseColor("#23A55A"));
            catchTabBtn.setOnClickListener(v -> {
                if (!"catch".equals(activeTab)) {
                    activeTab = "catch";
                    openFloatingPanel(null, null, false);
                }
            });

            boolean isSocialTab = "friendship".equals(activeTab) || "postcard".equals(activeTab);
            Button friendTabBtn = buildTabButton(
                "postcard".equals(activeTab) ? "Postal" : "XP/Viv",
                isSocialTab,
                "postcard".equals(activeTab) ? Color.parseColor("#38BDF8") : Color.parseColor("#34D399")
            );
            friendTabBtn.setOnClickListener(v -> {
                if (!isSocialTab) {
                    activeTab = "friendship";
                    openFloatingPanel(null, null, false);
                } else {
                    activeTab = "postcard".equals(activeTab) ? "friendship" : "postcard";
                    openFloatingPanel(null, null, false);
                }
            });

            tabRow.addView(ivTabBtn);
            tabRow.addView(pvpTabBtn);
            tabRow.addView(xxlTabBtn);
            tabRow.addView(catchTabBtn);
            tabRow.addView(friendTabBtn);
            root.addView(tabRow);

            if ("pvp".equals(activeTab)) {
                buildPvpTabContent(root);
            } else if (isSocialTab) {
                buildFriendshipTabContent(root);
            } else if ("xxl".equals(activeTab)) {
                buildXxlTabContent(root);
            } else if ("catch".equals(activeTab)) {
                buildCatchTabContent(root);
            } else {
                buildIvTabContent(root);
            }

            // Optional collapsible Recent Scan History drawer (last 10 scans)
            if (scanHistory.size() > 0 && showAdvancedInputs) {
                buildHistorySection(root, scanStatusNote, scanWarningNote, isHardError);
            }
        }

        scrollView.addView(root);

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;

        DisplayMetrics dm = getResources().getDisplayMetrics();
        int panelW = Math.min(dp(312), dm.widthPixels - dp(20));
        int maxPanelHeight = (int) (dm.heightPixels * (showAdvancedInputs ? 0.62f : 0.44f));

        // Anchored cleanly at the bottom (PokeGenie style covering leader appraisal box)
        // Starts with FLAG_NOT_FOCUSABLE so Pokémon GO touch & keyboard are NEVER blocked.
        panelParams = new WindowManager.LayoutParams(
            panelW,
            WindowManager.LayoutParams.WRAP_CONTENT,
            type,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
            PixelFormat.TRANSLUCENT
        );
        int safeBottom = getSafeBottomInsetPx();
        panelParams.gravity = Gravity.BOTTOM | Gravity.CENTER_HORIZONTAL;
        panelParams.x = 0;
        panelParams.y = safeBottom + dp(10);

        View.OnTouchListener panelDragListener = new View.OnTouchListener() {
            private int startY;
            private float touchY;

            @Override
            public boolean onTouch(View v, MotionEvent event) {
                switch (event.getAction()) {
                    case MotionEvent.ACTION_DOWN:
                        startY = panelParams.y;
                        touchY = event.getRawY();
                        return true;
                    case MotionEvent.ACTION_MOVE:
                        int deltaUp = (int) (touchY - event.getRawY());
                        int minY = safeBottom + dp(8);
                        int maxY = Math.max(minY, dm.heightPixels - dp(180));
                        panelParams.y = Math.max(minY, Math.min(maxY, startY + deltaUp));
                        if (windowManager != null && panelView != null) {
                            windowManager.updateViewLayout(panelView, panelParams);
                        }
                        return true;
                    case MotionEvent.ACTION_UP:
                        return true;
                }
                return false;
            }
        };
        dragHandleWrap.setOnTouchListener(panelDragListener);
        title.setOnTouchListener(panelDragListener);

        scrollView.setLayoutParams(new LinearLayout.LayoutParams(panelW, maxPanelHeight));
        panelView = scrollView;
        try {
            windowManager.addView(panelView, panelParams);
        } catch (Exception ignored) {
            panelView = null;
        }
    }

    /**
     * Lightweight native floating quick menu (Game Turbo / Telegram style).
     * Zero second WebView -> minimal RAM footprint so HyperOS/MIUI never kills Pokémon GO.
     */
    private void buildQuickMenuBody(LinearLayout root) {
        android.content.SharedPreferences prefs = getSharedPreferences(TelemetryLogger.PREFS_NAME, MODE_PRIVATE);
        String savedSearchCode = prefs.getString("quick_search_code", "");
        String savedCleanerCode = prefs.getString("quick_cleaner_code", "");

        TextView sub = new TextView(this);
        sub.setText("Accesos rápidos sobre Pokémon GO (consumo mínimo de RAM)");
        sub.setTextColor(Color.parseColor("#949BA4"));
        sub.setTextSize(10.5f);
        sub.setPadding(0, dp(4), 0, dp(8));
        root.addView(sub);

        // Row 1: Scanner shortcuts
        LinearLayout scanRow = new LinearLayout(this);
        scanRow.setOrientation(LinearLayout.HORIZONTAL);
        scanRow.setPadding(0, 0, 0, dp(6));
        scanRow.addView(buildSmallSecondaryButton("IV", v -> {
            activeTab = "iv";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        scanRow.addView(buildSmallSecondaryButton("PvP", v -> {
            activeTab = "pvp";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        scanRow.addView(buildSmallSecondaryButton("XXL", v -> {
            activeTab = "xxl";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        scanRow.addView(buildSmallSecondaryButton("Captura β", v -> {
            activeTab = "catch";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        root.addView(scanRow);

        // Row 2: Instant clipboard codes
        LinearLayout codeRow = new LinearLayout(this);
        codeRow.setOrientation(LinearLayout.HORIZONTAL);
        codeRow.setPadding(0, 0, 0, dp(6));
        codeRow.addView(buildSmallSecondaryButton("Copiar código GO", v -> {
            if (savedSearchCode == null || savedSearchCode.trim().isEmpty()) {
                Toast.makeText(this, "Abre TradeSync PG para sincronizar tu código", Toast.LENGTH_SHORT).show();
            } else {
                copyRawToClipboard("Código Pokémon GO", savedSearchCode, false);
                Toast.makeText(this, "Código Pokémon GO copiado", Toast.LENGTH_SHORT).show();
                closePanel();
            }
        }));
        codeRow.addView(buildSmallSecondaryButton("Limpiar bolsa", v -> {
            if (savedCleanerCode == null || savedCleanerCode.trim().isEmpty()) {
                launchMainAppSection("cleaner");
            } else {
                copyRawToClipboard("Limpiar Inventario", savedCleanerCode, false);
                Toast.makeText(this, "Filtro de limpieza copiado", Toast.LENGTH_SHORT).show();
                closePanel();
            }
        }));
        root.addView(codeRow);

        // Row 3: Deep links & social OCR shortcuts
        LinearLayout navRow = new LinearLayout(this);
        navRow.setOrientation(LinearLayout.HORIZONTAL);
        navRow.setPadding(0, 0, 0, dp(8));
        navRow.addView(buildSmallSecondaryButton("XP Amistad", v -> {
            activeTab = "friendship";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        navRow.addView(buildSmallSecondaryButton("Postal Viv", v -> {
            activeTab = "postcard";
            surfaceViewMode = "scanner";
            if (mediaProjection != null && persistentVirtualDisplay != null) captureAndScanThenOpenPanel();
            else openFloatingPanel(null, null, false);
        }));
        navRow.addView(buildSmallSecondaryButton("Pokédex", v -> launchMainAppSection("pokedex")));
        root.addView(navRow);

        LinearLayout footer = new LinearLayout(this);
        footer.setOrientation(LinearLayout.HORIZONTAL);
        Button openFull = buildPrimaryButton("Abrir app completa", getTeamPrimaryColor());
        openFull.setOnClickListener(v -> launchMainAppSection("home"));
        footer.addView(openFull);
        footer.addView(buildHideButton());
        root.addView(footer);
    }

    private Button buildTabButton(String label, boolean active, int activeColor) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setSingleLine(true);
        b.setTextSize(10.2f);
        b.setPadding(dp(2), 0, dp(2), 0);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(active ? Color.parseColor("#0F1117") : Color.parseColor("#B5BAC1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(active ? activeColor : Color.parseColor("#2B2D37"));
        bg.setCornerRadius(dp(10));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(34), 1f);
        lp.setMargins(dp(2), 0, dp(2), 0);
        b.setLayoutParams(lp);
        return b;
    }

    private PvpQuickRank.SmartOverlayResult evaluateCurrentPvpOverlay() {
        if (currentSpecies.isEmpty() || !hasIvData) return null;
        ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
        if (sp == null) return null;
        CatchIvEstimator.CombatStats stats = CatchIvEstimator.getByDexAndForm(sp.dexId, sp.formId);
        if (stats == null) return null;
        return PvpQuickRank.evaluateSmartOverlay(
            sp.dexId, sp.formId, stats, currentAtk, currentDef, currentSta
        );
    }

    private String formatPvpQuickBadge() {
        PvpQuickRank.SmartOverlayResult res = evaluateCurrentPvpOverlay();
        return res != null ? res.summaryText : "";
    }

    private void buildCompactBody(LinearLayout root) {
        TextView summaryTv = new TextView(this);
        summaryTv.setTextColor(Color.parseColor("#F2F3F5"));
        summaryTv.setTextSize(14);
        summaryTv.setTypeface(Typeface.DEFAULT_BOLD);
        summaryTv.setPadding(0, dp(4), 0, dp(2));

        TextView subTv = new TextView(this);
        subTv.setTextColor(Color.parseColor("#949BA4"));
        subTv.setTextSize(11);
        subTv.setMaxLines(2);
        subTv.setPadding(0, 0, 0, dp(6));

        if ("xxl".equals(activeTab)) {
            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            if (sp != null && currentHeightM > 0 && currentWeightKg > 0) {
                ShowcaseCalculator.ScoreResult sc = ShowcaseCalculator.calculate(
                    sp, currentHeightM, currentWeightKg,
                    currentAtk, currentDef, currentSta,
                    hasIvData, currentIsXxl, currentBuddyMode
                );
                summaryTv.setText(sp.name + " · " + sc.rangeText() + " pts");
                summaryTv.setTextColor(Color.parseColor("#FDE68A"));
                subTv.setText(String.format(Locale.US, "%.2fm · %.2fkg%s", currentHeightM, currentWeightKg, currentIsXxl ? " · XXL" : ""));
            } else {
                summaryTv.setText("XXL · Sin datos");
                subTv.setText("Pulsa Escanear en la ficha");
            }
        } else if ("catch".equals(activeTab)) {
            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            if (sp != null && currentCatchCp >= 10) {
                Double ringProb = (currentRing != null && currentRing.detected) ? currentRing.catchProb : null;
                CatchIvEstimator.EstimateResult est = CatchIvEstimator.estimate(
                    sp.dexId, currentCatchCp, ringProb, currentBallMult, currentWeatherBoost
                );
                summaryTv.setText(sp.name + " · IV " + (est != null && est.valid ? est.rangeText() : "—"));
                summaryTv.setTextColor(Color.parseColor("#4ADE80"));
                subTv.setText("PC " + currentCatchCp + (est != null && est.valid ? " · Nv." + est.minLevel + "-" + est.maxLevel : ""));
            } else {
                summaryTv.setText("Captura β · Sin datos");
                subTv.setText("Escanea encuentro salvaje");
            }
        } else if ("friendship".equals(activeTab) || "postcard".equals(activeTab)) {
            boolean isPostcardMode = "postcard".equals(activeTab);
            if (isPostcardMode && lastPostcardScan != null && lastPostcardScan.found) {
                summaryTv.setText("🦋 " + (lastPostcardScan.primaryPatternEs.isEmpty() ? "Postal" : lastPostcardScan.primaryPatternEs));
                summaryTv.setTextColor(Color.parseColor("#38BDF8"));
                subTv.setText(lastPostcardScan.formattedOverlaySummary());
            } else if (!isPostcardMode && lastFriendshipScan != null && lastFriendshipScan.found) {
                int xp = lastFriendshipScan.baseXp();
                summaryTv.setText(
                    (lastFriendshipScan.trainerName.isEmpty() ? "Amistad" : lastFriendshipScan.trainerName)
                        + " · " + lastFriendshipScan.pointsRemaining + " pt"
                        + (lastFriendshipScan.pointsRemaining == 1 ? "" : "s")
                );
                summaryTv.setTextColor(Color.parseColor("#34D399"));
                subTv.setText(
                    lastFriendshipScan.tierLabelEs()
                        + " · " + (xp / 1000) + "k / " + ((xp * 2) / 1000) + "k 🥚"
                        + (lastFriendshipScan.isLuckyFriend ? " · ✨ Suerte" : "")
                );
            } else if (lastPostcardScan != null && lastPostcardScan.found) {
                summaryTv.setText("🦋 " + (lastPostcardScan.primaryPatternEs.isEmpty() ? "Postal" : lastPostcardScan.primaryPatternEs));
                summaryTv.setTextColor(Color.parseColor("#38BDF8"));
                subTv.setText(lastPostcardScan.formattedOverlaySummary());
            } else if (lastFriendshipScan != null && lastFriendshipScan.found) {
                int xp = lastFriendshipScan.baseXp();
                summaryTv.setText(
                    (lastFriendshipScan.trainerName.isEmpty() ? "Amistad" : lastFriendshipScan.trainerName)
                        + " · " + lastFriendshipScan.pointsRemaining + " pt"
                        + (lastFriendshipScan.pointsRemaining == 1 ? "" : "s")
                );
                summaryTv.setTextColor(Color.parseColor("#34D399"));
                subTv.setText(
                    lastFriendshipScan.tierLabelEs()
                        + " · " + (xp / 1000) + "k / " + ((xp * 2) / 1000) + "k 🥚"
                        + (lastFriendshipScan.isLuckyFriend ? " · ✨ Suerte" : "")
                );
            } else {
                summaryTv.setText(isPostcardMode ? "Postal Vivillon · Sin datos" : "Amistad / Postal · Sin datos");
                subTv.setText(
                    isPostcardMode
                        ? "Abre un regalo en Pokémon GO y pulsa Escanear"
                        : "Abre corazones o un regalo y pulsa Escanear"
                );
            }
        } else if ("pvp".equals(activeTab)) {
            PvpQuickRank.SmartOverlayResult pvpEval = evaluateCurrentPvpOverlay();
            if (pvpEval != null) {
                summaryTv.setText(pvpEval.bestNickname + " (" + currentAtk + "/" + currentDef + "/" + currentSta + ")");
                summaryTv.setTextColor(pvpEval.isRecommended ? Color.parseColor("#34D399") : Color.parseColor("#A5B4FC"));
                subTv.setText(pvpEval.summaryText);
            } else {
                summaryTv.setText("PvP · Sin datos");
                subTv.setText("Abre Valoración y pulsa Escanear");
            }
        } else {
            if (!currentSpecies.isEmpty() && hasIvData) {
                int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
                summaryTv.setText(formatNickname() + " (" + currentAtk + "/" + currentDef + "/" + currentSta + " · " + pct + "%)");
                String pvpLine = formatPvpQuickBadge();
                subTv.setText(pvpLine.isEmpty() ? "Toca Copiar o ⤢ para editar" : pvpLine);
            } else {
                summaryTv.setText("IV · Sin datos");
                subTv.setText("Abre Valoración y pulsa Escanear");
            }
        }

        root.addView(summaryTv);
        root.addView(subTv);

        LinearLayout compactRow = new LinearLayout(this);
        compactRow.setOrientation(LinearLayout.HORIZONTAL);
        if (("iv".equals(activeTab) || "pvp".equals(activeTab)) && !currentSpecies.isEmpty()) {
            Button copyBtn = buildPrimaryButton(
                "pvp".equals(activeTab) ? "Copiar PvP" : "Copiar",
                "pvp".equals(activeTab) ? Color.parseColor("#818CF8") : getTeamPrimaryColor()
            );
            copyBtn.setOnClickListener(v -> {
                if ("pvp".equals(activeTab)) copyPvpNicknameToClipboard();
                else copyNicknameToClipboard();
                closePanel();
            });
            compactRow.addView(copyBtn);
        }
        Button expandBtn = buildSmallSecondaryButton("Expandir", v -> {
            compactMode = false;
            openFloatingPanel(null, null, false);
        });
        compactRow.addView(expandBtn);
        root.addView(compactRow);
    }

    private Button buildSmallSecondaryButton(String label, View.OnClickListener listener) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setTextSize(11);
        b.setTextColor(Color.parseColor("#CBD5E1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#2B2D37"));
        bg.setCornerRadius(dp(10));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(34), 1f);
        lp.setMargins(dp(3), 0, dp(3), 0);
        b.setLayoutParams(lp);
        b.setOnClickListener(listener);
        return b;
    }

    private void buildHistorySection(
        LinearLayout root,
        String scanStatusNote,
        String scanWarningNote,
        boolean isHardError
    ) {
        Button histBtn = new Button(this);
        histBtn.setText((showHistoryDrawer ? "▾ " : "▸ ") + "Historial reciente (" + scanHistory.size() + ")");
        histBtn.setAllCaps(false);
        histBtn.setTextSize(10.5f);
        histBtn.setTextColor(Color.parseColor("#949BA4"));
        histBtn.setBackgroundColor(Color.TRANSPARENT);
        histBtn.setGravity(Gravity.START | Gravity.CENTER_VERTICAL);
        histBtn.setPadding(dp(2), dp(6), dp(2), dp(2));
        histBtn.setOnClickListener(v -> {
            showHistoryDrawer = !showHistoryDrawer;
            openFloatingPanel(scanStatusNote, scanWarningNote, isHardError);
        });
        root.addView(histBtn);

        if (showHistoryDrawer) {
            LinearLayout list = new LinearLayout(this);
            list.setOrientation(LinearLayout.VERTICAL);
            GradientDrawable bg = new GradientDrawable();
            bg.setColor(Color.parseColor("#161820"));
            bg.setCornerRadius(dp(10));
            list.setBackground(bg);
            list.setPadding(dp(8), dp(6), dp(8), dp(6));
            for (OverlayScanHistory.Entry entry : scanHistory.getAll()) {
                TextView row = new TextView(this);
                row.setText(entry.time + " [" + entry.mode + "] " + entry.summary);
                row.setTextColor(Color.parseColor("#CBD5E1"));
                row.setTextSize(10f);
                row.setPadding(0, dp(2), 0, dp(2));
                list.addView(row);
            }
            root.addView(list);
        }
    }

    private void buildIvTabContent(LinearLayout root) {
        LinearLayout heroCard = new LinearLayout(this);
        heroCard.setOrientation(LinearLayout.VERTICAL);
        heroCard.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable heroBg = new GradientDrawable();
        heroBg.setColor(Color.parseColor("#181C26"));
        heroBg.setCornerRadius(dp(12));
        heroBg.setStroke(dp(1), getTeamPrimaryColor());
        heroCard.setBackground(heroBg);

        LinearLayout topRow = new LinearLayout(this);
        topRow.setOrientation(LinearLayout.HORIZONTAL);
        topRow.setGravity(Gravity.CENTER_VERTICAL);

        TextView bigPctTv = new TextView(this);
        bigPctTv.setTextColor(Color.parseColor("#F2F3F5"));
        bigPctTv.setTextSize(26);
        bigPctTv.setTypeface(Typeface.DEFAULT_BOLD);
        bigPctTv.setPadding(0, 0, dp(10), 0);
        topRow.addView(bigPctTv);

        LinearLayout metaCol = new LinearLayout(this);
        metaCol.setOrientation(LinearLayout.VERTICAL);
        metaCol.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));

        TextView speciesLineTv = new TextView(this);
        speciesLineTv.setTextColor(Color.parseColor("#F2F3F5"));
        speciesLineTv.setTextSize(12.5f);
        speciesLineTv.setTypeface(Typeface.DEFAULT_BOLD);
        metaCol.addView(speciesLineTv);

        TextView ivTripleTv = new TextView(this);
        ivTripleTv.setTextColor(Color.parseColor("#CBD5E1"));
        ivTripleTv.setTextSize(12f);
        ivTripleTv.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        metaCol.addView(ivTripleTv);

        topRow.addView(metaCol);
        heroCard.addView(topRow);

        TextView pvpRankTv = new TextView(this);
        pvpRankTv.setTextColor(Color.parseColor("#93C5FD"));
        pvpRankTv.setTextSize(11);
        pvpRankTv.setMaxLines(2);
        pvpRankTv.setTypeface(Typeface.DEFAULT_BOLD);
        pvpRankTv.setPadding(0, dp(4), 0, 0);
        heroCard.addView(pvpRankTv);

        TextView autoCopiedTv = new TextView(this);
        autoCopiedTv.setTextColor(Color.parseColor("#4ADE80"));
        autoCopiedTv.setTextSize(10.5f);
        autoCopiedTv.setPadding(0, dp(2), 0, 0);
        heroCard.addView(autoCopiedTv);

        root.addView(heroCard);

        Runnable updatePreview = () -> {
            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            if (currentSpecies.isEmpty() && !hasIvData) {
                bigPctTv.setText("—%");
                speciesLineTv.setText("Abre Valoración y toca Escanear");
                ivTripleTv.setText("IV — / — / —");
                pvpRankTv.setVisibility(View.GONE);
                autoCopiedTv.setVisibility(View.GONE);
                return;
            }
            int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
            bigPctTv.setText(pct + "%");
            bigPctTv.setTextColor(pct == 100 ? Color.parseColor("#FDE047") : Color.parseColor("#F2F3F5"));
            String dexPrefix = sp != null ? String.format(Locale.US, "#%03d ", sp.dexId) : "";
            speciesLineTv.setText(dexPrefix + (sp != null ? sp.name : currentSpecies));
            ivTripleTv.setText("IV " + currentAtk + "  " + currentDef + "  " + currentSta);

            String pvpLine = formatPvpQuickBadge();
            if (!pvpLine.isEmpty()) {
                if (pvpLine.startsWith("★")) {
                    pvpRankTv.setTextColor(Color.parseColor("#34D399"));
                } else if (pvpLine.contains("IV bajos")) {
                    pvpRankTv.setTextColor(Color.parseColor("#FBBF24"));
                } else if (pvpLine.startsWith("Fuera de meta")) {
                    pvpRankTv.setTextColor(Color.parseColor("#94A3B8"));
                } else {
                    pvpRankTv.setTextColor(Color.parseColor("#93C5FD"));
                }
                pvpRankTv.setText("PvP · " + pvpLine);
                pvpRankTv.setVisibility(View.VISIBLE);
            } else {
                pvpRankTv.setVisibility(View.GONE);
            }

            String nick = formatNickname();
            autoCopiedTv.setText("✓ Portapapeles: " + nick);
            autoCopiedTv.setVisibility(View.VISIBLE);
        };

        if (showAdvancedInputs) {
            EditText speciesEt = styledInput(currentSpecies, "Escanea o escribe Pokémon...", InputType.TYPE_CLASS_TEXT);
            LinearLayout.LayoutParams spLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT
            );
            spLp.setMargins(0, dp(6), 0, dp(4));
            speciesEt.setLayoutParams(spLp);
            root.addView(speciesEt);
            speciesEt.addTextChangedListener(new SimpleWatcher(s -> {
                currentSpecies = s.trim();
                updatePreview.run();
            }));

            addIvSlider(root, "ATQ", currentAtk, val -> { currentAtk = val; hasIvData = true; updatePreview.run(); });
            addIvSlider(root, "DEF", currentDef, val -> { currentDef = val; hasIvData = true; updatePreview.run(); });
            addIvSlider(root, "EST", currentSta, val -> { currentSta = val; hasIvData = true; updatePreview.run(); });

            LinearLayout levelRow = new LinearLayout(this);
            levelRow.setOrientation(LinearLayout.HORIZONTAL);
            levelRow.setPadding(0, dp(4), 0, dp(6));
            addSmallBtn(levelRow, "<40", v -> { currentLevel = 25; updatePreview.run(); });
            addSmallBtn(levelRow, "40+ " + tickSymbol, v -> { currentLevel = 40; updatePreview.run(); });
            addSmallBtn(levelRow, "50 " + tickSymbol + tickSymbol, v -> { currentLevel = 50; updatePreview.run(); });
            root.addView(levelRow);
        }

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.setPadding(0, dp(6), 0, 0);

        Button copyBtn = buildPrimaryButton("Copiar mote", getTeamPrimaryColor());
        copyBtn.setOnClickListener(v -> {
            if (currentSpecies.isEmpty()) {
                Toast.makeText(this, "Escanea o escribe un Pokémon primero", Toast.LENGTH_SHORT).show();
                return;
            }
            copyNicknameToClipboard();
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildSmallSecondaryButton(showAdvancedInputs ? "Compactar" : "Ajustar", v -> {
            showAdvancedInputs = !showAdvancedInputs;
            openFloatingPanel(null, null, false);
        }));
        actions.addView(buildHideButton());

        root.addView(actions);
        updatePreview.run();
    }

    private void buildPvpTabContent(LinearLayout root) {
        LinearLayout heroCard = new LinearLayout(this);
        heroCard.setOrientation(LinearLayout.VERTICAL);
        heroCard.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable heroBg = new GradientDrawable();
        heroBg.setColor(Color.parseColor("#181C2A"));
        heroBg.setCornerRadius(dp(12));
        heroBg.setStroke(dp(1), Color.parseColor("#818CF8"));
        heroCard.setBackground(heroBg);

        TextView speciesLineTv = new TextView(this);
        speciesLineTv.setTextColor(Color.parseColor("#F2F3F5"));
        speciesLineTv.setTextSize(12.5f);
        speciesLineTv.setTypeface(Typeface.DEFAULT_BOLD);
        heroCard.addView(speciesLineTv);

        TextView verdictTv = new TextView(this);
        verdictTv.setTextColor(Color.parseColor("#34D399"));
        verdictTv.setTextSize(11.5f);
        verdictTv.setMaxLines(2);
        verdictTv.setTypeface(Typeface.DEFAULT_BOLD);
        verdictTv.setPadding(0, dp(3), 0, 0);
        heroCard.addView(verdictTv);

        TextView autoCopiedTv = new TextView(this);
        autoCopiedTv.setTextColor(Color.parseColor("#4ADE80"));
        autoCopiedTv.setTextSize(11f);
        autoCopiedTv.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        autoCopiedTv.setPadding(0, dp(3), 0, 0);
        heroCard.addView(autoCopiedTv);

        root.addView(heroCard);

        // Quick 3-league copy row (Great / Ultra / Master)
        LinearLayout leagueCopyRow = new LinearLayout(this);
        leagueCopyRow.setOrientation(LinearLayout.HORIZONTAL);
        leagueCopyRow.setPadding(0, dp(6), 0, 0);
        root.addView(leagueCopyRow);

        Runnable updatePvpPreview = () -> {
            leagueCopyRow.removeAllViews();
            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            PvpQuickRank.SmartOverlayResult eval = evaluateCurrentPvpOverlay();

            if (eval == null) {
                speciesLineTv.setText("Escáner PvP · Sin datos");
                verdictTv.setText("Abre Valoración y pulsa Escanear");
                verdictTv.setTextColor(Color.parseColor("#949BA4"));
                autoCopiedTv.setVisibility(View.GONE);
                leagueCopyRow.setVisibility(View.GONE);
                return;
            }

            String dexPrefix = sp != null ? String.format(Locale.US, "#%03d ", sp.dexId) : "";
            speciesLineTv.setText(
                dexPrefix + (sp != null ? sp.name : currentSpecies) +
                " · IV " + currentAtk + "/" + currentDef + "/" + currentSta
            );

            verdictTv.setText(eval.summaryText);
            if (eval.isRecommended) {
                verdictTv.setTextColor(Color.parseColor("#34D399"));
            } else if (eval.isMetaLowIv) {
                verdictTv.setTextColor(Color.parseColor("#FBBF24"));
            } else if (eval.summaryText.startsWith("Fuera de meta")) {
                verdictTv.setTextColor(Color.parseColor("#94A3B8"));
            } else {
                verdictTv.setTextColor(Color.parseColor("#93C5FD"));
            }

            autoCopiedTv.setText("✓ Mote PvP: " + eval.bestNickname);
            autoCopiedTv.setVisibility(View.VISIBLE);

            leagueCopyRow.setVisibility(View.VISIBLE);
            if (!eval.greatNickname.isEmpty()) {
                leagueCopyRow.addView(buildSmallSecondaryButton("Sup #" + eval.greatIvRank, v -> {
                    copyRawToClipboard("PoGO PvP Nickname", eval.greatNickname, false);
                    Toast.makeText(this, "Copiado: " + eval.greatNickname, Toast.LENGTH_SHORT).show();
                    closePanel();
                }));
            }
            if (!eval.ultraNickname.isEmpty()) {
                leagueCopyRow.addView(buildSmallSecondaryButton("Ult #" + eval.ultraIvRank, v -> {
                    copyRawToClipboard("PoGO PvP Nickname", eval.ultraNickname, false);
                    Toast.makeText(this, "Copiado: " + eval.ultraNickname, Toast.LENGTH_SHORT).show();
                    closePanel();
                }));
            }
            if (!eval.masterNickname.isEmpty()) {
                leagueCopyRow.addView(buildSmallSecondaryButton("Mst #" + eval.masterIvRank, v -> {
                    copyRawToClipboard("PoGO PvP Nickname", eval.masterNickname, false);
                    Toast.makeText(this, "Copiado: " + eval.masterNickname, Toast.LENGTH_SHORT).show();
                    closePanel();
                }));
            }
        };

        if (showAdvancedInputs) {
            EditText speciesEt = styledInput(currentSpecies, "Escanea o escribe Pokémon...", InputType.TYPE_CLASS_TEXT);
            LinearLayout.LayoutParams spLp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT
            );
            spLp.setMargins(0, dp(6), 0, dp(4));
            speciesEt.setLayoutParams(spLp);
            root.addView(speciesEt);
            speciesEt.addTextChangedListener(new SimpleWatcher(s -> {
                currentSpecies = s.trim();
                updatePvpPreview.run();
            }));

            addIvSlider(root, "ATQ", currentAtk, val -> { currentAtk = val; hasIvData = true; updatePvpPreview.run(); });
            addIvSlider(root, "DEF", currentDef, val -> { currentDef = val; hasIvData = true; updatePvpPreview.run(); });
            addIvSlider(root, "EST", currentSta, val -> { currentSta = val; hasIvData = true; updatePvpPreview.run(); });
        }

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.setPadding(0, dp(6), 0, 0);

        Button copyBtn = buildPrimaryButton("Copiar mote PvP", Color.parseColor("#818CF8"));
        copyBtn.setOnClickListener(v -> {
            if (currentSpecies.isEmpty() || !hasIvData) {
                Toast.makeText(this, "Escanea un Pokémon primero", Toast.LENGTH_SHORT).show();
                return;
            }
            copyPvpNicknameToClipboard();
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildSmallSecondaryButton(showAdvancedInputs ? "Compactar" : "Ajustar", v -> {
            showAdvancedInputs = !showAdvancedInputs;
            openFloatingPanel(null, null, false);
        }));
        actions.addView(buildHideButton());

        root.addView(actions);
        updatePvpPreview.run();
    }

    private void buildFriendshipTabContent(LinearLayout root) {
        final boolean isPostcardMode = "postcard".equals(activeTab);

        // Quick 2-pill toggle between Friendship XP and Vivillon Postcard OCR
        LinearLayout subModeRow = new LinearLayout(this);
        subModeRow.setOrientation(LinearLayout.HORIZONTAL);
        subModeRow.setPadding(0, 0, 0, dp(6));
        Button xpPill = buildTabButton("Amistad XP", !isPostcardMode, Color.parseColor("#34D399"));
        xpPill.setOnClickListener(v -> {
            if (isPostcardMode) {
                activeTab = "friendship";
                openFloatingPanel(null, null, false);
            }
        });
        Button postPill = buildTabButton("Postal Vivillon", isPostcardMode, Color.parseColor("#38BDF8"));
        postPill.setOnClickListener(v -> {
            if (!isPostcardMode) {
                activeTab = "postcard";
                openFloatingPanel(null, null, false);
            }
        });
        subModeRow.addView(xpPill);
        subModeRow.addView(postPill);
        root.addView(subModeRow);

        LinearLayout heroCard = new LinearLayout(this);
        heroCard.setOrientation(LinearLayout.VERTICAL);
        heroCard.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable heroBg = new GradientDrawable();
        heroBg.setColor(Color.parseColor(isPostcardMode ? "#12202B" : "#142220"));
        heroBg.setCornerRadius(dp(12));
        heroBg.setStroke(dp(1), Color.parseColor(isPostcardMode ? "#38BDF8" : "#34D399"));
        heroCard.setBackground(heroBg);

        TextView titleTv = new TextView(this);
        titleTv.setTextColor(Color.parseColor("#F2F3F5"));
        titleTv.setTextSize(13f);
        titleTv.setTypeface(Typeface.DEFAULT_BOLD);
        heroCard.addView(titleTv);

        TextView detailTv = new TextView(this);
        detailTv.setTextColor(Color.parseColor(isPostcardMode ? "#7DD3FC" : "#A7F3D0"));
        detailTv.setTextSize(11.5f);
        detailTv.setMaxLines(4);
        detailTv.setPadding(0, dp(3), 0, 0);
        heroCard.addView(detailTv);

        TextView hintTv = new TextView(this);
        hintTv.setTextColor(Color.parseColor("#94A3B8"));
        hintTv.setTextSize(10f);
        hintTv.setPadding(0, dp(4), 0, 0);
        heroCard.addView(hintTv);

        if (isPostcardMode && lastPostcardScan != null && lastPostcardScan.found) {
            titleTv.setText(
                "🦋 " + (lastPostcardScan.primaryPatternEs.isEmpty() ? "Postal detectada" : lastPostcardScan.primaryPatternEs)
            );
            detailTv.setTextColor(Color.parseColor("#7DD3FC"));
            detailTv.setText(lastPostcardScan.formattedOverlaySummary());
            hintTv.setText(
                lastPostcardScan.exact
                    ? "✓ Guardado en TradeSync PG → Escáner de Postales y lista de XP."
                    : "Zona fronteriza: abre Postales en la app para confirmar o corregir."
            );
        } else if (!isPostcardMode && lastFriendshipScan != null && lastFriendshipScan.found) {
            int xp = lastFriendshipScan.baseXp();
            String luckyTag = lastFriendshipScan.isLuckyFriend ? " ✨ Suerte" : "";
            titleTv.setText(
                (lastFriendshipScan.trainerName.isEmpty() ? "Amistad detectada" : lastFriendshipScan.trainerName)
                    + luckyTag
            );
            detailTv.setText(
                lastFriendshipScan.tierLabelEs()
                    + " · Faltan " + lastFriendshipScan.pointsRemaining
                    + " pt" + (lastFriendshipScan.pointsRemaining == 1 ? "" : "s")
                    + "\nXP: " + (xp / 1000) + "k · Huevo Suerte: " + ((xp * 2) / 1000) + "k 🥚"
            );
            hintTv.setText("✓ Guardado automáticamente en TradeSync PG → XP y Huevo Suerte");
        } else if (lastPostcardScan != null && lastPostcardScan.found) {
            titleTv.setText(
                "🦋 " + (lastPostcardScan.primaryPatternEs.isEmpty() ? "Postal detectada" : lastPostcardScan.primaryPatternEs)
            );
            detailTv.setTextColor(Color.parseColor("#7DD3FC"));
            detailTv.setText(lastPostcardScan.formattedOverlaySummary());
            hintTv.setText(
                lastPostcardScan.exact
                    ? "✓ Guardado en TradeSync PG → Escáner de Postales y lista de XP."
                    : "Zona fronteriza: abre Postales en la app para confirmar o corregir."
            );
        } else if (isPostcardMode) {
            titleTv.setText("Escáner OCR de Postales Vivillon");
            detailTv.setTextColor(Color.parseColor("#CBD5E1"));
            detailTv.setText("Abre un regalo en Pokémon GO (donde aparece 'Saludos desde...') y pulsa Escanear.");
            hintTv.setText("Lee ubicación y remitente automáticamente y te dice el patrón Vivillon exacto o posibles.");
        } else {
            titleTv.setText("Escáner de Amistad XP y Postales");
            detailTv.setTextColor(Color.parseColor("#CBD5E1"));
            detailTv.setText("Abre los corazones de un amigo o una postal de regalo y pulsa Escanear.");
            hintTv.setText("Detecta automáticamente nivel/XP (+150k Inquebrantable) o patrón de Vivillon.");
        }

        root.addView(heroCard);

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.setPadding(0, dp(6), 0, 0);
        Button openAppBtn = buildPrimaryButton(
            isPostcardMode ? "Abrir Postales" : "Abrir Amistad XP",
            Color.parseColor(isPostcardMode ? "#38BDF8" : "#34D399")
        );
        openAppBtn.setOnClickListener(v -> launchMainAppSection(isPostcardMode ? "postcard" : "friendship"));
        actions.addView(openAppBtn);
        actions.addView(buildHideButton());
        root.addView(actions);
    }

    private void buildXxlTabContent(LinearLayout root) {
        LinearLayout scoreBox = new LinearLayout(this);
        scoreBox.setOrientation(LinearLayout.VERTICAL);
        scoreBox.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable scoreBg = new GradientDrawable();
        scoreBg.setColor(Color.parseColor("#2A2212"));
        scoreBg.setCornerRadius(dp(12));
        scoreBg.setStroke(dp(1), Color.parseColor("#F0B232"));
        scoreBox.setBackground(scoreBg);

        LinearLayout scoreHeader = new LinearLayout(this);
        scoreHeader.setOrientation(LinearLayout.HORIZONTAL);
        scoreHeader.setGravity(Gravity.CENTER_VERTICAL);

        TextView scoreMainTv = new TextView(this);
        scoreMainTv.setTextColor(Color.parseColor("#FDE68A"));
        scoreMainTv.setTextSize(24);
        scoreMainTv.setTypeface(Typeface.DEFAULT_BOLD);
        scoreMainTv.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        scoreHeader.addView(scoreMainTv);

        TextView top5BadgeTv = new TextView(this);
        top5BadgeTv.setTextSize(10);
        top5BadgeTv.setTypeface(Typeface.DEFAULT_BOLD);
        top5BadgeTv.setPadding(dp(7), dp(3), dp(7), dp(3));
        scoreHeader.addView(top5BadgeTv);
        scoreBox.addView(scoreHeader);

        TextView speciesInfoTv = new TextView(this);
        speciesInfoTv.setTextColor(Color.parseColor("#F2F3F5"));
        speciesInfoTv.setTextSize(11.5f);
        speciesInfoTv.setTypeface(Typeface.DEFAULT_BOLD);
        speciesInfoTv.setPadding(0, dp(2), 0, 0);
        scoreBox.addView(speciesInfoTv);

        TextView breakdownTv = new TextView(this);
        breakdownTv.setTextColor(Color.parseColor("#CBD5E1"));
        breakdownTv.setTextSize(10.5f);
        scoreBox.addView(breakdownTv);

        TextView approxWarnTv = new TextView(this);
        approxWarnTv.setTextColor(Color.parseColor("#FBBF24"));
        approxWarnTv.setTextSize(10);
        approxWarnTv.setPadding(0, dp(3), 0, 0);
        approxWarnTv.setVisibility(View.GONE);
        scoreBox.addView(approxWarnTv);

        root.addView(scoreBox);

        // Quick form/size selector for ALL multi-form species (regional forms like Alola/Galar/Hisui/Paldea + same-type forms like Pumpkaboo, Lycanroc, Dialga, Palkia, Giratina, Kyurem)
        ShowcaseCalculator.SpeciesSize activeSpForForms = ShowcaseCalculator.findForUserInput(currentSpecies);
        if (activeSpForForms != null && ShowcaseCalculator.hasAnyFormVariants(activeSpForForms.dexId)) {
            List<ShowcaseCalculator.SpeciesSize> formOptions = ShowcaseCalculator.getAllFormSelectorOptions(activeSpForForms.dexId);
            if (formOptions.size() >= 2) {
                LinearLayout formRow = new LinearLayout(this);
                formRow.setOrientation(LinearLayout.HORIZONTAL);
                formRow.setPadding(0, dp(6), 0, dp(2));
                int shown = Math.min(4, formOptions.size());
                for (int i = 0; i < shown; i++) {
                    final ShowcaseCalculator.SpeciesSize vSp = formOptions.get(i);
                    String shortLabel = vSp.formId.isEmpty() ? "Normal" : vSp.name;
                    if (!vSp.formId.isEmpty()) {
                        int spaceIdx = shortLabel.lastIndexOf(' ');
                        if (spaceIdx > 0 && spaceIdx < shortLabel.length() - 1) {
                            shortLabel = shortLabel.substring(spaceIdx + 1);
                        }
                    }
                    boolean selected = vSp.name.equalsIgnoreCase(activeSpForForms.name);
                    Button fBtn = new Button(this);
                    styleCatchChip(fBtn, shortLabel, selected, Color.parseColor("#F0B232"));
                    fBtn.setOnClickListener(v -> {
                        currentSpecies = vSp.name;
                        lastCleanSpecies = vSp.name;
                        ShowcaseCalculator.ScoreResult rescored = ShowcaseCalculator.calculate(
                            vSp, currentHeightM, currentWeightKg,
                            currentAtk, currentDef, currentSta,
                            hasIvData, currentIsXxl, currentBuddyMode
                        );
                        if (rescored.exactPoints > 0) {
                            String tag = ShowcaseCalculator.formatAutoCopyLabel(rescored);
                            copyRawToClipboard("PoGO XXL Score", tag, false);
                            lastAutoCopiedText = tag;
                        }
                        openFloatingPanel(null, null, false);
                    });
                    formRow.addView(fBtn);
                }
                root.addView(formRow);
            }
        }

        Button copyBtn = buildPrimaryButton("Copiar XXL", Color.parseColor("#F0B232"));
        final ShowcaseCalculator.ScoreResult[] latestScore = new ShowcaseCalculator.ScoreResult[1];

        Runnable updateXxlScore = () -> {
            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            ShowcaseCalculator.ScoreResult res = ShowcaseCalculator.calculate(
                sp,
                currentHeightM,
                currentWeightKg,
                currentAtk,
                currentDef,
                currentSta,
                hasIvData,
                currentIsXxl,
                currentBuddyMode
            );
            latestScore[0] = res;
            if (res.exactPoints <= 0) {
                scoreMainTv.setText("— pts");
                top5BadgeTv.setVisibility(View.GONE);
                speciesInfoTv.setText(sp != null ? (String.format(Locale.US, "#%03d ", sp.dexId) + sp.name) : "Escanea ficha para 1 toque XXL");
                breakdownTv.setText("Toca Escanear sobre la ficha del Pokémon");
                approxWarnTv.setVisibility(View.GONE);
                copyBtn.setText("Sin datos");
            } else {
                scoreMainTv.setText(res.rangeText() + " pts");
                OverlayTop5Store.EvalResult t5 = lastTop5Eval != null
                    ? lastTop5Eval
                    : (sp != null ? OverlayTop5Store.evaluate(OverlayTop5Store.getScores(this, sp.dexId), res.exactPoints) : null);
                if (t5 != null) {
                    top5BadgeTv.setVisibility(View.VISIBLE);
                    GradientDrawable t5Bg = new GradientDrawable();
                    t5Bg.setCornerRadius(dp(8));
                    if (t5.entersTop5) {
                        top5BadgeTv.setText(t5.firstRecord ? "★ Top #1" : ("★ Top #" + t5.rank));
                        top5BadgeTv.setTextColor(Color.parseColor("#052E16"));
                        t5Bg.setColor(Color.parseColor("#4ADE80"));
                    } else {
                        top5BadgeTv.setText("Transferible");
                        top5BadgeTv.setTextColor(Color.parseColor("#FECACA"));
                        t5Bg.setColor(Color.parseColor("#7F1D1D"));
                    }
                    top5BadgeTv.setBackground(t5Bg);
                } else {
                    top5BadgeTv.setVisibility(View.GONE);
                }

                String dexPrefix = res.species != null ? String.format(Locale.US, "#%03d ", res.species.dexId) : "";
                speciesInfoTv.setText(
                    dexPrefix + (res.species != null ? res.species.name : "Compañero")
                        + String.format(Locale.US, " · %.2fm / %.2fkg", currentHeightM, currentWeightKg)
                        + (currentIsXxl ? " · XXL" : "")
                );
                breakdownTv.setText(
                    (hasIvData ? ("IV " + currentAtk + "/" + currentDef + "/" + currentSta) : "IV 0–50")
                        + " · Alt " + res.heightPoints + " · Peso " + res.weightPoints + " · +" + res.xxlBonus
                );
                String tag = ShowcaseCalculator.formatAutoCopyLabel(res);
                copyBtn.setText("Copiar " + tag);
                if (ShowcaseCalculator.isWideUncertainRange(res)) {
                    approxWarnTv.setText("⚠ Rango aproximado (copiado completo) · comprueba en Poképarada");
                    approxWarnTv.setVisibility(View.VISIBLE);
                } else if (!lastAutoCopiedText.isEmpty()) {
                    approxWarnTv.setText("✓ Auto-copiado: " + tag);
                    approxWarnTv.setTextColor(Color.parseColor("#4ADE80"));
                    approxWarnTv.setVisibility(View.VISIBLE);
                } else {
                    approxWarnTv.setVisibility(View.GONE);
                }
            }
        };

        if (showAdvancedInputs) {
            EditText speciesEt = styledInput(currentSpecies, "Pokémon...", InputType.TYPE_CLASS_TEXT);
            root.addView(speciesEt);

            LinearLayout hwRow = new LinearLayout(this);
            hwRow.setOrientation(LinearLayout.HORIZONTAL);
            hwRow.setPadding(0, dp(4), 0, dp(4));

            LinearLayout hCol = new LinearLayout(this);
            hCol.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams colLp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            colLp.setMargins(0, 0, dp(4), 0);
            hCol.setLayoutParams(colLp);
            hCol.addView(fieldLabel("Altura (m)"));
            EditText heightEt = styledInput(
                currentHeightM > 0 ? String.format(Locale.US, "%.2f", currentHeightM) : "",
                "0.00",
                InputType.TYPE_CLASS_NUMBER | InputType.TYPE_NUMBER_FLAG_DECIMAL
            );
            hCol.addView(heightEt);

            LinearLayout wCol = new LinearLayout(this);
            wCol.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams colLp2 = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            colLp2.setMargins(dp(4), 0, 0, 0);
            wCol.setLayoutParams(colLp2);
            wCol.addView(fieldLabel("Peso (kg)"));
            EditText weightEt = styledInput(
                currentWeightKg > 0 ? String.format(Locale.US, "%.2f", currentWeightKg) : "",
                "0.00",
                InputType.TYPE_CLASS_NUMBER | InputType.TYPE_NUMBER_FLAG_DECIMAL
            );
            wCol.addView(weightEt);

            hwRow.addView(hCol);
            hwRow.addView(wCol);
            root.addView(hwRow);

            CheckBox xxlCheck = new CheckBox(this);
            xxlCheck.setText("Etiqueta XXL (+178 pts)");
            xxlCheck.setTextColor(Color.parseColor("#FDE68A"));
            xxlCheck.setTextSize(11.5f);
            xxlCheck.setChecked(currentIsXxl);
            root.addView(xxlCheck);

            speciesEt.addTextChangedListener(new SimpleWatcher(s -> { currentSpecies = s.trim(); updateXxlScore.run(); }));
            heightEt.addTextChangedListener(new SimpleWatcher(s -> { currentHeightM = parseDoubleSafe(s, 0.0); updateXxlScore.run(); }));
            weightEt.addTextChangedListener(new SimpleWatcher(s -> { currentWeightKg = parseDoubleSafe(s, 0.0); updateXxlScore.run(); }));
            xxlCheck.setOnCheckedChangeListener((buttonView, isChecked) -> { currentIsXxl = isChecked; updateXxlScore.run(); });
        }

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.setPadding(0, dp(6), 0, 0);
        copyBtn.setOnClickListener(v -> {
            ShowcaseCalculator.ScoreResult r = latestScore[0];
            if (r == null || r.exactPoints <= 0) {
                Toast.makeText(this, "Faltan datos para calcular la puntuación", Toast.LENGTH_SHORT).show();
                return;
            }
            String tag = ShowcaseCalculator.formatAutoCopyLabel(r);
            copyRawToClipboard("PoGO XXL Score", tag, true);
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildSmallSecondaryButton(showAdvancedInputs ? "Compactar" : "Ajustar", v -> {
            showAdvancedInputs = !showAdvancedInputs;
            openFloatingPanel(null, null, false);
        }));
        actions.addView(buildHideButton());
        root.addView(actions);

        updateXxlScore.run();
    }

    private void buildCatchTabContent(LinearLayout root) {
        // Result Card with prominent 100% / Master Ball Alert
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#13261D"));
        bg.setCornerRadius(dp(12));
        bg.setStroke(dp(1), Color.parseColor("#23A55A"));
        box.setBackground(bg);

        TextView badgeTv = new TextView(this);
        badgeTv.setText("CAPTURA β · INCURSIÓN / MISIÓN (10/10/10)");
        badgeTv.setTextColor(Color.parseColor("#4ADE80"));
        badgeTv.setTextSize(9.5f);
        badgeTv.setTypeface(Typeface.DEFAULT_BOLD);
        box.addView(badgeTv);

        TextView ivRangeTv = new TextView(this);
        ivRangeTv.setTextColor(Color.parseColor("#F2F3F5"));
        ivRangeTv.setTextSize(23);
        ivRangeTv.setTypeface(Typeface.DEFAULT_BOLD);
        box.addView(ivRangeTv);

        TextView hundoBadgeTv = new TextView(this);
        hundoBadgeTv.setTextSize(11.5f);
        hundoBadgeTv.setTypeface(Typeface.DEFAULT_BOLD);
        hundoBadgeTv.setPadding(dp(6), dp(3), dp(6), dp(3));
        box.addView(hundoBadgeTv);

        TextView detailTv = new TextView(this);
        detailTv.setTextColor(Color.parseColor("#B5BAC1"));
        detailTv.setTextSize(10);
        detailTv.setPadding(0, dp(2), 0, 0);
        box.addView(detailTv);

        root.addView(box);

        // Always-visible 15 | 20 | 25 | Salvaje instant-recalc selector (Section 10 safeguard)
        LinearLayout levelSelectorRow = new LinearLayout(this);
        levelSelectorRow.setOrientation(LinearLayout.HORIZONTAL);
        levelSelectorRow.setPadding(0, dp(6), 0, dp(4));

        Button lv15Btn = new Button(this);
        Button lv20Btn = new Button(this);
        Button lv25Btn = new Button(this);
        Button wildBtn = new Button(this);
        levelSelectorRow.addView(lv15Btn);
        levelSelectorRow.addView(lv20Btn);
        levelSelectorRow.addView(lv25Btn);
        levelSelectorRow.addView(wildBtn);
        root.addView(levelSelectorRow);

        // Manual Catch Ring color selector row (visible in Wild Catch mode so user can tap circle color directly)
        LinearLayout ringColorRow = new LinearLayout(this);
        ringColorRow.setOrientation(LinearLayout.HORIZONTAL);
        ringColorRow.setPadding(0, dp(2), 0, dp(4));
        Button ringGreenBtn = new Button(this);
        Button ringYellowBtn = new Button(this);
        Button ringOrangeBtn = new Button(this);
        Button ringRedBtn = new Button(this);
        ringColorRow.addView(ringGreenBtn);
        ringColorRow.addView(ringYellowBtn);
        ringColorRow.addView(ringOrangeBtn);
        ringColorRow.addView(ringRedBtn);
        root.addView(ringColorRow);

        Runnable refreshCatchEstimate = () -> {
            styleCatchChip(lv15Btn, "Nv. 15", catchRaidMode && catchFixedLevel == 15, Color.parseColor("#A855F7"));
            styleCatchChip(lv20Btn, "Nv. 20", catchRaidMode && catchFixedLevel == 20, Color.parseColor("#22C55E"));
            styleCatchChip(lv25Btn, "Nv. 25 ☀", catchRaidMode && catchFixedLevel == 25, Color.parseColor("#38BDF8"));
            styleCatchChip(wildBtn, "Salvaje", !catchRaidMode, Color.parseColor("#F0B232"));

            ringColorRow.setVisibility(catchRaidMode ? View.GONE : View.VISIBLE);
            String activeRingLabel = currentRing != null && currentRing.detected ? currentRing.colorLabel : "";
            styleCatchChip(ringGreenBtn, "🟢 Verde", "Verde".equalsIgnoreCase(activeRingLabel), Color.parseColor("#22C55E"));
            styleCatchChip(ringYellowBtn, "🟡 Amar.", "Amarillo".equalsIgnoreCase(activeRingLabel), Color.parseColor("#EAB308"));
            styleCatchChip(ringOrangeBtn, "🟠 Nar.", "Naranja".equalsIgnoreCase(activeRingLabel), Color.parseColor("#F97316"));
            styleCatchChip(ringRedBtn, "🔴 Rojo", "Rojo".equalsIgnoreCase(activeRingLabel), Color.parseColor("#EF4444"));

            badgeTv.setText(
                catchRaidMode
                    ? "CAPTURA β · INCURSIÓN / MISIÓN (SUELO 10/10/10)"
                    : "CAPTURA β · SALVAJE (PC + CÍRCULO)"
            );

            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            if (sp == null || currentCatchCp < 10) {
                ivRangeTv.setText("—");
                hundoBadgeTv.setVisibility(View.GONE);
                detailTv.setText("Escanea la pantalla de captura o pulsa Ajustar");
                bg.setStroke(dp(1), Color.parseColor("#23A55A"));
                bg.setColor(Color.parseColor("#13261D"));
                return;
            }

            CatchIvEstimator.EstimateResult est = catchRaidMode
                ? CatchIvEstimator.estimateFixedLevel(sp.dexId, sp.formId, currentCatchCp, catchFixedLevel, 10)
                : CatchIvEstimator.estimate(
                    sp.dexId,
                    currentCatchCp,
                    currentRing.detected ? currentRing.catchProb : null,
                    currentBallMult,
                    currentWeatherBoost
                );

            if (!est.valid) {
                ivRangeTv.setText("Fuera de rango");
                hundoBadgeTv.setVisibility(View.GONE);
                detailTv.setText(sp.name + " · " + est.note);
                bg.setStroke(dp(1), Color.parseColor("#F23F43"));
                return;
            }

            ivRangeTv.setText("IV " + est.rangeText());
            if (est.guaranteedHundo) {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("★ ¡100% IV! — CANDIDATO MASTER BALL ★");
                hundoBadgeTv.setTextColor(Color.parseColor("#0F1117"));
                GradientDrawable hb = new GradientDrawable();
                hb.setColor(Color.parseColor("#FDE047"));
                hb.setCornerRadius(dp(8));
                hundoBadgeTv.setBackground(hb);
                bg.setColor(Color.parseColor("#3B161B"));
                bg.setStroke(dp(2), Color.parseColor("#FDE047"));
            } else if (est.possibleHundo) {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("★ Posible 100% IV · Media ~" + est.avgIvPct + "%");
                hundoBadgeTv.setTextColor(Color.parseColor("#4ADE80"));
                hundoBadgeTv.setBackgroundColor(Color.TRANSPARENT);
                bg.setColor(Color.parseColor("#13261D"));
                bg.setStroke(dp(1), Color.parseColor("#4ADE80"));
            } else {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("Media ~" + est.avgIvPct + "% · " + est.combinations + " comb.");
                hundoBadgeTv.setTextColor(Color.parseColor("#949BA4"));
                hundoBadgeTv.setBackgroundColor(Color.TRANSPARENT);
                bg.setColor(Color.parseColor("#13261D"));
                bg.setStroke(dp(1), Color.parseColor("#23A55A"));
            }
            int hundoCp = catchRaidMode
                ? CatchIvEstimator.getHundoCpForLevel(sp.dexId, sp.formId, catchFixedLevel)
                : 0;
            detailTv.setText(
                String.format(Locale.US, "#%03d ", sp.dexId) + sp.name + " · PC " + currentCatchCp
                    + (hundoCp > 0 ? (" · 100%=" + hundoCp) : "")
            );
        };

        lv15Btn.setOnClickListener(v -> { catchRaidMode = true; catchFixedLevel = 15; refreshCatchEstimate.run(); });
        lv20Btn.setOnClickListener(v -> { catchRaidMode = true; catchFixedLevel = 20; refreshCatchEstimate.run(); });
        lv25Btn.setOnClickListener(v -> { catchRaidMode = true; catchFixedLevel = 25; refreshCatchEstimate.run(); });
        wildBtn.setOnClickListener(v -> { catchRaidMode = false; refreshCatchEstimate.run(); });
        ringGreenBtn.setOnClickListener(v -> { catchRaidMode = false; currentRing = CatchRingScanner.RingResult.fromManualColor("green"); refreshCatchEstimate.run(); });
        ringYellowBtn.setOnClickListener(v -> { catchRaidMode = false; currentRing = CatchRingScanner.RingResult.fromManualColor("yellow"); refreshCatchEstimate.run(); });
        ringOrangeBtn.setOnClickListener(v -> { catchRaidMode = false; currentRing = CatchRingScanner.RingResult.fromManualColor("orange"); refreshCatchEstimate.run(); });
        ringRedBtn.setOnClickListener(v -> { catchRaidMode = false; currentRing = CatchRingScanner.RingResult.fromManualColor("red"); refreshCatchEstimate.run(); });

        if (showAdvancedInputs) {
            LinearLayout spCpRow = new LinearLayout(this);
            spCpRow.setOrientation(LinearLayout.HORIZONTAL);
            spCpRow.setPadding(0, dp(4), 0, dp(4));

            LinearLayout spCol = new LinearLayout(this);
            spCol.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams spLp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.4f);
            spLp.setMargins(0, 0, dp(4), 0);
            spCol.setLayoutParams(spLp);
            spCol.addView(fieldLabel("Pokémon"));
            EditText spEt = styledInput(currentSpecies, "Especie...", InputType.TYPE_CLASS_TEXT);
            spCol.addView(spEt);

            LinearLayout cpCol = new LinearLayout(this);
            cpCol.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams cpLp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 0.9f);
            cpLp.setMargins(dp(4), 0, 0, 0);
            cpCol.setLayoutParams(cpLp);
            cpCol.addView(fieldLabel("PC"));
            EditText cpEt = styledInput(
                currentCatchCp > 0 ? String.valueOf(currentCatchCp) : "",
                "PC",
                InputType.TYPE_CLASS_NUMBER
            );
            cpCol.addView(cpEt);

            spCpRow.addView(spCol);
            spCpRow.addView(cpCol);
            root.addView(spCpRow);

            spEt.addTextChangedListener(new SimpleWatcher(s -> { currentSpecies = s.trim(); refreshCatchEstimate.run(); }));
            cpEt.addTextChangedListener(new SimpleWatcher(s -> {
                try { currentCatchCp = s.trim().isEmpty() ? 0 : Integer.parseInt(s.trim()); }
                catch (NumberFormatException e) { currentCatchCp = 0; }
                refreshCatchEstimate.run();
            }));
        }

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        actions.setPadding(0, dp(6), 0, 0);
        Button scanAgainBtn = buildPrimaryButton("Escanear captura", Color.parseColor("#23A55A"));
        scanAgainBtn.setOnClickListener(v -> captureAndScanThenOpenPanel());
        actions.addView(scanAgainBtn);
        actions.addView(buildSmallSecondaryButton(showAdvancedInputs ? "Compactar" : "Ajustar", v -> {
            showAdvancedInputs = !showAdvancedInputs;
            openFloatingPanel(null, null, false);
        }));
        actions.addView(buildHideButton());
        root.addView(actions);

        refreshCatchEstimate.run();
    }

    private void styleCatchChip(Button b, String text, boolean active, int activeColor) {
        b.setText(text);
        b.setAllCaps(false);
        b.setTextSize(9);
        b.setPadding(dp(2), 0, dp(2), 0);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(active ? Color.parseColor("#0F1117") : Color.parseColor("#B5BAC1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(active ? activeColor : Color.parseColor("#2B2D37"));
        bg.setCornerRadius(dp(7));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(28), 1f);
        lp.setMargins(dp(2), 0, dp(2), 0);
        b.setLayoutParams(lp);
    }

    private void styleMiniToggle(Button b, String text, boolean active) {
        b.setText(text);
        b.setAllCaps(false);
        b.setTextSize(10);
        b.setPadding(dp(4), 0, dp(4), 0);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(active ? Color.parseColor("#0F1117") : Color.parseColor("#B5BAC1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(active ? Color.parseColor("#F0B232") : Color.parseColor("#2B2D37"));
        bg.setCornerRadius(dp(8));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(32), 1f);
        lp.setMargins(dp(2), 0, dp(2), 0);
        b.setLayoutParams(lp);
    }

    private TextView fieldLabel(String text) {
        TextView tv = new TextView(this);
        tv.setText(text);
        tv.setTextColor(Color.parseColor("#949BA4"));
        tv.setTextSize(10);
        tv.setTypeface(Typeface.DEFAULT_BOLD);
        return tv;
    }

    private EditText styledInput(String initial, String hint, int inputType) {
        EditText et = new EditText(this);
        et.setText(initial);
        et.setHint(hint);
        et.setInputType(inputType);
        et.setTextColor(Color.parseColor("#F2F3F5"));
        et.setHintTextColor(Color.parseColor("#6D717C"));
        et.setTextSize(14);
        et.setSingleLine(true);
        et.setPadding(dp(8), dp(6), dp(8), dp(6));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#15171E"));
        bg.setCornerRadius(dp(8));
        bg.setStroke(dp(1), Color.parseColor("#353844"));
        et.setBackground(bg);
        // Toggle FLAG_NOT_FOCUSABLE only while typing so Pokémon GO is never blocked
        et.setOnFocusChangeListener((v, hasFocus) -> setPanelFocusable(hasFocus));
        et.setOnTouchListener((v, event) -> {
            if (event.getAction() == MotionEvent.ACTION_DOWN) {
                setPanelFocusable(true);
            }
            return false;
        });
        return et;
    }

    private Button buildPrimaryButton(String text, int bgColor) {
        Button b = new Button(this);
        b.setText(text);
        b.setAllCaps(false);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(Color.parseColor("#0F1117"));
        GradientDrawable copyBg = new GradientDrawable();
        copyBg.setColor(bgColor);
        copyBg.setCornerRadius(dp(10));
        b.setBackground(copyBg);
        b.setLayoutParams(new LinearLayout.LayoutParams(0, dp(40), 1f));
        return b;
    }

    private Button buildHideButton() {
        Button stopBtn = new Button(this);
        stopBtn.setText("Ocultar");
        stopBtn.setAllCaps(false);
        stopBtn.setTextColor(Color.parseColor("#FDA4AF"));
        stopBtn.setBackgroundColor(Color.TRANSPARENT);
        stopBtn.setOnClickListener(v -> stopSelf());
        return stopBtn;
    }

    private double parseDoubleSafe(String raw, double fallback) {
        if (raw == null || raw.trim().isEmpty()) return fallback;
        try {
            return Double.parseDouble(raw.trim().replace(',', '.'));
        } catch (NumberFormatException e) {
            return fallback;
        }
    }

    private interface StringConsumer {
        void accept(String val);
    }

    private static final class SimpleWatcher implements TextWatcher {
        private final StringConsumer consumer;
        SimpleWatcher(StringConsumer consumer) { this.consumer = consumer; }
        @Override public void beforeTextChanged(CharSequence s, int start, int count, int after) {}
        @Override public void onTextChanged(CharSequence s, int start, int before, int count) {
            consumer.accept(s != null ? s.toString() : "");
        }
        @Override public void afterTextChanged(Editable s) {}
    }

    private interface IntConsumer {
        void accept(int val);
    }

    private void addIvSlider(LinearLayout parent, String label, int initial, IntConsumer onChange) {
        LinearLayout row = new LinearLayout(this);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);

        TextView tv = new TextView(this);
        tv.setText(label + " " + initial);
        tv.setTextColor(Color.parseColor("#B5BAC1"));
        tv.setTextSize(12);
        tv.setWidth(dp(54));
        row.addView(tv);

        SeekBar sb = new SeekBar(this);
        sb.setMax(15);
        sb.setProgress(initial);
        sb.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        sb.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            @Override
            public void onProgressChanged(SeekBar seekBar, int progress, boolean fromUser) {
                tv.setText(label + " " + progress);
                onChange.accept(progress);
            }
            @Override public void onStartTrackingTouch(SeekBar seekBar) {}
            @Override public void onStopTrackingTouch(SeekBar seekBar) {}
        });
        row.addView(sb);
        parent.addView(row);
    }

    private void addSmallBtn(LinearLayout parent, String text, View.OnClickListener listener) {
        Button b = new Button(this);
        b.setText(text);
        b.setAllCaps(false);
        b.setTextSize(10);
        b.setTextColor(Color.WHITE);
        b.setPadding(dp(2), 0, dp(2), 0);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#2B2D37"));
        bg.setCornerRadius(dp(8));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(32), 1f);
        lp.setMargins(dp(2), 0, dp(2), 0);
        b.setLayoutParams(lp);
        b.setOnClickListener(listener);
        parent.addView(b);
    }

    private String formatNickname() {
        int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
        String ivSuffix;
        if ("plain".equals(ivStyle)) {
            ivSuffix = String.valueOf(pct);
        } else if ("circled".equals(ivStyle)) {
            ivSuffix = CIRCLED[currentAtk] + CIRCLED[currentDef] + CIRCLED[currentSta];
        } else {
            StringBuilder sb = new StringBuilder();
            for (char ch : String.valueOf(pct).toCharArray()) {
                int idx = ch - '0';
                sb.append(idx >= 0 && idx <= 9 ? SUPERSCRIPTS[idx] : ch);
            }
            ivSuffix = sb.toString();
        }

        String ticks = "";
        if (currentLevel >= level50Threshold) {
            ticks = tickSymbol + tickSymbol;
        } else if (currentLevel >= level40Threshold) {
            ticks = tickSymbol;
        }

        String tail = ivSuffix + ticks;
        String baseName = (currentSpecies == null || currentSpecies.isEmpty()) ? "Pokémon" : currentSpecies;
        int avail = Math.max(1, maxLength - tail.codePointCount(0, tail.length()));
        if (baseName.codePointCount(0, baseName.length()) > avail) {
            int endIdx = baseName.offsetByCodePoints(0, avail);
            baseName = baseName.substring(0, endIdx);
        }
        return baseName + tail;
    }

    private void copyNicknameToClipboard() {
        String nick = formatNickname();
        ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
        cm.setPrimaryClip(ClipData.newPlainText("PoGO Nickname", nick));
        Toast.makeText(this, "Copiado: " + nick, Toast.LENGTH_SHORT).show();
    }

    private void copyPvpNicknameToClipboard() {
        PvpQuickRank.SmartOverlayResult eval = evaluateCurrentPvpOverlay();
        if (eval == null || eval.bestNickname == null || eval.bestNickname.isEmpty()) return;
        ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
        if (cm != null) {
            cm.setPrimaryClip(ClipData.newPlainText("PoGO PvP Nickname", eval.bestNickname));
            Toast.makeText(this, "Copiado: " + eval.bestNickname, Toast.LENGTH_SHORT).show();
        }
    }

    private void closePanel() {
        setPanelFocusable(false);
        if (windowManager != null && panelView != null) {
            try {
                windowManager.removeView(panelView);
            } catch (Exception ignored) {}
            panelView = null;
        }
    }

    @Override
    public void onTaskRemoved(Intent rootIntent) {
        // When the user swipes/closes TradeSync PG from Android Recents, tear down the floating bubble cleanly
        stopXxlAutoChain(false);
        closePanel();
        if (windowManager != null && bubbleView != null) {
            try {
                windowManager.removeView(bubbleView);
            } catch (Exception ignored) {}
            bubbleView = null;
        }
        releaseProjectionResources();
        PokemonScreenOcr.closeRecognizer();
        isRunning = false;
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                stopForeground(STOP_FOREGROUND_REMOVE);
            } else {
                stopForeground(true);
            }
        } catch (Exception ignored) {}
        stopSelf();
        super.onTaskRemoved(rootIntent);
    }

    @Override
    public void onDestroy() {
        super.onDestroy();
        saveBubblePosition();
        mainHandler.removeCallbacksAndMessages(null);
        stopXxlAutoChain(false);
        closePanel();
        if (windowManager != null && bubbleView != null) {
            try {
                windowManager.removeView(bubbleView);
            } catch (Exception ignored) {}
            bubbleView = null;
        }
        releaseProjectionResources();
        PokemonScreenOcr.closeRecognizer();
        isRunning = false;
    }

    private int getSafeBottomInsetPx() {
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && windowManager != null) {
                android.graphics.Insets insets = windowManager
                    .getCurrentWindowMetrics()
                    .getWindowInsets()
                    .getInsetsIgnoringVisibility(
                        WindowInsets.Type.navigationBars() | WindowInsets.Type.displayCutout()
                    );
                if (insets.bottom > 0) return insets.bottom;
            }
            int resId = getResources().getIdentifier("navigation_bar_height", "dimen", "android");
            if (resId > 0) {
                int h = getResources().getDimensionPixelSize(resId);
                if (h > 0 && h < dp(96)) return h;
            }
        } catch (Exception ignored) {}
        return dp(12);
    }

    private int getSafeTopInsetPx() {
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && windowManager != null) {
                android.graphics.Insets insets = windowManager
                    .getCurrentWindowMetrics()
                    .getWindowInsets()
                    .getInsetsIgnoringVisibility(
                        WindowInsets.Type.statusBars() | WindowInsets.Type.displayCutout()
                    );
                if (insets.top > 0) return insets.top;
            }
            int resId = getResources().getIdentifier("status_bar_height", "dimen", "android");
            if (resId > 0) {
                int h = getResources().getDimensionPixelSize(resId);
                if (h > 0 && h < dp(96)) return h;
            }
        } catch (Exception ignored) {}
        return dp(28);
    }
}
