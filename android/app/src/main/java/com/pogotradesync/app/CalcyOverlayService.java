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
import android.os.IBinder;
import android.os.Looper;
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
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;
import androidx.core.app.NotificationCompat;
import java.nio.ByteBuffer;
import java.util.Locale;

/**
 * Native Android floating overlay (PokeGenie-style) that hovers over Pokémon GO:
 * - Draggable team-colored "IV" / "XXL" bubble
 * - Dual-mode floating panel:
 *   1) IV / Nombre: 1-tap appraisal bar scan + nickname formatter (e.g. Kyurem¹⁰⁰✓✓)
 *   2) XXL Exhibición: 1-tap OCR scan (species, height m, weight kg, XXL tag) + exact Niantic/PokemonDB score
 */
public class CalcyOverlayService extends Service {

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
    private TextView bubbleView;
    private WindowManager.LayoutParams bubbleParams;
    private View panelView;
    private WindowManager.LayoutParams panelParams;
    private int savedPanelX = Integer.MIN_VALUE;
    private int savedPanelY = -1;

    private MediaProjection mediaProjection;
    private ImageReader persistentReader;
    private VirtualDisplay persistentVirtualDisplay;
    private int captureWidth = 0;
    private int captureHeight = 0;
    private final Handler mainHandler = new Handler(Looper.getMainLooper());
    private boolean projectionCallbackRegistered = false;

    // Active overlay mode ("iv" or "xxl")
    private String activeTab = "iv";

    // Current config & IV evaluator state
    private String ivStyle = "superscript";
    private String tickSymbol = "✓";
    private int level40Threshold = 40;
    private int level50Threshold = 50;
    private int maxLength = 12;
    private String teamColor = "mystic";
    private String currentSpecies = "Garchomp";
    private int currentAtk = 15;
    private int currentDef = 15;
    private int currentSta = 15;
    private int currentLevel = 50;

    // XXL Showcase state
    private double currentHeightM = 3.25;
    private double currentWeightKg = 195.0;
    private boolean currentIsXxl = true;
    private boolean currentBuddyMode = false;

    @Override
    public void onCreate() {
        super.onCreate();
        ShowcaseCalculator.ensureLoaded(this);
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
                    projectionCallbackRegistered = true;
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
            return START_STICKY;
        }

        if (ACTION_UPDATE_CONFIG.equals(action)) {
            refreshBubbleAppearance();
            return START_STICKY;
        }

