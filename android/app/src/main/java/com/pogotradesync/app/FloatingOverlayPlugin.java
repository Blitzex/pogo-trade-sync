package com.pogotradesync.app;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.media.projection.MediaProjectionManager;
import android.net.Uri;
import android.os.Build;
import android.provider.Settings;
import android.util.Base64;
import androidx.activity.result.ActivityResult;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.ActivityCallback;
import com.getcapacitor.annotation.CapacitorPlugin;

@CapacitorPlugin(name = "FloatingOverlay")
public class FloatingOverlayPlugin extends Plugin {

    @PluginMethod
    public void getStatus(PluginCall call) {
        boolean canDraw = Build.VERSION.SDK_INT < Build.VERSION_CODES.M
            || Settings.canDrawOverlays(getContext());

        JSObject res = new JSObject();
        res.put("running", FloatingOverlayService.isRunning);
        res.put("hasOverlayPermission", canDraw);
        res.put("hasScreenScanPermission", FloatingOverlayService.hasProjection);
        call.resolve(res);
    }

    @PluginMethod
    public void requestOverlayPermission(PluginCall call) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(getContext())) {
            Intent intent = new Intent(
                Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                Uri.parse("package:" + getContext().getPackageName())
            );
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            getContext().startActivity(intent);
            JSObject res = new JSObject();
            res.put("granted", false);
            call.resolve(res);
            return;
        }
        JSObject res = new JSObject();
        res.put("granted", true);
        call.resolve(res);
    }

    @PluginMethod
    public void startOverlay(PluginCall call) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(getContext())) {
            Intent intent = new Intent(
                Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                Uri.parse("package:" + getContext().getPackageName())
            );
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            getContext().startActivity(intent);

            JSObject res = new JSObject();
            res.put("running", false);
            res.put("permissionRequired", true);
            res.put("message", "Activa 'Mostrar sobre otras aplicaciones' para PoGO Trade Sync y vuelve a pulsar Activar.");
            call.resolve(res);
            return;
        }

        Intent svc = new Intent(getContext(), FloatingOverlayService.class);
        svc.setAction(FloatingOverlayService.ACTION_START);
        putConfigExtras(svc, call);

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            getContext().startForegroundService(svc);
        } else {
            getContext().startService(svc);
        }

        JSObject res = new JSObject();
        res.put("running", true);
        call.resolve(res);
    }

    @PluginMethod
    public void stopOverlay(PluginCall call) {
        if (FloatingOverlayService.isRunning) {
            try {
                Intent svc = new Intent(getContext(), FloatingOverlayService.class);
                svc.setAction(FloatingOverlayService.ACTION_STOP);
                getContext().startService(svc);
            } catch (Exception ignored) {}
        }

        JSObject res = new JSObject();
        res.put("running", false);
        call.resolve(res);
    }

    @PluginMethod
    public void updateConfig(PluginCall call) {
        if (FloatingOverlayService.isRunning) {
            Intent svc = new Intent(getContext(), FloatingOverlayService.class);
            svc.setAction(FloatingOverlayService.ACTION_UPDATE_CONFIG);
            putConfigExtras(svc, call);
            getContext().startService(svc);
        }
        call.resolve();
    }

    @PluginMethod
    public void syncOverlayQuickData(PluginCall call) {
        Context ctx = getContext();
        android.content.SharedPreferences.Editor ed = ctx
            .getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE)
            .edit();
        if (call.hasOption("searchCode")) {
            ed.putString("quick_search_code", call.getString("searchCode", ""));
        }
        if (call.hasOption("cleanerCode")) {
            ed.putString("quick_cleaner_code", call.getString("cleanerCode", ""));
        }
        if (call.hasOption("postcardOverridesJson")) {
            ed.putString(
                PostcardVivillonResolver.KEY_POSTCARD_OVERRIDES,
                call.getString("postcardOverridesJson", "{}")
            );
        }
        if (call.hasOption("telemetryOptOut")) {
            Boolean optOut = call.getBoolean("telemetryOptOut", false);
            TelemetryLogger.setOptOut(ctx, optOut != null && optOut);
        }
        ed.apply();

        if (call.hasOption("top5Json")) {
            OverlayTop5Store.syncFromJson(ctx, call.getString("top5Json", ""));
        }
        call.resolve();
    }

    @PluginMethod
    public void getTelemetryQueue(PluginCall call) {
        java.util.List<String> lines = TelemetryLogger.readAll(getContext());
        com.getcapacitor.JSArray arr = new com.getcapacitor.JSArray();
        for (String line : lines) {
            arr.put(line);
        }
        JSObject res = new JSObject();
        res.put("entries", arr);
        res.put("count", lines.size());
        call.resolve(res);
    }

    @PluginMethod
    public void clearTelemetryQueue(PluginCall call) {
        TelemetryLogger.clear(getContext());
        call.resolve();
    }

    @PluginMethod
    public void consumePendingDeepLink(PluginCall call) {
        android.content.SharedPreferences sp = getContext()
            .getSharedPreferences(TelemetryLogger.PREFS_NAME, Context.MODE_PRIVATE);
        String section = sp.getString("pending_deep_link", "");
        if (section != null && !section.isEmpty()) {
            sp.edit().remove("pending_deep_link").apply();
        }
        JSObject res = new JSObject();
        res.put("section", section != null ? section : "");
        call.resolve(res);
    }

    @PluginMethod
    public void requestScreenScanPermission(PluginCall call) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(getContext())) {
            JSObject res = new JSObject();
            res.put("granted", false);
            res.put("message", "Activa primero el botón flotante (permiso sobre otras aplicaciones).");
            call.resolve(res);
            return;
        }

        MediaProjectionManager mpm = (MediaProjectionManager)
            getContext().getSystemService(Context.MEDIA_PROJECTION_SERVICE);
        Intent captureIntent = mpm.createScreenCaptureIntent();
        startActivityForResult(call, captureIntent, "onScreenCaptureResult");
    }

    @ActivityCallback
    private void onScreenCaptureResult(PluginCall call, ActivityResult result) {
        if (call == null) return;
        if (result.getResultCode() == Activity.RESULT_OK && result.getData() != null) {
            Intent svc = new Intent(getContext(), FloatingOverlayService.class);
            svc.setAction(FloatingOverlayService.ACTION_SET_PROJECTION);
            svc.putExtra("resultCode", result.getResultCode());
            svc.putExtra("resultData", result.getData());
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                getContext().startForegroundService(svc);
            } else {
                getContext().startService(svc);
            }
            JSObject res = new JSObject();
            res.put("granted", true);
            res.put("message", "Escaneo automático de valoración activado.");
            call.resolve(res);
        } else {
            JSObject res = new JSObject();
            res.put("granted", false);
            res.put("message", "Permiso de escaneo cancelado. Puedes seguir usando el modo manual flotante.");
            call.resolve(res);
        }
    }

    @PluginMethod
    public void recognizeFriendshipImage(PluginCall call) {
        String base64 = call.getString("base64", "");
        if (base64 == null || base64.isEmpty()) {
            JSObject empty = new JSObject();
            empty.put("found", false);
            call.resolve(empty);
            return;
        }
        try {
            int commaIdx = base64.indexOf(',');
            String pure = commaIdx >= 0 ? base64.substring(commaIdx + 1) : base64;
            byte[] bytes = Base64.decode(pure, Base64.DEFAULT);
            Bitmap bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.length);
            if (bmp == null) {
                JSObject empty = new JSObject();
                empty.put("found", false);
                call.resolve(empty);
                return;
            }
            FriendshipOcrParser.scanBitmap(bmp, parsed -> {
                try {
                    if (!bmp.isRecycled()) bmp.recycle();
                } catch (Exception ignored) {}
                JSObject out = new JSObject();
                out.put("found", parsed.found);
                out.put("trainerName", parsed.trainerName);
                out.put("targetTier", parsed.targetTier);
                out.put("pointsRemaining", parsed.pointsRemaining);
                out.put("isLuckyFriend", parsed.isLuckyFriend);
                out.put("rawText", parsed.rawText);
                call.resolve(out);
            });
        } catch (Exception e) {
            JSObject empty = new JSObject();
            empty.put("found", false);
            call.resolve(empty);
        }
    }

    @PluginMethod
    public void consumePendingFriendshipScans(PluginCall call) {
        String scansJson = FriendshipOcrParser.consumePendingScansJson(getContext());
        JSObject res = new JSObject();
        res.put("scansJson", scansJson);
        call.resolve(res);
    }

    @PluginMethod
    public void consumePendingPostcardScans(PluginCall call) {
        String scansJson = PostcardVivillonResolver.consumePendingPostcardScansJson(getContext());
        JSObject res = new JSObject();
        res.put("scansJson", scansJson);
        call.resolve(res);
    }

    @PluginMethod
    public void recognizePostcardImage(PluginCall call) {
        String base64 = call.getString("base64", "");
        if (base64 == null || base64.isEmpty()) {
            JSObject empty = new JSObject();
            empty.put("found", false);
            call.resolve(empty);
            return;
        }
        try {
            int commaIdx = base64.indexOf(',');
            String pure = commaIdx >= 0 ? base64.substring(commaIdx + 1) : base64;
            byte[] bytes = Base64.decode(pure, Base64.DEFAULT);
            Bitmap bmp = BitmapFactory.decodeByteArray(bytes, 0, bytes.length);
            if (bmp == null) {
                JSObject empty = new JSObject();
                empty.put("found", false);
                call.resolve(empty);
                return;
            }
            PostcardVivillonResolver.scanBitmap(getContext(), bmp, parsed -> {
                try {
                    if (!bmp.isRecycled()) bmp.recycle();
                } catch (Exception ignored) {}
                JSObject out = new JSObject();
                out.put("found", parsed.found);
                out.put("locationText", parsed.locationText);
                out.put("senderName", parsed.senderName);
                out.put("rawText", parsed.rawText);
                call.resolve(out);
            });
        } catch (Exception e) {
            JSObject empty = new JSObject();
            empty.put("found", false);
            call.resolve(empty);
        }
    }

    private void putConfigExtras(Intent svc, PluginCall call) {
        svc.putExtra("ivStyle", call.getString("ivStyle", "superscript"));
        svc.putExtra("tickSymbol", call.getString("tickSymbol", "✓"));
        svc.putExtra("level40Threshold", call.getInt("level40Threshold", 40));
        svc.putExtra("level50Threshold", call.getInt("level50Threshold", 50));
        svc.putExtra("maxLength", call.getInt("maxLength", 12));
        svc.putExtra("defaultSpecies", call.getString("defaultSpecies", ""));
        svc.putExtra("team", call.getString("team", "mystic"));
        if (call.hasOption("initialTab")) {
            svc.putExtra("initialTab", call.getString("initialTab", "iv"));
        }
        if (call.hasOption("defaultHeightM")) {
            Double h = call.getDouble("defaultHeightM");
            if (h != null) svc.putExtra("defaultHeightM", h.doubleValue());
        }
        if (call.hasOption("defaultWeightKg")) {
            Double w = call.getDouble("defaultWeightKg");
            if (w != null) svc.putExtra("defaultWeightKg", w.doubleValue());
        }
        if (call.hasOption("defaultIsXxl")) {
            Boolean xxl = call.getBoolean("defaultIsXxl");
            if (xxl != null) svc.putExtra("defaultIsXxl", xxl.booleanValue());
        }
    }
}
