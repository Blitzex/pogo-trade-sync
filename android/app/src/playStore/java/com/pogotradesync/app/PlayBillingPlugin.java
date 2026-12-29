package com.pogotradesync.app;

import android.app.Activity;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import com.android.billingclient.api.BillingClient;
import com.android.billingclient.api.BillingClientStateListener;
import com.android.billingclient.api.BillingFlowParams;
import com.android.billingclient.api.BillingResult;
import com.android.billingclient.api.ConsumeParams;
import com.android.billingclient.api.PendingPurchasesParams;
import com.android.billingclient.api.ProductDetails;
import com.android.billingclient.api.Purchase;
import com.android.billingclient.api.PurchasesUpdatedListener;
import com.android.billingclient.api.QueryProductDetailsParams;
import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Google Play Billing v7 plugin (scoped strictly to the playStore flavor)
 * for voluntary developer tip-jar consumable products (zero digital perks).
 */
@CapacitorPlugin(name = "PlayBilling")
public class PlayBillingPlugin extends Plugin implements PurchasesUpdatedListener {

    private BillingClient billingClient;
    private final Map<String, ProductDetails> cachedProducts = new ConcurrentHashMap<>();
    private PluginCall pendingPurchaseCall;
    private String pendingProductId;

    private synchronized void ensureConnected(Runnable onReady, Runnable onError) {
        if (billingClient != null && billingClient.isReady()) {
            onReady.run();
            return;
        }
        if (billingClient == null) {
            billingClient = BillingClient.newBuilder(getContext())
                .setListener(this)
                .enablePendingPurchases(
                    PendingPurchasesParams.newBuilder().enableOneTimeProducts().build()
                )
                .build();
        }
        billingClient.startConnection(new BillingClientStateListener() {
            @Override
            public void onBillingSetupFinished(@NonNull BillingResult result) {
                if (result.getResponseCode() == BillingClient.BillingResponseCode.OK) {
                    onReady.run();
                } else {
                    onError.run();
                }
            }

            @Override
            public void onBillingServiceDisconnected() {
                // Next call will automatically reconnect
            }
        });
    }

    @PluginMethod
    public void isAvailable(PluginCall call) {
        JSObject ret = new JSObject();
        ret.put("available", true);
        ret.put("channel", BuildConfig.DISTRIBUTION_CHANNEL);
        call.resolve(ret);
    }

    @PluginMethod
    public void queryProducts(PluginCall call) {
        JSArray idsArr = call.getArray("productIds");
        List<QueryProductDetailsParams.Product> productList = new ArrayList<>();
        if (idsArr != null) {
            for (int i = 0; i < idsArr.length(); i++) {
                String id = idsArr.optString(i, "").trim();
                if (!id.isEmpty()) {
                    productList.add(
                        QueryProductDetailsParams.Product.newBuilder()
                            .setProductId(id)
                            .setProductType(BillingClient.ProductType.INAPP)
                            .build()
                    );
                }
            }
        }
        if (productList.isEmpty()) {
            JSObject ret = new JSObject();
            ret.put("products", new JSArray());
            call.resolve(ret);
            return;
        }

        ensureConnected(
            () -> {
                QueryProductDetailsParams params = QueryProductDetailsParams.newBuilder()
                    .setProductList(productList)
                    .build();
                billingClient.queryProductDetailsAsync(params, (billingResult, detailsList) -> {
                    JSArray out = new JSArray();
                    if (billingResult.getResponseCode() == BillingClient.BillingResponseCode.OK && detailsList != null) {
                        for (ProductDetails pd : detailsList) {
                            cachedProducts.put(pd.getProductId(), pd);
                            JSObject item = new JSObject();
                            item.put("productId", pd.getProductId());
                            item.put("title", pd.getName());
                            item.put("description", pd.getDescription());
                            ProductDetails.OneTimePurchaseOfferDetails offer = pd.getOneTimePurchaseOfferDetails();
                            if (offer != null) {
                                item.put("formattedPrice", offer.getFormattedPrice());
                                item.put("priceCurrencyCode", offer.getPriceCurrencyCode());
                                item.put("priceAmountMicros", offer.getPriceAmountMicros());
                            }
                            out.put(item);
                        }
                    }
                    JSObject ret = new JSObject();
                    ret.put("products", out);
                    call.resolve(ret);
                });
            },
            () -> {
                JSObject ret = new JSObject();
                ret.put("products", new JSArray());
                call.resolve(ret);
            }
        );
    }