        // ACTION_START
        startForegroundWithType(hasProjection);
        if (bubbleView == null) {
            createFloatingBubble();
        } else {
            refreshBubbleAppearance();
        }
        isRunning = true;
        return START_STICKY;
    }

    private void readConfigExtras(Intent intent) {
        if (intent.hasExtra("ivStyle")) ivStyle = intent.getStringExtra("ivStyle");
        if (intent.hasExtra("tickSymbol")) tickSymbol = intent.getStringExtra("tickSymbol");
        if (intent.hasExtra("level40Threshold")) level40Threshold = intent.getIntExtra("level40Threshold", 40);
        if (intent.hasExtra("level50Threshold")) level50Threshold = intent.getIntExtra("level50Threshold", 50);
        if (intent.hasExtra("maxLength")) maxLength = intent.getIntExtra("maxLength", 12);
        if (intent.hasExtra("defaultSpecies")) {
            String sp = intent.getStringExtra("defaultSpecies");
            if (sp != null && !sp.trim().isEmpty()) currentSpecies = sp.trim();
        }
        if (intent.hasExtra("team")) {
            String t = intent.getStringExtra("team");
            if (t != null && !t.isEmpty()) teamColor = t;
        }
        if (intent.hasExtra("initialTab")) {
            String tab = intent.getStringExtra("initialTab");
            if ("xxl".equals(tab) || "iv".equals(tab)) {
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
            currentIsXxl = intent.getBooleanExtra("defaultIsXxl", true);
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
            .setContentTitle("PoGO Trade Sync · Flotante IV + XXL activo")
            .setContentText("Toca la burbuja sobre Pokémon GO para evaluar IVs o Exhibiciones XXL")
            .setSmallIcon(android.R.drawable.ic_menu_compass)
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
        if ("valor".equals(teamColor)) return Color.parseColor("#EF4444");
        if ("instinct".equals(teamColor)) return Color.parseColor("#F59E0B");
        return Color.parseColor("#06B6D4");
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private void createFloatingBubble() {
        windowManager = (WindowManager) getSystemService(WINDOW_SERVICE);

        TextView btn = new TextView(this);
        btn.setTextColor(Color.WHITE);
        btn.setTypeface(Typeface.DEFAULT_BOLD);
        btn.setGravity(Gravity.CENTER);
        btn.setElevation(dp(6));

        int size = dp(54);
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

        btn.setOnTouchListener(new View.OnTouchListener() {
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

        bubbleView = btn;
        refreshBubbleAppearance();
        windowManager.addView(bubbleView, bubbleParams);
    }

    private void refreshBubbleAppearance() {
        if (bubbleView == null) return;
        boolean isXxlMode = "xxl".equals(activeTab);
        bubbleView.setText(isXxlMode ? "XXL" : "IV");
        bubbleView.setTextSize(isXxlMode ? 13 : 15);
        GradientDrawable bg = new GradientDrawable();
        bg.setShape(GradientDrawable.OVAL);
        bg.setColor(isXxlMode ? Color.parseColor("#D97706") : getTeamPrimaryColor());
        bg.setStroke(dp(2), Color.WHITE);
        bubbleView.setBackground(bg);
    }

    private void onBubbleTapped() {
        if (panelView != null) {
            closePanel();
            return;
        }
        if (mediaProjection != null) {
            captureAndScanThenOpenPanel();
        } else {
            openFloatingPanel(null);
        }
    }

    private void setupPersistentCapture() {
        if (mediaProjection == null) return;
        try {
            WindowManager wm = (WindowManager) getSystemService(WINDOW_SERVICE);
            DisplayMetrics dm = new DisplayMetrics();
            int density = getResources().getDisplayMetrics().densityDpi;
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && wm != null) {
                android.graphics.Rect bounds = wm.getMaximumWindowMetrics().getBounds();
                captureWidth = bounds.width();
                captureHeight = bounds.height();
            } else if (wm != null) {
                wm.getDefaultDisplay().getRealMetrics(dm);
                captureWidth = dm.widthPixels;
                captureHeight = dm.heightPixels;
                density = dm.densityDpi;
            } else {
                DisplayMetrics fallback = getResources().getDisplayMetrics();
                captureWidth = fallback.widthPixels;
                captureHeight = fallback.heightPixels;
            }

            // Use half resolution on huge screens if needed? No — keep full width <= 1080 or scale smoothly
            // Full physical resolution keeps OCR and 1px bar measurement crisp!
            persistentReader = ImageReader.newInstance(captureWidth, captureHeight, PixelFormat.RGBA_8888, 3);
            persistentVirtualDisplay = mediaProjection.createVirtualDisplay(
                "PoGOScreenScanPersistent",
                captureWidth,
                captureHeight,
                density,
                DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR,
                persistentReader.getSurface(),
                null,
                mainHandler
            );
        } catch (Exception e) {
            releaseProjectionResources();
        }
    }

    private void releaseProjectionResources() {
        if (persistentVirtualDisplay != null) {
            try { persistentVirtualDisplay.release(); } catch (Exception ignored) {}
            persistentVirtualDisplay = null;
        }
        if (persistentReader != null) {
            try { persistentReader.close(); } catch (Exception ignored) {}
            persistentReader = null;
        }
        if (mediaProjection != null) {
            try { mediaProjection.stop(); } catch (Exception ignored) {}
            mediaProjection = null;
        }
        projectionCallbackRegistered = false;
        hasProjection = false;
    }

    private Bitmap grabLatestBitmapFromReader() {
        if (persistentReader == null) return null;
        Image img = null;
        try {
            img = persistentReader.acquireLatestImage();
            if (img == null) return null;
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
        } finally {
            if (img != null) {
                try { img.close(); } catch (Exception ignored) {}
            }
        }
    }

    private void captureAndScanThenOpenPanel() {
        closePanel();
        if (bubbleView != null) {
            bubbleView.setVisibility(View.INVISIBLE);
        }

        // Wait 180ms for SurfaceFlinger to composite a fresh frame without the floating overlay
        mainHandler.postDelayed(() -> {
            if (mediaProjection == null || persistentReader == null || persistentVirtualDisplay == null) {
                if (bubbleView != null) bubbleView.setVisibility(View.VISIBLE);
                openFloatingPanel("Activa 'Escaneo en pantalla' en la app");
                return;
            }

            Bitmap capturedBmp = grabLatestBitmapFromReader();
            if (capturedBmp == null) {
                // Retry once after 140ms if SurfaceFlinger hadn't flushed a new frame yet
                mainHandler.postDelayed(() -> {
                    Bitmap retryBmp = grabLatestBitmapFromReader();
                    if (bubbleView != null) bubbleView.setVisibility(View.VISIBLE);
                    processCapturedBitmap(retryBmp);
                }, 140);
                return;
            }

            if (bubbleView != null) bubbleView.setVisibility(View.VISIBLE);
            processCapturedBitmap(capturedBmp);
        }, 180);
    }

    private void processCapturedBitmap(Bitmap capturedBmp) {
        if (capturedBmp == null) {
            openFloatingPanel("Sin imagen · desliza un poco y reintenta");
            return;
        }

        // 1) Fast 4-invariant pixel scan for Appraisal IV bars (Valor/Mystic/Instinct safe)
        AppraisalScanner.ScanResult ivRes = AppraisalScanner.scanAppraisalBitmap(capturedBmp);
        final boolean ivFound = ivRes.found;
        if (ivFound) {
            currentAtk = ivRes.atk;
            currentDef = ivRes.def;
            currentSta = ivRes.sta;
        }

        // 2) On-device ML Kit OCR for Species (including appraisal speech bubble!), Height (m), Weight (kg), XXL
        final Bitmap bmpForOcr = capturedBmp;
        PokemonScreenOcr.scanBitmap(bmpForOcr, ocrRes -> {
            try {
                if (!bmpForOcr.isRecycled()) bmpForOcr.recycle();
            } catch (Exception ignored) {}

            StringBuilder scanBanner = new StringBuilder();
            if (ocrRes.species != null) {
                currentSpecies = ocrRes.species.name;
            }
            if (ocrRes.heightM != null) {
                currentHeightM = ocrRes.heightM;
            }
            if (ocrRes.weightKg != null) {
                currentWeightKg = ocrRes.weightKg;
            }
            if (ocrRes.isXxl != null) {
                currentIsXxl = ocrRes.isXxl;
            } else if (ocrRes.heightM != null && ocrRes.species != null) {
                currentIsXxl = (ocrRes.heightM / ocrRes.species.heightM) >= 1.5;
            }

            if (ivFound) {
                if (ocrRes.species != null) {
                    scanBanner.append(ocrRes.species.name).append(" · ");
                }
                scanBanner.append("IV ").append(currentAtk).append("/")
                    .append(currentDef).append("/").append(currentSta);
                if ("iv".equals(activeTab)) {
                    copyNicknameToClipboard();
                }
            }
            if (ocrRes.hasSizeData()) {
                if (scanBanner.length() > 0) scanBanner.append(" · ");
                if (ocrRes.species != null && !ivFound) {
                    scanBanner.append(ocrRes.species.name).append(" · ");
                }
                scanBanner.append(String.format(Locale.US, "%.2fm / %.2fkg", currentHeightM, currentWeightKg));
            } else if (ocrRes.species != null && !ivFound) {
                scanBanner.append("Detectado: ").append(ocrRes.species.name);
            }

            mainHandler.post(() ->
                openFloatingPanel(
                    scanBanner.length() > 0
                        ? scanBanner.toString()
                        : ("xxl".equals(activeTab)
                            ? "No se vio altura/peso · abre ficha Pokémon"
                            : "Abre Valoración para leer las barras IV")
                )
            );
        });
    }

    private void openFloatingPanel(String scanStatusNote) {
        if (panelView != null) closePanel();
        refreshBubbleAppearance();

        ScrollView scrollView = new ScrollView(this);
        scrollView.setVerticalScrollBarEnabled(false);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(12), dp(8), dp(12), dp(10));
        GradientDrawable cardBg = new GradientDrawable();
        cardBg.setColor(Color.parseColor("#E30F172A"));
        cardBg.setCornerRadius(dp(16));
        cardBg.setStroke(
            dp(1),
            "xxl".equals(activeTab) ? Color.parseColor("#F59E0B") : getTeamPrimaryColor()
        );
        root.setBackground(cardBg);

        // Top Drag Handle Pill (makes dragging obvious & effortless)
        LinearLayout dragHandleWrap = new LinearLayout(this);
        dragHandleWrap.setOrientation(LinearLayout.VERTICAL);
        dragHandleWrap.setGravity(Gravity.CENTER_HORIZONTAL);
        dragHandleWrap.setPadding(0, dp(2), 0, dp(6));

        View handlePill = new View(this);
        GradientDrawable pillBg = new GradientDrawable();
        pillBg.setColor(Color.parseColor("#64748B"));
        pillBg.setCornerRadius(dp(4));
        handlePill.setBackground(pillBg);
        handlePill.setLayoutParams(new LinearLayout.LayoutParams(dp(40), dp(4)));
        dragHandleWrap.addView(handlePill);
        root.addView(dragHandleWrap);

        // Header Row (also draggable anywhere on the title)
        LinearLayout header = new LinearLayout(this);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);

        TextView title = new TextView(this);
        title.setText(scanStatusNote != null ? "✓ " + scanStatusNote : "Arrastra para mover");
        title.setTextColor(scanStatusNote != null ? Color.parseColor("#6EE7B7") : Color.parseColor("#CBD5E1"));
        title.setTextSize(12);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        title.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        header.addView(title);

        if (mediaProjection != null) {
            Button rescanBtn = new Button(this);
            rescanBtn.setText("Escanear");
            rescanBtn.setTextSize(10);
            rescanBtn.setAllCaps(false);
            rescanBtn.setTextColor(Color.parseColor("#67E8F9"));
            GradientDrawable rsBg = new GradientDrawable();
            rsBg.setColor(Color.parseColor("#1E293B"));
            rsBg.setCornerRadius(dp(8));
            rsBg.setStroke(dp(1), Color.parseColor("#0891B2"));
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

        Button closeBtn = new Button(this);
        closeBtn.setText("✕");
        closeBtn.setTextColor(Color.WHITE);
        closeBtn.setBackgroundColor(Color.TRANSPARENT);
        closeBtn.setMinWidth(dp(30));
        closeBtn.setMinimumWidth(dp(30));
        closeBtn.setOnClickListener(v -> closePanel());
        header.addView(closeBtn);
        root.addView(header);

        // Mode Switch Tabs: [ IV / Nombre ]  [ XXL Exhibición ]
        LinearLayout tabRow = new LinearLayout(this);
        tabRow.setOrientation(LinearLayout.HORIZONTAL);
        tabRow.setPadding(0, dp(6), 0, dp(8));

        Button ivTabBtn = buildTabButton("IV / Nombre", "iv".equals(activeTab), getTeamPrimaryColor());
        ivTabBtn.setOnClickListener(v -> {
            if (!"iv".equals(activeTab)) {
                activeTab = "iv";
                openFloatingPanel(null);
            }
        });

        Button xxlTabBtn = buildTabButton("XXL Exhibición", "xxl".equals(activeTab), Color.parseColor("#F59E0B"));
        xxlTabBtn.setOnClickListener(v -> {
            if (!"xxl".equals(activeTab)) {
                activeTab = "xxl";
                openFloatingPanel(null);
            }
        });

        tabRow.addView(ivTabBtn);
        tabRow.addView(xxlTabBtn);
        root.addView(tabRow);

        if ("xxl".equals(activeTab)) {
            buildXxlTabContent(root);
        } else {
            buildIvTabContent(root);
        }

        scrollView.addView(root);

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;

        int panelW = dp(292);
        DisplayMetrics dm = getResources().getDisplayMetrics();
        int maxPanelHeight = (int) (dm.heightPixels * 0.76f);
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
        b.setTextSize(12);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(active ? Color.parseColor("#0B1020") : Color.parseColor("#CBD5E1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(active ? activeColor : Color.parseColor("#1E293B"));
        bg.setCornerRadius(dp(10));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(34), 1f);
        lp.setMargins(dp(3), 0, dp(3), 0);
        b.setLayoutParams(lp);
        return b;
    }

    private void buildIvTabContent(LinearLayout root) {
        // Preview Nickname
        TextView previewTv = new TextView(this);
        previewTv.setTextColor(Color.parseColor("#67E8F9"));
        previewTv.setTextSize(18);
        previewTv.setTypeface(Typeface.DEFAULT_BOLD);
        previewTv.setPadding(0, dp(2), 0, dp(6));
        root.addView(previewTv);

        // Species Input
        EditText speciesEt = styledInput(currentSpecies, "Nombre Pokémon (ej: Kyurem)", InputType.TYPE_CLASS_TEXT);
        root.addView(speciesEt);

        Runnable updatePreview = () -> {
            int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
            String nick = formatNickname();
            previewTv.setText(nick + "   (" + currentAtk + "/" + currentDef + "/" + currentSta + " · " + pct + "%)");
        };

        speciesEt.addTextChangedListener(new SimpleWatcher(s -> {
            currentSpecies = s.trim();
            updatePreview.run();
        }));

        // 3 IV SeekBars
        addIvSlider(root, "ATQ", currentAtk, val -> { currentAtk = val; updatePreview.run(); });
        addIvSlider(root, "DEF", currentDef, val -> { currentDef = val; updatePreview.run(); });
        addIvSlider(root, "EST", currentSta, val -> { currentSta = val; updatePreview.run(); });

        // Level Quick Buttons
        LinearLayout levelRow = new LinearLayout(this);
        levelRow.setOrientation(LinearLayout.HORIZONTAL);
        levelRow.setPadding(0, dp(6), 0, dp(8));
        addSmallBtn(levelRow, "<40", v -> { currentLevel = 25; updatePreview.run(); });
        addSmallBtn(levelRow, "40+ " + tickSymbol, v -> { currentLevel = 40; updatePreview.run(); });
        addSmallBtn(levelRow, "50 " + tickSymbol + tickSymbol, v -> { currentLevel = 50; updatePreview.run(); });
        root.addView(levelRow);

        // Actions
        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);

        Button copyBtn = buildPrimaryButton("Copiar nombre", getTeamPrimaryColor());
        copyBtn.setOnClickListener(v -> {
            copyNicknameToClipboard();
            closePanel();
        });
        actions.addView(copyBtn);
        actions.addView(buildHideButton());

        root.addView(actions);
        updatePreview.run();
    }

    private void buildXxlTabContent(LinearLayout root) {
        // Score Card
        LinearLayout scoreBox = new LinearLayout(this);
        scoreBox.setOrientation(LinearLayout.VERTICAL);
        scoreBox.setPadding(dp(10), dp(8), dp(10), dp(8));
        GradientDrawable scoreBg = new GradientDrawable();
        scoreBg.setColor(Color.parseColor("#2A1F0D"));
        scoreBg.setCornerRadius(dp(12));
        scoreBg.setStroke(dp(1), Color.parseColor("#F59E0B"));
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
        speciesInfoTv.setTextColor(Color.parseColor("#94A3B8"));
        speciesInfoTv.setTextSize(10);
        speciesInfoTv.setPadding(0, dp(2), 0, 0);
        scoreBox.addView(speciesInfoTv);

        root.addView(scoreBox);

        // Mode Switch (Especie / Tipo vs Gran Compañero Wailord)
        LinearLayout modeRow = new LinearLayout(this);
        modeRow.setOrientation(LinearLayout.HORIZONTAL);
        modeRow.setPadding(0, dp(8), 0, dp(6));

        Button speciesModeBtn = new Button(this);
        Button buddyModeBtn = new Button(this);
        modeRow.addView(speciesModeBtn);
        modeRow.addView(buddyModeBtn);
        root.addView(modeRow);

        // Species Input
        TextView spLbl = fieldLabel("Pokémon (1.025 especies)");
        root.addView(spLbl);
        EditText speciesEt = styledInput(currentSpecies, "Ej: Garchomp, Wailord, Snorlax", InputType.TYPE_CLASS_TEXT);
        root.addView(speciesEt);

        // Height (m) & Weight (kg) Row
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
            String.format(Locale.US, "%.2f", currentHeightM),
            "3.25",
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
            String.format(Locale.US, "%.2f", currentWeightKg),
            "195.00",
            InputType.TYPE_CLASS_NUMBER | InputType.TYPE_NUMBER_FLAG_DECIMAL
        );
        wCol.addView(weightEt);

        hwRow.addView(hCol);
        hwRow.addView(wCol);
        root.addView(hwRow);

        // XXL Bonus Checkbox
        CheckBox xxlCheck = new CheckBox(this);
        xxlCheck.setText("Etiqueta XXL en Pokémon GO (+178 pts)");
        xxlCheck.setTextColor(Color.parseColor("#FDE68A"));
        xxlCheck.setTextSize(12);
        xxlCheck.setChecked(currentIsXxl);
        root.addView(xxlCheck);

        // Compact IV Preset Strip (IV is 0–50 pts)
        LinearLayout ivQuickRow = new LinearLayout(this);
        ivQuickRow.setOrientation(LinearLayout.HORIZONTAL);
        ivQuickRow.setGravity(Gravity.CENTER_VERTICAL);
        ivQuickRow.setPadding(0, dp(2), 0, dp(8));

        TextView ivSummaryTv = new TextView(this);
        ivSummaryTv.setTextColor(Color.parseColor("#94A3B8"));
        ivSummaryTv.setTextSize(11);
        ivSummaryTv.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1.3f));
        ivQuickRow.addView(ivSummaryTv);

        // Action row declared early so updateXxlScore can update copy button text
        Button copyBtn = buildPrimaryButton("Copiar pts", Color.parseColor("#F59E0B"));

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
                currentIsXxl,
                currentBuddyMode
            );
            latestScore[0] = res;
            scoreMainTv.setText(res.rangeText() + " pts");
            breakdownTv.setText(
                "Alt " + res.heightPoints + " · Peso " + res.weightPoints +
                " · IV " + res.ivPoints + " · +" + res.xxlBonus + " XXL"
            );
            String spTag = sp != null
                ? (res.species.name + " · Media " + res.species.heightM + "m / " + res.species.weightKg +
                    "kg · Est: " + res.sizeCategory)
                : ("Especie no encontrada (usando " + res.species.name + ")");
            speciesInfoTv.setText(spTag);
            ivSummaryTv.setText("IV " + currentAtk + "/" + currentDef + "/" + currentSta + " (" + res.ivPoints + "p)");
            copyBtn.setText("Copiar XXL" + res.exactPoints);
        };

        addSmallBtn(ivQuickRow, "100%", v -> {
            currentAtk = 15; currentDef = 15; currentSta = 15;
            updateXxlScore.run();
        });
        addSmallBtn(ivQuickRow, "~50%", v -> {
            currentAtk = 8; currentDef = 8; currentSta = 8;
            updateXxlScore.run();
        });
        addSmallBtn(ivQuickRow, "0%", v -> {
            currentAtk = 0; currentDef = 0; currentSta = 0;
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

        // Bottom Actions
        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        copyBtn.setOnClickListener(v -> {
            ShowcaseCalculator.ScoreResult r = latestScore[0];
            String tag = r != null ? ("XXL" + r.exactPoints) : "XXL";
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

    private void styleMiniToggle(Button b, String text, boolean active) {
        b.setText(text);
        b.setAllCaps(false);
        b.setTextSize(10);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(active ? Color.parseColor("#0B1020") : Color.parseColor("#CBD5E1"));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(active ? Color.parseColor("#FBBF24") : Color.parseColor("#1E293B"));
        bg.setCornerRadius(dp(8));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(30), 1f);
        lp.setMargins(dp(2), 0, dp(2), 0);
        b.setLayoutParams(lp);
    }

    private TextView fieldLabel(String text) {
        TextView tv = new TextView(this);
        tv.setText(text);
        tv.setTextColor(Color.parseColor("#94A3B8"));
        tv.setTextSize(10);
        tv.setTypeface(Typeface.DEFAULT_BOLD);
        return tv;
    }

    private EditText styledInput(String initial, String hint, int inputType) {
        EditText et = new EditText(this);
        et.setText(initial);
        et.setHint(hint);
        et.setInputType(inputType);
        et.setTextColor(Color.WHITE);
        et.setHintTextColor(Color.parseColor("#64748B"));
        et.setTextSize(14);
        et.setSingleLine(true);
        et.setPadding(dp(8), dp(6), dp(8), dp(6));
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#0B1222"));
        bg.setCornerRadius(dp(8));
        bg.setStroke(dp(1), Color.parseColor("#334155"));
        et.setBackground(bg);
        return et;
    }

    private Button buildPrimaryButton(String text, int bgColor) {
        Button b = new Button(this);
        b.setText(text);
        b.setAllCaps(false);
        b.setTypeface(Typeface.DEFAULT_BOLD);
        b.setTextColor(Color.parseColor("#0B1020"));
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
        tv.setTextColor(Color.parseColor("#CBD5E1"));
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
        bg.setColor(Color.parseColor("#1E293B"));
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
        isRunning = false;
    }
}
