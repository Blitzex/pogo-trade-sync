package com.pogotradesync.app;

import android.content.Intent;
import android.os.Bundle;
import android.os.SystemClock;
import android.view.View;
import android.webkit.WebView;
import android.widget.Toast;
import androidx.activity.OnBackPressedCallback;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    private long lastBackPressMs = 0L;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        if (BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            registerPlugin(ApkUpdaterPlugin.class);
        }
        registerPlugin(FloatingOverlayPlugin.class);
        registerPlugin(PlayBillingPlugin.class);
        super.onCreate(savedInstanceState);

        // Adapt cleanly to ALL Android navigation modes (3-button nav bar, gesture pill, cutouts & keyboard)
        View contentView = findViewById(android.R.id.content);
        if (contentView != null) {
            ViewCompat.setOnApplyWindowInsetsListener(contentView, (v, windowInsets) -> {
                Insets sys = windowInsets.getInsets(
                    WindowInsetsCompat.Type.systemBars() | WindowInsetsCompat.Type.displayCutout()
                );
                Insets ime = windowInsets.getInsets(WindowInsetsCompat.Type.ime());
                int bottomPad = Math.max(sys.bottom, ime.bottom);
                v.setPadding(sys.left, sys.top, sys.right, bottomPad);
                return WindowInsetsCompat.CONSUMED;
            });
            ViewCompat.requestApplyInsets(contentView);
        }

        // Clean stale downloaded APKs & schedule battery-friendly background update checks (sideload channel)
        if (BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            ApkUpdaterPlugin.cleanUpdateCache(this);
            UpdateCheckWorker.schedulePeriodicCheck(this);
        }

        // Intercept BOTH Android back gesture and tactile back button:
        // First asks the React app to close modals / return to the previous menu;
        // only minimizes the app on double-back from the Home screen.
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                WebView webView = getBridge() != null ? getBridge().getWebView() : null;
                if (webView == null) {
                    handleExitGuard();
                    return;
                }
                webView.evaluateJavascript(
                    "(function(){ return typeof window.__pogoHandleBack === 'function' ? window.__pogoHandleBack() : false; })()",
                    result -> {
                        if ("true".equals(result)) {
                            return; // Handled inside the app (closed modal or went back to previous menu)
                        }
                        handleExitGuard();
                    }
                );
            }
        });
    }

    @Override
    public void onResume() {
        super.onResume();
        if (BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            UpdateCheckWorker.schedulePeriodicCheck(this);
        }
    }

    @Override
    public void onStop() {
        if (BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            UpdateCheckWorker.schedulePeriodicCheck(this);
        }
        super.onStop();
    }

    @Override
    public void onDestroy() {
        if (isFinishing() && FloatingOverlayService.isRunning) {
            try {
                Intent stopIntent = new Intent(this, FloatingOverlayService.class);
                stopIntent.setAction(FloatingOverlayService.ACTION_STOP);
                startService(stopIntent);
            } catch (Exception ignored) {
                stopService(new Intent(this, FloatingOverlayService.class));
            }
        }
        super.onDestroy();
    }

    private void handleExitGuard() {
        long now = SystemClock.uptimeMillis();
        if (now - lastBackPressMs < 2000L) {
            moveTaskToBack(true);
        } else {
            lastBackPressMs = now;
            Toast.makeText(this, "Pulsa atrás otra vez para salir", Toast.LENGTH_SHORT).show();
        }
    }
}
