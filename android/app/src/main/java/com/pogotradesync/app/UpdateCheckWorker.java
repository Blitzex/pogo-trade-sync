package com.pogotradesync.app;

import android.Manifest;
import android.app.AlarmManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.SystemClock;
import androidx.annotation.NonNull;
import androidx.core.app.NotificationCompat;
import androidx.core.content.ContextCompat;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Privacy- and battery-friendly background update checker (sideload channel).
 * Uses a dual permission-free engine:
 *   1. Native Android JobScheduler (every 30 min, flex 10 min, NETWORK_TYPE_ANY)
 *   2. Inexact non-wakeup AlarmManager (ELAPSED_REALTIME — zero WAKE_LOCK / SCHEDULE_EXACT_ALARM / RECEIVE_BOOT_COMPLETED)
 * Checks both GitHub Releases API (zero CDN delay) and dist-apk/version.json (cache-busted),
 * and posts a high-importance notification once per new release even if the app hasn't been opened.
 */
public final class UpdateCheckWorker extends JobService {

    public static final int JOB_ID = 44019;
    public static final int ALARM_REQUEST_CODE = 44020;
    public static final String ACTION_CHECK_APP_UPDATE = "com.pogotradesync.app.ACTION_CHECK_APP_UPDATE";

    static final long CHECK_INTERVAL_MS = 30L * 60L * 1000L; // 30 minutes
    private static final long JOB_FLEX_MS = 10L * 60L * 1000L;
    private static final long MIN_NETWORK_GAP_MS = 10L * 60L * 1000L; // avoid duplicate back-to-back checks

    private static final String CHANNEL_ID = "tradesync_app_updates_v2";
    private static final int NOTIFICATION_ID = 44019;
    private static final String PREFS_NAME = "tradesync_bg_updater";
    private static final String KEY_LAST_NOTIFIED_CODE = "last_notified_version_code";
    private static final String KEY_LAST_NOTIFIED_NAME = "last_notified_version_name";
    private static final String KEY_LAST_CHECK_WALL_MS = "last_check_wall_ms";

    private static final String GITHUB_LATEST_RELEASE_URL =
        "https://api.github.com/repos/Blitzex/pogo-trade-sync/releases/latest";
    private static final String VERSION_MANIFEST_URL =
        "https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/version.json";

    private final ExecutorService executor = Executors.newSingleThreadExecutor();
    private volatile boolean cancelled = false;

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

