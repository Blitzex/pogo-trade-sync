package com.pogotradesync.app;

import android.Manifest;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.os.Build;
import androidx.annotation.NonNull;
import androidx.core.app.NotificationCompat;
import androidx.core.content.ContextCompat;
import androidx.work.Constraints;
import androidx.work.ExistingPeriodicWorkPolicy;
import androidx.work.NetworkType;
import androidx.work.PeriodicWorkRequest;
import androidx.work.WorkManager;
import androidx.work.Worker;
import androidx.work.WorkerParameters;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.TimeUnit;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Battery-friendly background update checker using Android WorkManager.
 * Runs periodically (~every 4h when connected, Doze-friendly, survives reboot)
 * even when the app is completely closed, and notifies once per new release.
 */
public final class UpdateCheckWorker extends Worker {

    public static final String WORK_NAME = "tradesync_periodic_update_check";
    private static final String CHANNEL_ID = "tradesync_app_updates";
    private static final int NOTIFICATION_ID = 44019;
    private static final String PREFS_NAME = "tradesync_bg_updater";
    private static final String KEY_LAST_NOTIFIED_CODE = "last_notified_version_code";
    private static final String VERSION_MANIFEST_URL =
        "https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/version.json";

    public static final class ParsedRelease {
        public final int versionCode;
        public final String versionName;
        public final String releaseNotes;

        public ParsedRelease(int versionCode, String versionName, String releaseNotes) {
            this.versionCode = versionCode;
            this.versionName = versionName;
            this.releaseNotes = releaseNotes;
        }
    }

    public UpdateCheckWorker(@NonNull Context context, @NonNull WorkerParameters params) {
        super(context, params);
    }

    public static void schedulePeriodicCheck(@NonNull Context context) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) return;
        try {
            Constraints constraints = new Constraints.Builder()
                .setRequiredNetworkType(NetworkType.CONNECTED)
                .build();
            PeriodicWorkRequest req = new PeriodicWorkRequest.Builder(
                UpdateCheckWorker.class,
                4,
                TimeUnit.HOURS
            )
                .setConstraints(constraints)
                .build();
            WorkManager.getInstance(context.getApplicationContext())
                .enqueueUniquePeriodicWork(WORK_NAME, ExistingPeriodicWorkPolicy.KEEP, req);
        } catch (Exception ignored) {
            // Never crash app startup
        }
    }

    private static final Pattern JSON_INT_CODE =
        Pattern.compile("\"versionCode\"\\s*:\\s*(\\d+)");
    private static final Pattern JSON_STR_NAME =
        Pattern.compile("\"versionName\"\\s*:\\s*\"([^\"]+)\"");
    private static final Pattern JSON_STR_NOTES =
        Pattern.compile("\"releaseNotes\"\\s*:\\s*\"((?:\\\\.|[^\"\\\\])*)\"");

    public static ParsedRelease parseRemoteVersionJson(String rawJson) {
        if (rawJson == null || rawJson.trim().isEmpty()) return null;
        try {
            Matcher mCode = JSON_INT_CODE.matcher(rawJson);
            Matcher mName = JSON_STR_NAME.matcher(rawJson);
            if (!mCode.find() || !mName.find()) return null;
            int code = Integer.parseInt(mCode.group(1));
            String name = mName.group(1).trim();
            if (code <= 0 || name.isEmpty()) return null;
            String notes = "";
            Matcher mNotes = JSON_STR_NOTES.matcher(rawJson);
            if (mNotes.find()) {
                notes = mNotes.group(1).replace("\\n", "\n").replace("\\\"", "\"").trim();
            }
            return new ParsedRelease(code, name, notes);
        } catch (Exception ignored) {
            return null;
        }
    }

    @NonNull
    @Override
    public Result doWork() {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            return Result.success();
        }
        Context ctx = getApplicationContext();
        try {
            String raw = fetchManifest(VERSION_MANIFEST_URL);
            ParsedRelease remote = parseRemoteVersionJson(raw);
            if (remote == null) return Result.success();

            long installedCode = getInstalledVersionCode(ctx);
            SharedPreferences prefs = ctx.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
            int lastNotified = prefs.getInt(KEY_LAST_NOTIFIED_CODE, 0);

            if (remote.versionCode > installedCode && remote.versionCode > lastNotified) {
                postUpdateNotification(ctx, remote);
                prefs.edit().putInt(KEY_LAST_NOTIFIED_CODE, remote.versionCode).apply();
            }
            return Result.success();
        } catch (Exception ignored) {
            return Result.retry();
        }
    }

    private static long getInstalledVersionCode(Context ctx) {
        try {
            PackageInfo pi = ctx.getPackageManager().getPackageInfo(ctx.getPackageName(), 0);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
                return pi.getLongVersionCode();
            }
            return pi.versionCode;
        } catch (Exception ignored) {
            return BuildConfig.VERSION_CODE;
        }
    }

    private static String fetchManifest(String urlStr) throws Exception {
        HttpURLConnection conn = null;
        try {
            URL url = new URL(urlStr);
            conn = (HttpURLConnection) url.openConnection();
            conn.setConnectTimeout(8000);
            conn.setReadTimeout(8000);
            conn.setRequestMethod("GET");
            conn.setRequestProperty("User-Agent", "TradeSyncPG-Updater");
            if (conn.getResponseCode() != 200) return null;
            try (BufferedReader br = new BufferedReader(
                new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8)
            )) {
                StringBuilder sb = new StringBuilder();
                String line;
                while ((line = br.readLine()) != null) {
                    sb.append(line);
                }
                return sb.toString();
            }
        } finally {
            if (conn != null) conn.disconnect();
        }
    }

    private static void postUpdateNotification(Context ctx, ParsedRelease remote) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(ctx, Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
                return;
            }
        }
        NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm == null) return;

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel ch = new NotificationChannel(
                CHANNEL_ID,
                "Actualizaciones de TradeSync PG",
                NotificationManager.IMPORTANCE_DEFAULT
            );
            ch.setDescription("Avisos automáticos cuando hay una nueva versión disponible");
            nm.createNotificationChannel(ch);
        }

        Intent launch = new Intent(ctx, MainActivity.class);
        launch.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        int piFlags = PendingIntent.FLAG_UPDATE_CURRENT
            | (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M ? PendingIntent.FLAG_IMMUTABLE : 0);
        PendingIntent pi = PendingIntent.getActivity(ctx, 0, launch, piFlags);

        String body = remote.releaseNotes.isEmpty()
            ? "Abre TradeSync PG para ver las novedades e instalarla en 1 toque."
            : remote.releaseNotes;

        NotificationCompat.Builder builder = new NotificationCompat.Builder(ctx, CHANNEL_ID)
            .setSmallIcon(R.mipmap.ic_launcher)
            .setContentTitle("Nueva versión TradeSync PG v" + remote.versionName)
            .setContentText(body)
            .setStyle(new NotificationCompat.BigTextStyle().bigText(body))
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setAutoCancel(true)
            .setContentIntent(pi);

        nm.notify(NOTIFICATION_ID, builder.build());
    }
}
