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
import android.os.PowerManager;
import android.os.SystemClock;
import androidx.annotation.NonNull;
import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;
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
 * Uses a dual zero-extra-permission engine:
 *   1. Native Android JobScheduler (every 15 min, flex 5 min, NETWORK_TYPE_ANY)
 *   2. Inexact wakeup AlarmManager (ELAPSED_REALTIME_WAKEUP + setAndAllowWhileIdle every 20 min —
 *      requires ZERO WAKE_LOCK / SCHEDULE_EXACT_ALARM / RECEIVE_BOOT_COMPLETED permissions).
 * Queries dist-apk/version.json FIRST (fast CDN, zero GitHub API CGNAT rate limits, fits well
 * within BroadcastReceiver.goAsync()'s 10-second timeout) with GitHub Releases API as fallback.
 */
public final class UpdateCheckWorker extends JobService {

    public static final int JOB_ID = 44019;
    public static final int ALARM_REQUEST_CODE = 44020;
    public static final String ACTION_CHECK_APP_UPDATE = "com.pogotradesync.app.ACTION_CHECK_APP_UPDATE";

    static final long JOB_INTERVAL_MS = 15L * 60L * 1000L; // 15 minutes (Android minimum)
    static final long CHECK_INTERVAL_MS = 20L * 60L * 1000L; // 20 minutes alarm cadence
    private static final long JOB_FLEX_MS = 5L * 60L * 1000L;
    private static final long MIN_NETWORK_GAP_MS = 8L * 60L * 1000L; // avoid duplicate back-to-back checks

    private static final String CHANNEL_ID = "tradesync_app_updates_v2";
    private static final int NOTIFICATION_ID = 44019;
    private static final String PREFS_NAME = "tradesync_bg_updater";
    private static final String KEY_LAST_NOTIFIED_CODE = "last_notified_version_code";
    private static final String KEY_LAST_NOTIFIED_NAME = "last_notified_version_name";
    private static final String KEY_LAST_CHECK_WALL_MS = "last_check_wall_ms";
    private static final String KEY_LAST_CHECK_SOURCE = "last_check_source";
    private static final String KEY_LAST_CHECK_RESULT = "last_check_result";
    private static final String KEY_LAST_REMOTE_VERSION = "last_remote_version";
    private static final String KEY_CHECK_COUNT = "bg_check_count";

    private static final String VERSION_MANIFEST_URL =
        "https://raw.githubusercontent.com/Blitzex/pogo-trade-sync/main/dist-apk/version.json";
    private static final String GITHUB_LATEST_RELEASE_URL =
        "https://api.github.com/repos/Blitzex/pogo-trade-sync/releases/latest";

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

    public static final class Diagnostics {
        public final boolean notificationsGranted;
        public final boolean updateChannelEnabled;
        public final boolean ignoringBatteryOptimizations;
        public final boolean jobScheduled;
        public final long lastCheckAtMs;
        public final String lastCheckSource;
        public final String lastCheckResult;
        public final String lastRemoteVersion;
        public final int checkCount;

        public Diagnostics(
            boolean notificationsGranted,
            boolean updateChannelEnabled,
            boolean ignoringBatteryOptimizations,
            boolean jobScheduled,
            long lastCheckAtMs,
            String lastCheckSource,
            String lastCheckResult,
            String lastRemoteVersion,
            int checkCount
        ) {
            this.notificationsGranted = notificationsGranted;
            this.updateChannelEnabled = updateChannelEnabled;
            this.ignoringBatteryOptimizations = ignoringBatteryOptimizations;
            this.jobScheduled = jobScheduled;
            this.lastCheckAtMs = lastCheckAtMs;
            this.lastCheckSource = lastCheckSource;
            this.lastCheckResult = lastCheckResult;
            this.lastRemoteVersion = lastRemoteVersion;
            this.checkCount = checkCount;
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

    public static void scheduleJob(@NonNull Context appCtx) {
        try {
            JobScheduler scheduler = (JobScheduler) appCtx.getSystemService(Context.JOB_SCHEDULER_SERVICE);
            if (scheduler == null) return;

            // Keep existing job ONLY if it already matches our 15-min interval
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                JobInfo existing = scheduler.getPendingJob(JOB_ID);
                if (existing != null && existing.getIntervalMillis() == JOB_INTERVAL_MS) {
                    return;
                }
            }

            ComponentName component = new ComponentName(appCtx, UpdateCheckWorker.class);
            JobInfo.Builder builder = new JobInfo.Builder(JOB_ID, component)
                .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
                .setPersisted(false);

            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                builder.setPeriodic(JOB_INTERVAL_MS, JOB_FLEX_MS);
            } else {
                builder.setPeriodic(JOB_INTERVAL_MS);
            }

            scheduler.schedule(builder.build());
        } catch (Exception ignored) {
            // Never crash app startup
        }
    }

    /**
     * Schedules a zero-permission wakeup inexact alarm (ELAPSED_REALTIME_WAKEUP).
     * Requires ZERO WAKE_LOCK, SCHEDULE_EXACT_ALARM, or RECEIVE_BOOT_COMPLETED permissions,
     * and wakes the app briefly even when the screen is off / Doze is active.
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
                am.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, triggerAt, pi);
            } else {
                am.set(AlarmManager.ELAPSED_REALTIME_WAKEUP, triggerAt, pi);
            }
        } catch (Exception ignored) {
            // Never crash on OEM alarm limits
        }
    }

    public static Diagnostics getDiagnostics(@NonNull Context context) {
        Context appCtx = context.getApplicationContext();
        ensureNotificationChannel(appCtx);

        boolean permGranted = true;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            permGranted = ContextCompat.checkSelfPermission(appCtx, Manifest.permission.POST_NOTIFICATIONS)
                == PackageManager.PERMISSION_GRANTED;
        }
        boolean osEnabled = NotificationManagerCompat.from(appCtx).areNotificationsEnabled();
        boolean notificationsOk = permGranted && osEnabled;

        boolean channelOk = true;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            try {
                NotificationManager nm = (NotificationManager) appCtx.getSystemService(Context.NOTIFICATION_SERVICE);
                if (nm != null) {
                    NotificationChannel ch = nm.getNotificationChannel(CHANNEL_ID);
                    if (ch != null) {
                        channelOk = ch.getImportance() != NotificationManager.IMPORTANCE_NONE;
                    }
                }
            } catch (Exception ignored) {}
        }

        boolean ignoringBattery = true;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            try {
                PowerManager pm = (PowerManager) appCtx.getSystemService(Context.POWER_SERVICE);
                if (pm != null) {
                    ignoringBattery = pm.isIgnoringBatteryOptimizations(appCtx.getPackageName());
                }
            } catch (Exception ignored) {}
        }

        boolean jobScheduled = false;
        try {
            JobScheduler scheduler = (JobScheduler) appCtx.getSystemService(Context.JOB_SCHEDULER_SERVICE);
            if (scheduler != null && Build.VERSION.SDK_INT >= Build.VERSION_CODES.N) {
                jobScheduled = scheduler.getPendingJob(JOB_ID) != null;
            }
        } catch (Exception ignored) {}

        SharedPreferences prefs = appCtx.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        return new Diagnostics(
            notificationsOk,
            channelOk,
            ignoringBattery,
            jobScheduled,
            prefs.getLong(KEY_LAST_CHECK_WALL_MS, 0L),
            prefs.getString(KEY_LAST_CHECK_SOURCE, ""),
            prefs.getString(KEY_LAST_CHECK_RESULT, "pending"),
            prefs.getString(KEY_LAST_REMOTE_VERSION, ""),
            prefs.getInt(KEY_CHECK_COUNT, 0)
        );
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

    public static boolean runBackgroundCheckSync(@NonNull Context context) {
        return runBackgroundCheckSync(context, "job", false);
    }

    /**
     * Synchronous check shared by JobScheduler, UpdateAlarmReceiver, and manual diagnostics.
     * Queries raw.githubusercontent.com version.json FIRST (zero API rate-limit, ~200ms) and only
     * hits api.github.com if version.json failed or didn't show a newer build yet.
     */
    public static boolean runBackgroundCheckSync(
        @NonNull Context context,
        @NonNull String source,
        boolean ignoreThrottle
    ) {
        if (!BuildConfig.ENABLE_SIDELOAD_UPDATER) return true;
        Context appCtx = context.getApplicationContext();
        SharedPreferences prefs = appCtx.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);

        long now = System.currentTimeMillis();
        long lastWall = prefs.getLong(KEY_LAST_CHECK_WALL_MS, 0L);
        if (!ignoreThrottle && now - lastWall < MIN_NETWORK_GAP_MS) {
            return true; // Already checked within the last 8 minutes
        }

        long installedCode = getInstalledVersionCode(appCtx);
        String installedName = getInstalledVersionName(appCtx);

        ParsedRelease best = null;
        boolean anySuccess = false;

        // 1. Primary: dist-apk/version.json with cache-buster (fast CDN, exact versionCode, zero CGNAT 403 rate limits)
        try {
            String manifestRaw = fetchUrl(VERSION_MANIFEST_URL + "?t=" + now, "application/json");
            ParsedRelease manRel = parseRemoteVersionJson(manifestRaw);
            if (manRel != null) {
                best = manRel;
                anySuccess = true;
            }
        } catch (Exception ignored) {
            // Fall through to GitHub Releases API
        }

        // 2. Fallback / fresh-release check: only hit GitHub Releases API if version.json failed OR
        //    hasn't reflected a newer version yet (avoids double latency inside goAsync's 10s limit).
        boolean alreadyDetectedNewer = best != null && isRemoteNewer(best, installedCode, installedName);
        if (!alreadyDetectedNewer) {
            try {
                String ghRaw = fetchUrl(GITHUB_LATEST_RELEASE_URL, "application/vnd.github+json");
                ParsedRelease ghRel = parseGithubReleaseJson(ghRaw);
                if (ghRel != null) {
                    anySuccess = true;
                    if (best == null || compareSemver(ghRel.versionName, best.versionName) > 0) {
                        best = ghRel;
                    }
                }
            } catch (Exception ignored) {
                // Keep version.json result if available
            }
        }

        int nextCount = prefs.getInt(KEY_CHECK_COUNT, 0) + 1;
        if (!anySuccess) {
            prefs.edit()
                .putString(KEY_LAST_CHECK_SOURCE, source)
                .putString(KEY_LAST_CHECK_RESULT, "no_network")
                .putInt(KEY_CHECK_COUNT, nextCount)
                .apply();
            return false;
        }

        String resultCode = "up_to_date";
        String remoteVer = best != null ? best.versionName : "";

        if (best != null) {
            int lastNotifiedCode = prefs.getInt(KEY_LAST_NOTIFIED_CODE, 0);
            String lastNotifiedName = prefs.getString(KEY_LAST_NOTIFIED_NAME, "");

            boolean newerThanInstalled = isRemoteNewer(best, installedCode, installedName);
            boolean alreadyNotified =
                !ignoreThrottle
                    && ((best.versionCode > 0 && best.versionCode <= lastNotifiedCode)
                        || (!lastNotifiedName.isEmpty() && compareSemver(best.versionName, lastNotifiedName) <= 0));

            if (newerThanInstalled) {
                if (alreadyNotified) {
                    resultCode = "already_notified";
                } else {
                    String notifyStatus = postUpdateNotification(appCtx, best);
                    resultCode = notifyStatus;
                    if ("notified".equals(notifyStatus)) {
                        SharedPreferences.Editor ed = prefs.edit();
                        if (best.versionCode > 0) ed.putInt(KEY_LAST_NOTIFIED_CODE, best.versionCode);
                        ed.putString(KEY_LAST_NOTIFIED_NAME, best.versionName);
                        ed.apply();
                    }
                }
            }
        }

        prefs.edit()
            .putLong(KEY_LAST_CHECK_WALL_MS, now)
            .putString(KEY_LAST_CHECK_SOURCE, source)
            .putString(KEY_LAST_CHECK_RESULT, resultCode)
            .putString(KEY_LAST_REMOTE_VERSION, remoteVer)
            .putInt(KEY_CHECK_COUNT, nextCount)
            .apply();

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
                    boolean ok = runBackgroundCheckSync(ctx, "job", false);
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
            conn.setConnectTimeout(4500);
            conn.setReadTimeout(4500);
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

    private static String postUpdateNotification(Context ctx, ParsedRelease remote) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(ctx, Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
                return "no_permission";
            }
        }
        if (!NotificationManagerCompat.from(ctx).areNotificationsEnabled()) {
            return "no_permission";
        }

        NotificationManager nm = (NotificationManager) ctx.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm == null) return "no_permission";

        ensureNotificationChannel(ctx);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel ch = nm.getNotificationChannel(CHANNEL_ID);
            if (ch != null && ch.getImportance() == NotificationManager.IMPORTANCE_NONE) {
                return "channel_muted";
            }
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
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setDefaults(NotificationCompat.DEFAULT_ALL)
            .setAutoCancel(true)
            .setContentIntent(pi);

        nm.notify(NOTIFICATION_ID, builder.build());
        return "notified";
    }
}
