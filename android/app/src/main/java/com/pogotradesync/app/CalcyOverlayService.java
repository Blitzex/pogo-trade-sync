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
import android.text.TextWatcher;
import android.util.DisplayMetrics;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.View;
import android.view.WindowManager;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;
import androidx.core.app.NotificationCompat;
import java.nio.ByteBuffer;

/**
 * Native Android floating overlay (PokeGenie-style) that hovers over Pokémon GO:
 * - Draggable team-colored "IV" bubble
 * - 1-tap screen appraisal scan (when MediaProjection granted) OR instant manual IV sliders
 * - Formats nickname using user's exact hierarchy (e.g. Kyurem¹⁰⁰✓✓) and auto-copies to clipboard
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
    private View bubbleView;
    private WindowManager.LayoutParams bubbleParams;
    private View panelView;
    private WindowManager.LayoutParams panelParams;

    private MediaProjection mediaProjection;
    private final Handler mainHandler = new Handler(Looper.getMainLooper());

    // Current config & evaluator state
    private String ivStyle = "superscript";
    private String tickSymbol = "✓";
    private int level40Threshold = 40;
    private int level50Threshold = 50;
    private int maxLength = 12;
    private String teamColor = "mystic";
    private String currentSpecies = "Kyurem";
    private int currentAtk = 15;
    private int currentDef = 15;
    private int currentSta = 15;
    private int currentLevel = 50;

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
                MediaProjectionManager mpm = (MediaProjectionManager) getSystemService(MEDIA_PROJECTION_SERVICE);
                if (mediaProjection != null) {
                    mediaProjection.stop();
                }
                mediaProjection = mpm.getMediaProjection(resultCode, data);
                hasProjection = mediaProjection != null;
                Toast.makeText(this, "Escaneo de valoración activado", Toast.LENGTH_SHORT).show();
            }
            return START_STICKY;
        }

        if (ACTION_UPDATE_CONFIG.equals(action)) {
            refreshBubbleTheme();
            return START_STICKY;
        }

        // ACTION_START
        startForegroundWithType(hasProjection);
        if (bubbleView == null) {
            createFloatingBubble();
        } else {
            refreshBubbleTheme();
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
    }

    private void startForegroundWithType(boolean withMediaProjection) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel ch = new NotificationChannel(
                CHANNEL_ID,
                "Botón flotante IV (PokeGenie)",
                NotificationManager.IMPORTANCE_LOW
            );
            NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
            nm.createNotificationChannel(ch);
        }

        Notification notif = new NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("PoGO Trade Sync · Evaluador IV activo")
            .setContentText("Toca el botón flotante IV sobre Pokémon GO para evaluar y copiar")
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
        btn.setText("IV");
        btn.setTextColor(Color.WHITE);
        btn.setTextSize(15);
        btn.setGravity(Gravity.CENTER);
        btn.setElevation(dp(6));
        applyBubbleBackground(btn);

        int size = dp(52);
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
        windowManager.addView(bubbleView, bubbleParams);
    }

    private void applyBubbleBackground(View v) {
        GradientDrawable bg = new GradientDrawable();
        bg.setShape(GradientDrawable.OVAL);
        bg.setColor(getTeamPrimaryColor());
        bg.setStroke(dp(2), Color.WHITE);
        v.setBackground(bg);
    }

    private void refreshBubbleTheme() {
        if (bubbleView != null) {
            applyBubbleBackground(bubbleView);
        }
    }

    private void onBubbleTapped() {
        if (panelView != null) {
            closePanel();
            return;
        }
        if (mediaProjection != null) {
            captureAndScanThenOpenPanel();
        } else {
            openEvaluatorPanel(false);
        }
    }

    private void captureAndScanThenOpenPanel() {
        try {
            DisplayMetrics dm = getResources().getDisplayMetrics();
            int width = dm.widthPixels;
            int height = dm.heightPixels;
            int density = dm.densityDpi;

            ImageReader reader = ImageReader.newInstance(width, height, PixelFormat.RGBA_8888, 2);
            VirtualDisplay vd = mediaProjection.createVirtualDisplay(
                "PoGOIvScan",
                width,
                height,
                density,
                DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR,
                reader.getSurface(),
                null,
                mainHandler
            );

            mainHandler.postDelayed(() -> {
                boolean scanned = false;
                try {
                    Image img = reader.acquireLatestImage();
                    if (img != null) {
                        Image.Plane[] planes = img.getPlanes();
                        ByteBuffer buffer = planes[0].getBuffer();
                        int pixelStride = planes[0].getPixelStride();
                        int rowStride = planes[0].getRowStride();
                        int rowPadding = rowStride - pixelStride * width;
                        Bitmap bmp = Bitmap.createBitmap(
                            width + rowPadding / pixelStride,
                            height,
                            Bitmap.Config.ARGB_8888
                        );
                        bmp.copyPixelsFromBuffer(buffer);
                        img.close();

                        AppraisalScanner.ScanResult res = AppraisalScanner.scanAppraisalBitmap(bmp);
                        bmp.recycle();
                        if (res.found) {
                            currentAtk = res.atk;
                            currentDef = res.def;
                            currentSta = res.sta;
                            scanned = true;
                            copyNicknameToClipboard();
                        }
                    }
                } catch (Exception ignored) {
                    // Fallback to manual panel cleanly
                } finally {
                    vd.release();
                    reader.close();
                }
                openEvaluatorPanel(scanned);
            }, 180);
        } catch (Exception e) {
            openEvaluatorPanel(false);
        }
    }

    private void openEvaluatorPanel(boolean autoScanned) {
        if (panelView != null) closePanel();

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(14), dp(12), dp(14), dp(12));
        GradientDrawable cardBg = new GradientDrawable();
        cardBg.setColor(Color.parseColor("#EE0F172A"));
        cardBg.setCornerRadius(dp(16));
        cardBg.setStroke(dp(2), getTeamPrimaryColor());
        root.setBackground(cardBg);

        // Header Row
        LinearLayout header = new LinearLayout(this);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);

        TextView title = new TextView(this);
        title.setText(autoScanned ? "IV detectado (auto-copiado)" : "Evaluador IV · Renombrado");
        title.setTextColor(Color.WHITE);
        title.setTextSize(13);
        title.setLayoutParams(new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        header.addView(title);

        Button closeBtn = new Button(this);
        closeBtn.setText("✕");
        closeBtn.setTextColor(Color.WHITE);
        closeBtn.setBackgroundColor(Color.TRANSPARENT);
        closeBtn.setMinWidth(dp(32));
        closeBtn.setMinimumWidth(dp(32));
        closeBtn.setOnClickListener(v -> closePanel());
        header.addView(closeBtn);
        root.addView(header);

        // Preview Nickname
        TextView previewTv = new TextView(this);
        previewTv.setTextColor(Color.parseColor("#67E8F9"));
        previewTv.setTextSize(19);
        previewTv.setPadding(0, dp(4), 0, dp(6));
        root.addView(previewTv);

        // Species Input
        EditText speciesEt = new EditText(this);
        speciesEt.setText(currentSpecies);
        speciesEt.setHint("Nombre Pokémon (ej: Kyurem)");
        speciesEt.setTextColor(Color.WHITE);
        speciesEt.setHintTextColor(Color.parseColor("#94A3B8"));
        speciesEt.setTextSize(14);
        speciesEt.setSingleLine(true);
        root.addView(speciesEt);

        Runnable updatePreview = () -> {
            int pct = Math.round(((currentAtk + currentDef + currentSta) / 45f) * 100f);
            String nick = formatNickname();
            previewTv.setText(nick + "   (" + currentAtk + "/" + currentDef + "/" + currentSta + " · " + pct + "%)");
        };

        speciesEt.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence s, int start, int count, int after) {}
            @Override public void onTextChanged(CharSequence s, int start, int before, int count) {
                currentSpecies = s.toString().trim();
                updatePreview.run();
            }
            @Override public void afterTextChanged(Editable s) {}
        });

        // 3 IV SeekBars (Ataque / Defensa / Salud)
        addIvSlider(root, "ATQ", currentAtk, val -> { currentAtk = val; updatePreview.run(); });
        addIvSlider(root, "DEF", currentDef, val -> { currentDef = val; updatePreview.run(); });
        addIvSlider(root, "SAL", currentSta, val -> { currentSta = val; updatePreview.run(); });

        // Level Quick Buttons (<40, 40+ ✓, 50 ✓✓)
        LinearLayout levelRow = new LinearLayout(this);
        levelRow.setOrientation(LinearLayout.HORIZONTAL);
        levelRow.setPadding(0, dp(6), 0, dp(6));

        addSmallBtn(levelRow, "<40", v -> { currentLevel = 25; updatePreview.run(); });
        addSmallBtn(levelRow, "40+ " + tickSymbol, v -> { currentLevel = 40; updatePreview.run(); });
        addSmallBtn(levelRow, "50 " + tickSymbol + tickSymbol, v -> { currentLevel = 50; updatePreview.run(); });
        root.addView(levelRow);

        // Action Buttons (Copiar / Quitar burbuja)
        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);

        Button copyBtn = new Button(this);
        copyBtn.setText("Copiar nombre");
        copyBtn.setTextColor(Color.parseColor("#0B1020"));
        GradientDrawable copyBg = new GradientDrawable();
        copyBg.setColor(getTeamPrimaryColor());
        copyBg.setCornerRadius(dp(10));
        copyBtn.setBackground(copyBg);
        copyBtn.setLayoutParams(new LinearLayout.LayoutParams(0, dp(40), 1f));
        copyBtn.setOnClickListener(v -> {
            copyNicknameToClipboard();
            closePanel();
        });
        actions.addView(copyBtn);

        Button stopBtn = new Button(this);
        stopBtn.setText("Ocultar");
        stopBtn.setTextColor(Color.parseColor("#FDA4AF"));
        stopBtn.setBackgroundColor(Color.TRANSPARENT);
        stopBtn.setOnClickListener(v -> stopSelf());
        actions.addView(stopBtn);

        root.addView(actions);
        updatePreview.run();

        int type = Build.VERSION.SDK_INT >= Build.VERSION_CODES.O
            ? WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            : WindowManager.LayoutParams.TYPE_PHONE;

        panelParams = new WindowManager.LayoutParams(
            dp(300),
            WindowManager.LayoutParams.WRAP_CONTENT,
            type,
            WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
            PixelFormat.TRANSLUCENT
        );
        panelParams.gravity = Gravity.TOP | Gravity.CENTER_HORIZONTAL;
        panelParams.y = dp(90);

        panelView = root;
        windowManager.addView(panelView, panelParams);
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
        b.setTextSize(11);
        b.setTextColor(Color.WHITE);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.parseColor("#1E293B"));
        bg.setCornerRadius(dp(8));
        b.setBackground(bg);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, dp(34), 1f);
        lp.setMargins(dp(3), 0, dp(3), 0);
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
        if (mediaProjection != null) {
            mediaProjection.stop();
            mediaProjection = null;
        }
        hasProjection = false;
        isRunning = false;
    }
}