    @PluginMethod
    public void purchaseTip(PluginCall call) {
        String productId = call.getString("productId", "").trim();
        if (productId.isEmpty()) {
            call.reject("Missing productId");
            return;
        }
        Activity activity = getActivity();
        if (activity == null) {
            call.reject("Activity unavailable");
            return;
        }

        ensureConnected(
            () -> {
                ProductDetails cached = cachedProducts.get(productId);
                if (cached != null) {
                    launchFlow(activity, cached, call);
                    return;
                }
                QueryProductDetailsParams params = QueryProductDetailsParams.newBuilder()
                    .setProductList(
                        Collections.singletonList(
                            QueryProductDetailsParams.Product.newBuilder()
                                .setProductId(productId)
                                .setProductType(BillingClient.ProductType.INAPP)
                                .build()
                        )
                    )
                    .build();
                billingClient.queryProductDetailsAsync(params, (res, list) -> {
                    if (res.getResponseCode() == BillingClient.BillingResponseCode.OK
                        && list != null
                        && !list.isEmpty()) {
                        ProductDetails pd = list.get(0);
                        cachedProducts.put(pd.getProductId(), pd);
                        launchFlow(activity, pd, call);
                    } else {
                        JSObject ret = new JSObject();
                        ret.put("ok", false);
                        ret.put("status", "product_unavailable");
                        call.resolve(ret);
                    }
                });
            },
            () -> {
                JSObject ret = new JSObject();
                ret.put("ok", false);
                ret.put("status", "billing_unavailable");
                call.resolve(ret);
            }
        );
    }

    private void launchFlow(Activity activity, ProductDetails pd, PluginCall call) {
        pendingPurchaseCall = call;
        pendingProductId = pd.getProductId();
        BillingFlowParams.ProductDetailsParams pdParams = BillingFlowParams.ProductDetailsParams.newBuilder()
            .setProductDetails(pd)
            .build();
        BillingFlowParams flowParams = BillingFlowParams.newBuilder()
            .setProductDetailsParamsList(Collections.singletonList(pdParams))
            .build();
        activity.runOnUiThread(() -> {
            BillingResult launchRes = billingClient.launchBillingFlow(activity, flowParams);
            if (launchRes.getResponseCode() != BillingClient.BillingResponseCode.OK) {
                PluginCall active = pendingPurchaseCall;
                pendingPurchaseCall = null;
                pendingProductId = null;
                if (active != null) {
                    JSObject ret = new JSObject();
                    ret.put("ok", false);
                    ret.put("status", "launch_failed");
                    active.resolve(ret);
                }
            }
        });
    }

    @Override
    public void onPurchasesUpdated(@NonNull BillingResult billingResult, @Nullable List<Purchase> purchases) {
        PluginCall active = pendingPurchaseCall;
        String targetProduct = pendingProductId;
        pendingPurchaseCall = null;
        pendingProductId = null;

        int code = billingResult.getResponseCode();
        if (code == BillingClient.BillingResponseCode.OK && purchases != null && !purchases.isEmpty()) {
            for (Purchase p : purchases) {
                if (p.getPurchaseState() == Purchase.PurchaseState.PURCHASED) {
                    ConsumeParams consumeParams = ConsumeParams.newBuilder()
                        .setPurchaseToken(p.getPurchaseToken())
                        .build();
                    billingClient.consumeAsync(consumeParams, (consumeRes, token) -> {
                        // Consumed so the user can voluntarily support again later if desired
                    });
                }
            }
            if (active != null) {
                JSObject ret = new JSObject();
                ret.put("ok", true);
                ret.put("status", "purchased");
                ret.put("productId", targetProduct != null ? targetProduct : "");
                active.resolve(ret);
            }
            return;
        }

        if (active != null) {
            JSObject ret = new JSObject();
            ret.put("ok", false);
            ret.put(
                "status",
                code == BillingClient.BillingResponseCode.USER_CANCELED ? "cancelled" : "error"
            );
            active.resolve(ret);
        }
    }

    @Override
    protected void handleOnDestroy() {
        if (billingClient != null) {
            try {
                billingClient.endConnection();
            } catch (Exception ignored) {}
            billingClient = null;
        }
        super.handleOnDestroy();
    }
}
