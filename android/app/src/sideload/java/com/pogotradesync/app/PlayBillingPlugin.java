package com.pogotradesync.app;

import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/**
 * Lightweight no-op stub for the sideload flavor so Play Billing stays strictly isolated
 * to Google Play builds without adding BillingClient to direct APKs.
 */
@CapacitorPlugin(name = "PlayBilling")
public class PlayBillingPlugin extends Plugin {

    @PluginMethod
    public void isAvailable(PluginCall call) {
        JSObject ret = new JSObject();
        ret.put("available", false);
        ret.put("channel", BuildConfig.DISTRIBUTION_CHANNEL);
        call.resolve(ret);
    }

    @PluginMethod
    public void queryProducts(PluginCall call) {
        JSObject ret = new JSObject();
        ret.put("products", new JSArray());
        call.resolve(ret);
    }

    @PluginMethod
    public void purchaseTip(PluginCall call) {
        JSObject ret = new JSObject();
        ret.put("ok", false);
        ret.put("status", "not_play_store");
        call.resolve(ret);
    }
}
