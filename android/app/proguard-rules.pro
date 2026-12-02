# ProGuard / R8 rules for TradeSync PG (ready for Play Store .aab release builds)
-keep class com.pogotradesync.app.** { *; }
-keep class com.getcapacitor.** { *; }
-keepclassmembers class * extends com.getcapacitor.Plugin {
    @com.getcapacitor.PluginMethod <methods>;
}
-keep class com.google.mlkit.vision.text.** { *; }
-dontwarn com.google.mlkit.**
