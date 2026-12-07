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

    private static final String[] SUPERSCRIPTS = {"⁰", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸", "⁹"};
    private static final String[] CIRCLED = {
        "⓪", "①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨", "⑩", "⑪", "⑫", "⑬", "⑭", "⑮"
    };

    public static volatile boolean isRunning = false;
    public static volatile boolean hasProjection = false;

    private WindowManager windowManager;
    private FrameLayout bubbleView;
    private TextView bubbleModeBadge;
    private WindowManager.LayoutParams bubbleParams;
    private View panelView;
    private WindowManager.LayoutParams panelParams;
    private int savedPanelX = Integer.MIN_VALUE;
    private int savedPanelY = -1;
    private boolean compactMode = false;
    private boolean showHistoryDrawer = false;
    private final OverlayScanHistory scanHistory = new OverlayScanHistory();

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
                Toast.makeText(
                    this,
                    hasProjection
                        ? "Escaneo automático (IV + XXL) activado"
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
            if ("xxl".equals(tab) || "iv".equals(tab) || "catch".equals(tab)) {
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

        int size = dp(56);
        FrameLayout container = new FrameLayout(this);
        container.setElevation(dp(6));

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
        bubbleParams.x = dp(12);
        bubbleParams.y = dp(220);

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
                        return true;
                    case MotionEvent.ACTION_MOVE:
                        bubbleParams.x = initialX + (int) (event.getRawX() - initialTouchX);
                        bubbleParams.y = initialY + (int) (event.getRawY() - initialTouchY);
                        if (windowManager != null && bubbleView != null) {
                            windowManager.updateViewLayout(bubbleView, bubbleParams);
                        }
                        return true;
                    case MotionEvent.ACTION_UP:
                        float dx = Math.abs(event.getRawX() - initialTouchX);
                        float dy = Math.abs(event.getRawY() - initialTouchY);
                        long elapsed = System.currentTimeMillis() - downTime;
                        if (dx < dp(8) && dy < dp(8) && elapsed < 450) {
                            onBubbleTapped();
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

    private void refreshBubbleAppearance() {
        if (bubbleView == null) return;
        boolean isXxlMode = "xxl".equals(activeTab);
        boolean isCatchMode = "catch".equals(activeTab);
        int ringColor = isXxlMode
            ? Color.parseColor("#F0B232")
            : (isCatchMode ? Color.parseColor("#23A55A") : getTeamPrimaryColor());

        GradientDrawable ringBg = new GradientDrawable();
        ringBg.setShape(GradientDrawable.OVAL);
        ringBg.setColor(Color.parseColor("#181A22"));
        ringBg.setStroke(dp(2), ringColor);
        bubbleView.setBackground(ringBg);

        if (bubbleModeBadge != null) {
            bubbleModeBadge.setText(isXxlMode ? "XXL" : (isCatchMode ? "PC" : "IV"));
            GradientDrawable badgeBg = new GradientDrawable();
            badgeBg.setColor(ringColor);
            badgeBg.setCornerRadius(dp(6));
            badgeBg.setStroke(dp(1), Color.parseColor("#181A22"));
            bubbleModeBadge.setBackground(badgeBg);
        }
    }

    private void restoreBubbleVisible() {
        if (bubbleView != null) {
            bubbleView.setAlpha(1f);
            bubbleView.setVisibility(View.VISIBLE);
        }
    }

    private void onBubbleTapped() {
        if (captureInProgress) return;
        if (panelView != null) {
            closePanel();
            return;
        }
        if (mediaProjection != null && persistentVirtualDisplay != null && persistentReader != null) {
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

            // Run pixel IV bar scan only on IV/XXL tabs, and catch-ring HSV scan only on Catch tab (saves CPU & battery)
            final AppraisalScanner.ScanResult ivRes =
                "catch".equals(activeTab)
                    ? new AppraisalScanner.ScanResult(false, 0, 0, 0)
                    : AppraisalScanner.scanAppraisalBitmap(bmp);
            final CatchRingScanner.RingResult ringRes =
                "catch".equals(activeTab)
                    ? CatchRingScanner.scanEncounterBitmap(bmp)
                    : CatchRingScanner.RingResult.none();

            mainHandler.post(() -> {
                restoreBubbleVisible();
                runOcrAndShowResult(bmp, ivRes, ringRes);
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
        captureRequested = false;
        captureInProgress = false;
        mainHandler.removeCallbacks(captureTimeoutRunnable);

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

    private void captureAndScanThenOpenPanel() {
        if (mediaProjection == null || persistentReader == null || persistentVirtualDisplay == null || captureHandler == null) {
            openFloatingPanel(null, "Activa 'Escaneo en pantalla (OCR)' dentro de la app.", true);
            return;
        }

        captureInProgress = true;
        captureRequested = false;
        mainHandler.removeCallbacks(captureTimeoutRunnable);
        closePanel();

        // Hide bubble visually immediately (alpha 0) while keeping layout so visibility toggle at +130ms guarantees a fresh frame
        if (bubbleView != null) {
            bubbleView.setAlpha(0f);
        }

        // Attach ImageReader surface on background thread and drain any stale buffer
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
                    restoreBubbleVisible();
                    openFloatingPanel(null, "La captura se pausó en Android. Reactiva el permiso OCR en la app.", true);
                });
            }
        });

        // After 95ms (panel & bubble gone — ~6 frames at 60Hz), arm capture and toggle INVISIBLE to force a fresh frame
        mainHandler.postDelayed(() -> {
            if (!captureInProgress) return;
            captureNotBeforeMs = SystemClock.uptimeMillis();
            captureRequested = true;
            if (bubbleView != null) {
                bubbleView.setVisibility(View.INVISIBLE);
            }
            mainHandler.postDelayed(captureTimeoutRunnable, 900);
        }, 95);
    }

    private void runOcrAndShowResult(
        Bitmap capturedBmp,
        AppraisalScanner.ScanResult ivRes,
        CatchRingScanner.RingResult ringRes
    ) {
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
                mainHandler.post(() ->
                    openFloatingPanel(
                        null,
                        "No se leyó ningún Pokémon en pantalla. Abre la ficha, la Valoración o la captura y pulsa Escanear.",
                        true
                    )
                );
                return;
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
            boolean sameAsLastClean = sameByCp || sameBySpecies;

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
            boolean reusedCleanHeight = false;
            boolean reusedCleanWeight = false;

            if (ocrRes.heightM != null) {
                currentHeightM = ocrRes.heightM;
            } else if (sameAsLastClean && lastCleanHeightM > 0) {
                currentHeightM = lastCleanHeightM;
                reusedCleanHeight = true;
            } else if (ocrRes.heightOccluded || ivFound || differentPokemon) {
                currentHeightM = 0.0;
            }

            if (ocrRes.weightKg != null) {
                currentWeightKg = ocrRes.weightKg;
            } else if (sameAsLastClean && lastCleanWeightKg > 0) {
                currentWeightKg = lastCleanWeightKg;
                reusedCleanWeight = true;
            } else if (ocrRes.weightOccluded || ivFound || differentPokemon) {
                currentWeightKg = 0.0;
            }

            // Explicit XXL badge rule: ONLY mark XXL if Pokémon GO's XXL badge was actually read,
            // or inherited from a clean normal-screen scan of the EXACT same Pokémon (CP/species).
            if (ocrRes.xxlBadgeDetected) {
                currentIsXxl = true;
            } else if (sameAsLastClean && lastCleanHeightM > 0 && !ocrRes.otherSizeBadgeDetected && (ocrRes.heightOccluded || ivFound)) {
                currentIsXxl = lastCleanIsXxl;
            } else {
                currentIsXxl = false;
            }

            // Update clean cache so Normal Screen <-> Appraisal Screen link seamlessly even on renamed Pokémon!
            if (scannedCp >= 10 || ocrRes.species != null) {
                if (scannedCp >= 10) lastCleanCp = scannedCp;
                if (ocrRes.species != null) lastCleanSpecies = ocrRes.species.name;
                if (ocrRes.heightM != null && !ocrRes.heightOccluded) lastCleanHeightM = ocrRes.heightM;
                if (ocrRes.weightKg != null && !ocrRes.weightOccluded) lastCleanWeightKg = ocrRes.weightKg;
                if (ocrRes.heightM != null && !ocrRes.heightOccluded && ocrRes.weightKg != null && !ocrRes.weightOccluded) {
                    lastCleanIsXxl = ocrRes.xxlBadgeDetected;
                } else if (ocrRes.xxlBadgeDetected) {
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
                }
            } else if ("iv".equals(activeTab)) {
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

            mainHandler.post(() -> openFloatingPanel(statusText, warningText, isError));
        });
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
                : ("xxl".equals(activeTab) ? Color.parseColor("#F0B232") : getTeamPrimaryColor())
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

        // Header Row (also draggable)
        LinearLayout header = new LinearLayout(this);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);

        TextView title = new TextView(this);
        if (scanStatusNote != null) {
            title.setText((isHardError ? "⚠ " : "✓ ") + scanStatusNote);
            title.setTextColor(isHardError ? Color.parseColor("#FBBF24") : Color.parseColor("#4ADE80"));
        } else if (isHardError) {
            title.setText("⚠ Error de lectura");
            title.setTextColor(Color.parseColor("#FCA5A5"));
        } else {
            title.setText("Arrastra para mover");
            title.setTextColor(Color.parseColor("#B5BAC1"));
        }
        title.setTextSize(12);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        title.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        header.addView(title);

        if (mediaProjection != null && persistentVirtualDisplay != null) {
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
                dp(30)
            );
            rsLp.setMargins(dp(4), 0, dp(4), 0);
            rescanBtn.setLayoutParams(rsLp);
            rescanBtn.setPadding(dp(8), 0, dp(8), 0);
            rescanBtn.setOnClickListener(v -> captureAndScanThenOpenPanel());
            header.addView(rescanBtn);
        }

        // Compact Mode toggle button (Expandido <-> Compacto) so the overlay never feels oversized
        Button compactBtn = new Button(this);
        compactBtn.setText(compactMode ? "⤢" : "—");
        compactBtn.setTextSize(12);
        compactBtn.setTextColor(Color.parseColor("#CBD5E1"));
        compactBtn.setBackgroundColor(Color.TRANSPARENT);
        compactBtn.setMinWidth(dp(28));
        compactBtn.setMinimumWidth(dp(28));
        compactBtn.setPadding(dp(4), 0, dp(4), 0);
        compactBtn.setOnClickListener(v -> {
            compactMode = !compactMode;
            openFloatingPanel(scanStatusNote, scanWarningNote, isHardError);
        });
        header.addView(compactBtn);

        Button closeBtn = new Button(this);
        closeBtn.setText("✕");
        closeBtn.setTextColor(Color.WHITE);
        closeBtn.setBackgroundColor(Color.TRANSPARENT);
        closeBtn.setMinWidth(dp(30));
        closeBtn.setMinimumWidth(dp(30));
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

        if (compactMode) {
            buildCompactBody(root);
        } else {
            // Mode Switch Tabs: [ IV ]  [ XXL ]  [ Captura β ]
            LinearLayout tabRow = new LinearLayout(this);
            tabRow.setOrientation(LinearLayout.HORIZONTAL);
            tabRow.setPadding(0, dp(6), 0, dp(8));

            Button ivTabBtn = buildTabButton("IV", "iv".equals(activeTab), getTeamPrimaryColor());
            ivTabBtn.setOnClickListener(v -> {
                if (!"iv".equals(activeTab)) {
                    activeTab = "iv";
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

            Button catchTabBtn = buildTabButton("Captura β", "catch".equals(activeTab), Color.parseColor("#23A55A"));
            catchTabBtn.setOnClickListener(v -> {
                if (!"catch".equals(activeTab)) {
                    activeTab = "catch";
                    openFloatingPanel(null, null, false);
                }
            });

            tabRow.addView(ivTabBtn);
            tabRow.addView(xxlTabBtn);
            tabRow.addView(catchTabBtn);
            root.addView(tabRow);

            if ("xxl".equals(activeTab)) {
                buildXxlTabContent(root);
            } else if ("catch".equals(activeTab)) {
                buildCatchTabContent(root);
            } else {
                buildIvTabContent(root);
            }

            // Optional collapsible Recent Scan History drawer (last 10 scans)
            if (scanHistory.size() > 0) {
                buildHistorySection(root, scanStatusNote, scanWarningNote, isHardError);
            }
        }

        scrollView.addView(root);

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;

        int panelW = compactMode ? dp(238) : dp(296);
        DisplayMetrics dm = getResources().getDisplayMetrics();
        int maxPanelHeight = (int) (dm.heightPixels * 0.78f);
        if (savedPanelX == Integer.MIN_VALUE) {
            savedPanelX = Math.max(dp(8), (dm.widthPixels - panelW) / 2);
        }
        if (savedPanelY < 0) {
            savedPanelY = dp(48);
        }

        panelParams = new WindowManager.LayoutParams(
            panelW,
            WindowManager.LayoutParams.WRAP_CONTENT,
            type,
            WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
            PixelFormat.TRANSLUCENT
        );
        panelParams.gravity = Gravity.TOP | Gravity.START;
        panelParams.x = savedPanelX;
        panelParams.y = savedPanelY;

        View.OnTouchListener panelDragListener = new View.OnTouchListener() {
            private int startX, startY;
            private float touchX, touchY;

            @Override
            public boolean onTouch(View v, MotionEvent event) {
                switch (event.getAction()) {
                    case MotionEvent.ACTION_DOWN:
                        startX = panelParams.x;
                        startY = panelParams.y;
                        touchX = event.getRawX();
                        touchY = event.getRawY();
                        return true;
                    case MotionEvent.ACTION_MOVE:
                        int nextX = startX + (int) (event.getRawX() - touchX);
                        int nextY = startY + (int) (event.getRawY() - touchY);
                        int maxX = Math.max(0, dm.widthPixels - dp(80));
                        int maxY = Math.max(0, dm.heightPixels - dp(100));
                        panelParams.x = Math.max(-panelW + dp(80), Math.min(maxX, nextX));
                        panelParams.y = Math.max(0, Math.min(maxY, nextY));
                        savedPanelX = panelParams.x;
                        savedPanelY = panelParams.y;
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
        windowManager.addView(panelView, panelParams);
    }

    private Button buildTabButton(String label, boolean active, int activeColor) {
        Button b = new Button(this);
        b.setText(label);
        b.setAllCaps(false);
        b.setTextSize(11);
        b.setPadding(dp(4), 0, dp(4), 0);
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

    private String formatPvpQuickBadge() {
        if (currentSpecies.isEmpty() || !hasIvData) return "";
        ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
        if (sp == null) return "";
        CatchIvEstimator.CombatStats stats = CatchIvEstimator.getByDex(sp.dexId);
        if (stats == null) return "";
        PvpQuickRank.QuickRankResult gl = PvpQuickRank.evaluate(stats, currentAtk, currentDef, currentSta, 1500);
        PvpQuickRank.QuickRankResult ul = PvpQuickRank.evaluate(stats, currentAtk, currentDef, currentSta, 2500);
        StringBuilder sb = new StringBuilder();
        if (gl != null) {
            sb.append("Super #").append(gl.rank).append(" (").append(gl.statProductPct).append("%)");
        }
        if (ul != null) {
            if (sb.length() > 0) sb.append(" · ");
            sb.append("Ultra #").append(ul.rank);
        }
        return sb.toString();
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
        if ("iv".equals(activeTab) && !currentSpecies.isEmpty()) {
            Button copyBtn = buildPrimaryButton("Copiar", getTeamPrimaryColor());
            copyBtn.setOnClickListener(v -> {
                copyNicknameToClipboard();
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
        TextView previewTv = new TextView(this);
        previewTv.setTextColor(Color.parseColor("#F2F3F5"));
        previewTv.setTextSize(17);
        previewTv.setTypeface(Typeface.DEFAULT_BOLD);
        previewTv.setPadding(0, dp(2), 0, dp(2));
        root.addView(previewTv);

        TextView pvpRankTv = new TextView(this);
        pvpRankTv.setTextColor(Color.parseColor("#93C5FD"));
        pvpRankTv.setTextSize(11);
        pvpRankTv.setTypeface(Typeface.DEFAULT_BOLD);
        pvpRankTv.setPadding(0, 0, 0, dp(6));
        root.addView(pvpRankTv);

        EditText speciesEt = styledInput(currentSpecies, "Escanea o escribe Pokémon...", InputType.TYPE_CLASS_TEXT);
        root.addView(speciesEt);

        Runnable updatePreview = () -> {
            if (currentSpecies.isEmpty() && !hasIvData) {
                previewTv.setText("Sin datos · escanea valoración");
                previewTv.setTextColor(Color.parseColor("#949BA4"));
                pvpRankTv.setVisibility(View.GONE);
                return;
            }
            int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
            String nick = formatNickname();
            previewTv.setTextColor(Color.parseColor("#F2F3F5"));
            previewTv.setText(nick + "   (" + currentAtk + "/" + currentDef + "/" + currentSta + " · " + pct + "%)");

            String pvpLine = formatPvpQuickBadge();
            if (!pvpLine.isEmpty()) {
                pvpRankTv.setText("PvP · " + pvpLine);
                pvpRankTv.setVisibility(View.VISIBLE);
            } else {
                pvpRankTv.setVisibility(View.GONE);
            }
        };

        speciesEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentSpecies = s.trim();
            updatePreview.run();
        }));

        addIvSlider(root, "ATQ", currentAtk, val -> { currentAtk = val; hasIvData = true; updatePreview.run(); });
        addIvSlider(root, "DEF", currentDef, val -> { currentDef = val; hasIvData = true; updatePreview.run(); });
        addIvSlider(root, "EST", currentSta, val -> { currentSta = val; hasIvData = true; updatePreview.run(); });

        LinearLayout levelRow = new LinearLayout(this);
        levelRow.setOrientation(LinearLayout.HORIZONTAL);
        levelRow.setPadding(0, dp(6), 0, dp(8));
        addSmallBtn(levelRow, "<40", v -> { currentLevel = 25; updatePreview.run(); });
        addSmallBtn(levelRow, "40+ " + tickSymbol, v -> { currentLevel = 40; updatePreview.run(); });
        addSmallBtn(levelRow, "50 " + tickSymbol + tickSymbol, v -> { currentLevel = 50; updatePreview.run(); });
        root.addView(levelRow);

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);

        Button copyBtn = buildPrimaryButton("Copiar nombre", getTeamPrimaryColor());
        copyBtn.setOnClickListener(v -> {
            if (currentSpecies.isEmpty()) {
                Toast.makeText(this, "Escanea o escribe un Pokémon primero", Toast.LENGTH_SHORT).show();
                return;
            }
            copyNicknameToClipboard();
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildHideButton());

        root.addView(actions);
        updatePreview.run();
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

        TextView scoreLabel = new TextView(this);
        scoreLabel.setText("PUNTUACIÓN EN EXHIBICIÓN XXL");
        scoreLabel.setTextColor(Color.parseColor("#FCD34D"));
        scoreLabel.setTextSize(10);
        scoreLabel.setTypeface(Typeface.DEFAULT_BOLD);
        scoreBox.addView(scoreLabel);

        TextView scoreMainTv = new TextView(this);
        scoreMainTv.setTextColor(Color.parseColor("#FDE68A"));
        scoreMainTv.setTextSize(24);
        scoreMainTv.setTypeface(Typeface.DEFAULT_BOLD);
        scoreBox.addView(scoreMainTv);

        TextView breakdownTv = new TextView(this);
        breakdownTv.setTextColor(Color.parseColor("#CBD5E1"));
        breakdownTv.setTextSize(11);
        scoreBox.addView(breakdownTv);

        TextView speciesInfoTv = new TextView(this);
        speciesInfoTv.setTextColor(Color.parseColor("#949BA4"));
        speciesInfoTv.setTextSize(10);
        speciesInfoTv.setPadding(0, dp(2), 0, 0);
        scoreBox.addView(speciesInfoTv);

        root.addView(scoreBox);

        LinearLayout modeRow = new LinearLayout(this);
        modeRow.setOrientation(LinearLayout.HORIZONTAL);
        modeRow.setPadding(0, dp(8), 0, dp(6));

        Button speciesModeBtn = new Button(this);
        Button buddyModeBtn = new Button(this);
        modeRow.addView(speciesModeBtn);
        modeRow.addView(buddyModeBtn);
        root.addView(modeRow);

        TextView spLbl = fieldLabel("Pokémon (1.025 especies)");
        root.addView(spLbl);
        EditText speciesEt = styledInput(currentSpecies, "Escanea o escribe el Pokémon...", InputType.TYPE_CLASS_TEXT);
        root.addView(speciesEt);

        LinearLayout hwRow = new LinearLayout(this);
        hwRow.setOrientation(LinearLayout.HORIZONTAL);
        hwRow.setPadding(0, dp(6), 0, dp(4));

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
        xxlCheck.setText("Etiqueta XXL detectada (+178 pts)");
        xxlCheck.setTextColor(Color.parseColor("#FDE68A"));
        xxlCheck.setTextSize(12);
        xxlCheck.setChecked(currentIsXxl);
        root.addView(xxlCheck);

        LinearLayout ivQuickRow = new LinearLayout(this);
        ivQuickRow.setOrientation(LinearLayout.HORIZONTAL);
        ivQuickRow.setGravity(Gravity.CENTER_VERTICAL);
        ivQuickRow.setPadding(0, dp(2), 0, dp(8));

        TextView ivSummaryTv = new TextView(this);
        ivSummaryTv.setTextColor(Color.parseColor("#949BA4"));
        ivSummaryTv.setTextSize(11);
        ivSummaryTv.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.3f));
        ivQuickRow.addView(ivSummaryTv);

        Button copyBtn = buildPrimaryButton("Copiar pts", Color.parseColor("#F0B232"));

        final ShowcaseCalculator.ScoreResult[] latestScore = new ShowcaseCalculator.ScoreResult[1];

        Runnable styleModeBtns = () -> {
            styleMiniToggle(speciesModeBtn, "Especie / Tipo", !currentBuddyMode);
            styleMiniToggle(buddyModeBtn, "Gran Comp. (Wailord)", currentBuddyMode);
        };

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
                breakdownTv.setText("Faltan datos: especie, altura y peso");
                if (sp != null) {
                    speciesInfoTv.setText(
                        sp.name + " · Media " + sp.heightM + "m / " + sp.weightKg + "kg · ×" + sp.xxlMultiplier
                    );
                } else if (!currentSpecies.isEmpty()) {
                    speciesInfoTv.setText("Especie no reconocida: " + currentSpecies);
                } else {
                    speciesInfoTv.setText("Escanea una ficha Pokémon o rellena los campos");
                }
                copyBtn.setText("Sin datos");
            } else {
                scoreMainTv.setText(res.rangeText() + " pts");
                breakdownTv.setText(
                    "Alt " + res.heightPoints + " · Peso " + res.weightPoints +
                    (hasIvData ? (" · IV " + res.ivPoints) : " · IV 0–50") +
                    " · +" + res.xxlBonus + " XXL"
                );
                speciesInfoTv.setText(
                    (res.species != null ? res.species.name : "Compañero") +
                    (res.species != null
                        ? (" · Media " + res.species.heightM + "m / " + res.species.weightKg + "kg · ×" + res.species.xxlMultiplier + " · Est: " + res.sizeCategory)
                        : "")
                );
                copyBtn.setText(
                    hasIvData
                        ? ("Copiar XXL" + res.exactPoints)
                        : ("Copiar XXL" + res.minPoints + "-" + res.maxPoints)
                );
            }
            ivSummaryTv.setText(
                hasIvData
                    ? ("IV " + currentAtk + "/" + currentDef + "/" + currentSta + " (" + res.ivPoints + "p)")
                    : "IV sin valorar (0–50p)"
            );
        };

        addSmallBtn(ivQuickRow, "100%", v -> {
            currentAtk = 15; currentDef = 15; currentSta = 15; hasIvData = true;
            updateXxlScore.run();
        });
        addSmallBtn(ivQuickRow, "~50%", v -> {
            currentAtk = 8; currentDef = 8; currentSta = 8; hasIvData = true;
            updateXxlScore.run();
        });
        addSmallBtn(ivQuickRow, "0%", v -> {
            currentAtk = 0; currentDef = 0; currentSta = 0; hasIvData = true;
            updateXxlScore.run();
        });
        root.addView(ivQuickRow);

        speciesModeBtn.setOnClickListener(v -> {
            currentBuddyMode = false;
            styleModeBtns.run();
            updateXxlScore.run();
        });
        buddyModeBtn.setOnClickListener(v -> {
            currentBuddyMode = true;
            styleModeBtns.run();
            updateXxlScore.run();
        });

        speciesEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentSpecies = s.trim();
            updateXxlScore.run();
        }));
        heightEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentHeightM = parseDoubleSafe(s, 0.0);
            updateXxlScore.run();
        }));
        weightEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentWeightKg = parseDoubleSafe(s, 0.0);
            updateXxlScore.run();
        }));
        xxlCheck.setOnCheckedChangeListener((buttonView, isChecked) -> {
            currentIsXxl = isChecked;
            updateXxlScore.run();
        });

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        copyBtn.setOnClickListener(v -> {
            ShowcaseCalculator.ScoreResult r = latestScore[0];
            if (r == null || r.exactPoints <= 0) {
                Toast.makeText(this, "Faltan datos para calcular la puntuación", Toast.LENGTH_SHORT).show();
                return;
            }
            String tag = "XXL" + r.exactPoints;
            ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            cm.setPrimaryClip(ClipData.newPlainText("PoGO XXL Score", tag));
            Toast.makeText(this, "Copiado: " + tag, Toast.LENGTH_SHORT).show();
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildHideButton());
        root.addView(actions);

        styleModeBtns.run();
        updateXxlScore.run();
    }

    private void buildCatchTabContent(LinearLayout root) {
        // Experimental Result Card
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#13261D"));
        bg.setCornerRadius(dp(12));
        bg.setStroke(dp(1), Color.parseColor("#23A55A"));
        box.setBackground(bg);

        TextView badgeTv = new TextView(this);
        badgeTv.setText("EXPERIMENTAL · IV EN CAPTURA (PC + CÍRCULO)");
        badgeTv.setTextColor(Color.parseColor("#4ADE80"));
        badgeTv.setTextSize(10);
        badgeTv.setTypeface(Typeface.DEFAULT_BOLD);
        box.addView(badgeTv);

        TextView ivRangeTv = new TextView(this);
        ivRangeTv.setTextColor(Color.parseColor("#F2F3F5"));
        ivRangeTv.setTextSize(24);
        ivRangeTv.setTypeface(Typeface.DEFAULT_BOLD);
        box.addView(ivRangeTv);

        TextView hundoBadgeTv = new TextView(this);
        hundoBadgeTv.setTextSize(11);
        hundoBadgeTv.setTypeface(Typeface.DEFAULT_BOLD);
        box.addView(hundoBadgeTv);

        TextView detailTv = new TextView(this);
        detailTv.setTextColor(Color.parseColor("#B5BAC1"));
        detailTv.setTextSize(10);
        detailTv.setPadding(0, dp(2), 0, 0);
        box.addView(detailTv);

        root.addView(box);

        // Species + CP Inputs
        LinearLayout spCpRow = new LinearLayout(this);
        spCpRow.setOrientation(LinearLayout.HORIZONTAL);
        spCpRow.setPadding(0, dp(8), 0, dp(4));

        LinearLayout spCol = new LinearLayout(this);
        spCol.setOrientation(LinearLayout.VERTICAL);
        LinearLayout.LayoutParams spLp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.4f);
        spLp.setMargins(0, 0, dp(4), 0);
        spCol.setLayoutParams(spLp);
        spCol.addView(fieldLabel("Pokémon"));
        EditText spEt = styledInput(currentSpecies, "Ej: Litwick", InputType.TYPE_CLASS_TEXT);
        spCol.addView(spEt);

        LinearLayout cpCol = new LinearLayout(this);
        cpCol.setOrientation(LinearLayout.VERTICAL);
        LinearLayout.LayoutParams cpLp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 0.9f);
        cpLp.setMargins(dp(4), 0, 0, 0);
        cpCol.setLayoutParams(cpLp);
        cpCol.addView(fieldLabel("PC"));
        EditText cpEt = styledInput(
            currentCatchCp > 0 ? String.valueOf(currentCatchCp) : "",
            "655",
            InputType.TYPE_CLASS_NUMBER
        );
        cpCol.addView(cpEt);

        spCpRow.addView(spCol);
        spCpRow.addView(cpCol);
        root.addView(spCpRow);

        // Ring Color Status + Manual Selector Pills
        TextView ringStatusTv = fieldLabel("Color del círculo de captura:");
        ringStatusTv.setPadding(0, dp(4), 0, dp(3));
        root.addView(ringStatusTv);

        LinearLayout ringRow = new LinearLayout(this);
        ringRow.setOrientation(LinearLayout.HORIZONTAL);
        ringRow.setPadding(0, 0, 0, dp(6));

        Button rGreen = new Button(this);
        Button rYellow = new Button(this);
        Button rOrange = new Button(this);
        Button rRed = new Button(this);
        Button rNone = new Button(this);
        ringRow.addView(rGreen);
        ringRow.addView(rYellow);
        ringRow.addView(rOrange);
        ringRow.addView(rRed);
        ringRow.addView(rNone);
        root.addView(ringRow);

        // Ball Selector + Weather Boost
        LinearLayout ballRow = new LinearLayout(this);
        ballRow.setOrientation(LinearLayout.HORIZONTAL);
        ballRow.setPadding(0, 0, 0, dp(6));

        Button pokeBtn = new Button(this);
        Button greatBtn = new Button(this);
        Button ultraBtn = new Button(this);
        Button wbBtn = new Button(this);
        ballRow.addView(pokeBtn);
        ballRow.addView(greatBtn);
        ballRow.addView(ultraBtn);
        ballRow.addView(wbBtn);
        root.addView(ballRow);

        Runnable refreshCatchEstimate = () -> {
            styleCatchChip(rGreen, "Verde", currentRing.detected && currentRing.hueDeg >= 80, Color.parseColor("#22C55E"));
            styleCatchChip(rYellow, "Amar.", currentRing.detected && currentRing.hueDeg >= 45 && currentRing.hueDeg < 80, Color.parseColor("#EAB308"));
            styleCatchChip(rOrange, "Naran.", currentRing.detected && currentRing.hueDeg >= 18 && currentRing.hueDeg < 45, Color.parseColor("#F97316"));
            styleCatchChip(rRed, "Rojo", currentRing.detected && currentRing.hueDeg < 18, Color.parseColor("#EF4444"));
            styleCatchChip(rNone, "Sin", !currentRing.detected, Color.parseColor("#6D717C"));

            styleCatchChip(pokeBtn, "Poké", currentBallMult < 1.25, Color.parseColor("#F23F43"));
            styleCatchChip(greatBtn, "Super", currentBallMult >= 1.25 && currentBallMult < 1.75, Color.parseColor("#3B82F6"));
            styleCatchChip(ultraBtn, "Ultra", currentBallMult >= 1.75, Color.parseColor("#F0B232"));
            styleCatchChip(wbBtn, "Clima", currentWeatherBoost, Color.parseColor("#38BDF8"));

            ringStatusTv.setText(
                currentRing.detected
                    ? ("Círculo: " + currentRing.colorLabel + " (prob ~" + Math.round(currentRing.catchProb * 100) + "%)")
                    : "Color del círculo (no detectado · toca uno o escanea):"
            );

            ShowcaseCalculator.SpeciesSize sp = ShowcaseCalculator.findForUserInput(currentSpecies);
            if (sp == null || currentCatchCp < 10) {
                ivRangeTv.setText("—");
                hundoBadgeTv.setVisibility(View.GONE);
                detailTv.setText("Escanea la pantalla de captura o introduce Pokémon y PC");
                return;
            }

            Double ringProb = currentRing.detected ? currentRing.catchProb : null;
            CatchIvEstimator.EstimateResult est = CatchIvEstimator.estimate(
                sp.dexId,
                currentCatchCp,
                ringProb,
                currentBallMult,
                currentWeatherBoost
            );

            if (!est.valid) {
                ivRangeTv.setText("Sin coincidencia");
                hundoBadgeTv.setVisibility(View.GONE);
                detailTv.setText(est.note);
                return;
            }

            ivRangeTv.setText("IV " + est.rangeText());
            if (est.guaranteedHundo) {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("★ ¡100% GARANTIZADO! (Nv. " + est.minLevel + ")");
                hundoBadgeTv.setTextColor(Color.parseColor("#FDE047"));
            } else if (est.possibleHundo) {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("★ Posible 100% · Media ~" + est.avgIvPct + "% (" + est.combinations + " comb.)");
                hundoBadgeTv.setTextColor(Color.parseColor("#4ADE80"));
            } else {
                hundoBadgeTv.setVisibility(View.VISIBLE);
                hundoBadgeTv.setText("Media ~" + est.avgIvPct + "% · " + est.combinations + " combinaciones posibles");
                hundoBadgeTv.setTextColor(Color.parseColor("#949BA4"));
            }
            detailTv.setText(sp.name + " · PC " + currentCatchCp + " · " + est.note);
        };

        rGreen.setOnClickListener(v -> {
            currentRing = CatchRingScanner.RingResult.fromManualColor("green");
            if (activeWarnBoxRef != null) activeWarnBoxRef.setVisibility(View.GONE);
            refreshCatchEstimate.run();
        });
        rYellow.setOnClickListener(v -> {
            currentRing = CatchRingScanner.RingResult.fromManualColor("yellow");
            if (activeWarnBoxRef != null) activeWarnBoxRef.setVisibility(View.GONE);
            refreshCatchEstimate.run();
        });
        rOrange.setOnClickListener(v -> {
            currentRing = CatchRingScanner.RingResult.fromManualColor("orange");
            if (activeWarnBoxRef != null) activeWarnBoxRef.setVisibility(View.GONE);
            refreshCatchEstimate.run();
        });
        rRed.setOnClickListener(v -> {
            currentRing = CatchRingScanner.RingResult.fromManualColor("red");
            if (activeWarnBoxRef != null) activeWarnBoxRef.setVisibility(View.GONE);
            refreshCatchEstimate.run();
        });
        rNone.setOnClickListener(v -> { currentRing = CatchRingScanner.RingResult.none(); refreshCatchEstimate.run(); });

        pokeBtn.setOnClickListener(v -> { currentBallMult = 1.0; refreshCatchEstimate.run(); });
        greatBtn.setOnClickListener(v -> { currentBallMult = 1.5; refreshCatchEstimate.run(); });
        ultraBtn.setOnClickListener(v -> { currentBallMult = 2.0; refreshCatchEstimate.run(); });
        wbBtn.setOnClickListener(v -> { currentWeatherBoost = !currentWeatherBoost; refreshCatchEstimate.run(); });

        spEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentSpecies = s.trim();
            refreshCatchEstimate.run();
        }));
        cpEt.addTextChangedListener(new SimpleWatcher(s -> {
            try {
                currentCatchCp = s.trim().isEmpty() ? 0 : Integer.parseInt(s.trim());
            } catch (NumberFormatException e) {
                currentCatchCp = 0;
            }
            refreshCatchEstimate.run();
        }));

        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        Button scanAgainBtn = buildPrimaryButton("Escanear captura", Color.parseColor("#23A55A"));
        scanAgainBtn.setOnClickListener(v -> captureAndScanThenOpenPanel());
        actions.addView(scanAgainBtn);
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

    private void closePanel() {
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
}