    public static void ensureNotificationChannel(@NonNull Context context) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) return;
        try {
            NotificationManager nm =
                (NotificationManager) context.getApplicationContext().getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm == null) return;
            NotificationChannel ch = new NotificationChannel(
                CHANNEL_ID,
                "Actualizaciones de TradeSync PG",
                NotificationManager.IMPORTANCE_HIGH
            );
            ch.setDescription("Avisos automáticos cuando hay una nueva versión disponible");
            ch.enableVibration(true);
            nm.createNotificationChannel(ch);
        } catch (Exception ignored) {
            // Never crash startup
        }
    }

    public static void schedulePeriodicCheck(@NonNull Context context) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) return;
        Context appCtx = context.getApplicationContext();
        ensureNotificationChannel(appCtx);
        scheduleJob(appCtx);
        scheduleNextAlarm(appCtx, CHECK_INTERVAL_MS);
    }

    private static void scheduleJob(@NonNull Context appCtx) {
        try {
            JobScheduler scheduler = (JobScheduler) appCtx.getSystemService(Context.JOB_SCHEDULER_SERVICE);
            if (scheduler == null) return;

            // Keep existing job ONLY if it already matches our 30-min interval
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                JobInfo existing = scheduler.getPendingJob(JOB_ID);
                if (existing != null && existing.getIntervalMillis() == CHECK_INTERVAL_MS) {
                    return;
                }
            }

            ComponentName component = new ComponentName(appCtx, UpdateCheckWorker.class);
            JobInfo.Builder builder = new JobInfo.Builder(JOB_ID, component)
                .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
                .setPersisted(false);

            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                builder.setPeriodic(CHECK_INTERVAL_MS, JOB_FLEX_MS);
            } else {
                builder.setPeriodic(CHECK_INTERVAL_MS);
            }

            scheduler.schedule(builder.build());
        } catch (Exception ignored) {
            // Never crash app startup
        }
    }

    /**
     * Schedules a zero-permission non-wakeup inexact alarm (ELAPSED_REALTIME).
     * Never wakes a sleeping CPU, requires ZERO extra permissions, and fires promptly
     * the next time the user uses their phone after delayMs (even if the app is closed).
     */
    public static void scheduleNextAlarm(@NonNull Context context, long delayMs) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) return;
        try {
            Context appCtx = context.getApplicationContext();
            AlarmManager am = (AlarmManager) appCtx.getSystemService(Context.ALARM_SERVICE);
            if (am == null) return;

            Intent intent = new Intent(appCtx, UpdateAlarmReceiver.class);
            intent.setAction(ACTION_CHECK_APP_UPDATE);
            int flags = PendingIntent.FLAG_UPDATE_CURRENT
                | (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M ? PendingIntent.FLAG_IMMUTABLE : 0);
            PendingIntent pi = PendingIntent.getBroadcast(appCtx, ALARM_REQUEST_CODE, intent, flags);

            long triggerAt = SystemClock.elapsedRealtime() + Math.max(5L * 60L * 1000L, delayMs);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                am.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME, triggerAt, pi);
            } else {
                am.set(AlarmManager.ELAPSED_REALTIME, triggerAt, pi);
            }
        } catch (Exception ignored) {
            // Never crash on OEM alarm limits
        }
    }

    private static final Pattern JSON_INT_CODE =
        Pattern.compile("\"versionCode\"\\s*:\\s*(\\d+)");
    private static final Pattern JSON_STR_NAME =
        Pattern.compile("\"versionName\"\\s*:\\s*\"([^\"]+)\"");
    private static final Pattern JSON_STR_NOTES =
        Pattern.compile("\"releaseNotes\"\\s*:\\s*\"((?:\\\\.|[^\"\\\\])*)\"");
    private static final Pattern GH_TAG_NAME =
        Pattern.compile("\"tag_name\"\\s*:\\s*\"([^\"]+)\"");
    private static final Pattern GH_BODY =
        Pattern.compile("\"body\"\\s*:\\s*\"((?:\\\\.|[^\"\\\\])*)\"");

    public static ParsedRelease parseRemoteVersionJson(String rawJson) {
        if (rawJson == null || rawJson.trim().isEmpty()) return null;
        try {
            Matcher mCode = JSON_INT_CODE.matcher(rawJson);
            Matcher mName = JSON_STR_NAME.matcher(rawJson);
            if (!mCode.find() || !mName.find()) return null;
            int code = Integer.parseInt(mCode.group(1));
            String name = normalizeVersion(mName.group(1));
            if (code <= 0 || name.isEmpty()) return null;
            String notes = "";
            Matcher mNotes = JSON_STR_NOTES.matcher(rawJson);
            if (mNotes.find()) {
                notes = unescapeJson(mNotes.group(1)).trim();
            }
            return new ParsedRelease(code, name, notes);
        } catch (Exception ignored) {
            return null;
        }
    }

    public static ParsedRelease parseGithubReleaseJson(String rawJson) {
        if (rawJson == null || rawJson.trim().isEmpty()) return null;
        try {
            Matcher mTag = GH_TAG_NAME.matcher(rawJson);
            if (!mTag.find()) return null;
            String ver = normalizeVersion(mTag.group(1));
            if (ver.isEmpty()) return null;
            String body = "";
            Matcher mBody = GH_BODY.matcher(rawJson);
            if (mBody.find()) {
                body = summarizeFirstHighlight(unescapeJson(mBody.group(1)));
            }
            return new ParsedRelease(0, ver, body);
        } catch (Exception ignored) {
            return null;
        }
    }

    private static String unescapeJson(String s) {
        return s.replace("\\r\\n", "\n")
            .replace("\\n", "\n")
            .replace("\\\"", "\"")
            .replace("\\\\", "\\");
    }

    private static String summarizeFirstHighlight(String rawBody) {
        if (rawBody == null) return "";
        StringBuilder out = new StringBuilder();
        int lines = 0;
        for (String line : rawBody.split("\n")) {
            String clean = line.trim().replaceFirst("^[-*•]+\\s*", "").replace("**", "").replace("`", "");
            if (clean.isEmpty() || clean.startsWith("#")) continue;
            if (out.length() > 0) out.append(" · ");
            out.append(clean);
            lines++;
            if (lines >= 2 || out.length() >= 180) break;
        }
        return out.toString().trim();
    }

    public static String normalizeVersion(String raw) {
        if (raw == null) return "";
        return raw.trim().replaceFirst("^[vV]", "").trim();
    }

    /** Returns > 0 if versionA > versionB, 0 if equal, < 0 if versionA < versionB. */
    public static int compareSemver(String versionA, String versionB) {
        String[] a = normalizeVersion(versionA).split("[^0-9]+");
        String[] b = normalizeVersion(versionB).split("[^0-9]+");
        int len = Math.max(a.length, b.length);
        for (int i = 0; i < len; i++) {
            int va = (i < a.length && !a[i].isEmpty()) ? safeParseInt(a[i]) : 0;
            int vb = (i < b.length && !b[i].isEmpty()) ? safeParseInt(b[i]) : 0;
            if (va != vb) return Integer.compare(va, vb);
        }
        return 0;
    }

    private static int safeParseInt(String s) {
        try {
            return Integer.parseInt(s);
        } catch (Exception ignored) {
            return 0;
        }
    }

    public static boolean isRemoteNewer(
        ParsedRelease remote,
        long installedCode,
        String installedName
    ) {
        if (remote == null) return false;
        if (remote.versionCode > 0 && remote.versionCode > installedCode) return true;
        return compareSemver(remote.versionName, installedName) > 0;
    }

    /**
     * Synchronous check shared by both JobScheduler and UpdateAlarmReceiver.
     * Returns true if check completed cleanly (no retry needed).
     */
    public static boolean runBackgroundCheckSync(@NonNull Context context) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) return true;
        Context appCtx = context.getApplicationContext();
        SharedPreferences prefs = appCtx.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);

        long now = System.currentTimeMillis();
        long lastWall = prefs.getLong(KEY_LAST_CHECK_WALL_MS, 0L);
        if (now - lastWall < MIN_NETWORK_GAP_MS) {
            return true; // Already checked within the last 10 minutes
        }

        ParsedRelease best = null;
        boolean anySuccess = false;

        // 1. Primary: GitHub Releases API (zero CDN lag — reflects new releases immediately)
        try {
            String ghRaw = fetchUrl(GITHUB_LATEST_RELEASE_URL, "application/vnd.github+json");
            ParsedRelease ghRel = parseGithubReleaseJson(ghRaw);
            if (ghRel != null) {
                best = ghRel;
                anySuccess = true;
            }
        } catch (Exception ignored) {
            // Fall through to version.json
        }

        // 2. Secondary / enrichment: dist-apk/version.json with cache-buster (carries exact versionCode + summary)
        try {
            String manifestRaw = fetchUrl(VERSION_MANIFEST_URL + "?t=" + now, "application/json");
            ParsedRelease manRel = parseRemoteVersionJson(manifestRaw);
            if (manRel != null) {
                anySuccess = true;
                if (best == null || compareSemver(manRel.versionName, best.versionName) >= 0) {
                    best = manRel;
                }
            }
        } catch (Exception ignored) {
            // Keep GitHub result if available
        }

        if (!anySuccess) {
            return false;
        }

        prefs.edit().putLong(KEY_LAST_CHECK_WALL_MS, now).apply();

        if (best != null) {
            long installedCode = getInstalledVersionCode(appCtx);
            String installedName = getInstalledVersionName(appCtx);
            int lastNotifiedCode = prefs.getInt(KEY_LAST_NOTIFIED_CODE, 0);
            String lastNotifiedName = prefs.getString(KEY_LAST_NOTIFIED_NAME, "");

            boolean newerThanInstalled = isRemoteNewer(best, installedCode, installedName);
            boolean alreadyNotified =
                (best.versionCode > 0 && best.versionCode <= lastNotifiedCode)
                    || (!lastNotifiedName.isEmpty() && compareSemver(best.versionName, lastNotifiedName) <= 0);

            if (newerThanInstalled && !alreadyNotified) {
                if (postUpdateNotification(appCtx, best)) {
                    SharedPreferences.Editor ed = prefs.edit();
                    if (best.versionCode > 0) ed.putInt(KEY_LAST_NOTIFIED_CODE, best.versionCode);
                    ed.putString(KEY_LAST_NOTIFIED_NAME, best.versionName);
                    ed.apply();
                }
            }
        }
        return true;
    }

    @Override
    public boolean onStartJob(JobParameters params) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) {
            return false;
        }
        cancelled = false;
        final Context ctx = getApplicationContext();
        executor.execute(() -> {
            boolean needsReschedule = false;
            try {
                if (!cancelled) {
                    boolean ok = runBackgroundCheckSync(ctx);
                    needsReschedule = !ok;
                    scheduleNextAlarm(ctx, CHECK_INTERVAL_MS);
                }
            } catch (Exception ignored) {
                needsReschedule = true;
            } finally {
                jobFinished(params, needsReschedule);
            }
        });
        return true;
    }

    @Override
    public boolean onStopJob(JobParameters params) {
        cancelled = true;
        return true;
    }

    @Override
    public void onDestroy() {
        cancelled = true;
        executor.shutdownNow();
        super.onDestroy();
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

    private static String getInstalledVersionName(Context ctx) {
        try {
            PackageInfo pi = ctx.getPackageManager().getPackageInfo(ctx.getPackageName(), 0);
            return pi.versionName != null ? pi.versionName : BuildConfig.VERSION_NAME;
        } catch (Exception ignored) {
            return BuildConfig.VERSION_NAME;
        }
    }

    private static String fetchUrl(String urlStr, String acceptHeader) throws Exception {
        HttpURLConnection conn = null;
        try {
            URL url = new URL(urlStr);
            conn = (HttpURLConnection) url.openConnection();
            conn.setConnectTimeout(8000);
            conn.setReadTimeout(8000);
            conn.setUseCaches(false);
            conn.setRequestMethod("GET");
            conn.setRequestProperty("User-Agent", "TradeSyncPG-Updater");
            conn.setRequestProperty("Accept", acceptHeader);
            conn.setRequestProperty("Cache-Control", "no-cache");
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

    private static boolean postUpdateNotification(Context ctx, ParsedRelease remote) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(ctx, Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
                return false;
            }
        }
        NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm == null) return false;

        ensureNotificationChannel(ctx);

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
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setDefaults(NotificationCompat.DEFAULT_ALL)
            .setAutoCancel(true)
            .setContentIntent(pi);

        nm.notify(NOTIFICATION_ID, builder.build());
        return true;
    }
}
