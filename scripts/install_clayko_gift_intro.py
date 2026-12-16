from pathlib import Path

UP = Path("upstream/ARMSX2/platforms/android/app/src")
JAVA = UP / "main/java/com/armsx2"
RES = UP / "main/res"

def replace_once(path: Path, old: str, new: str, label: str):
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one match in {path}, found {count}")
    path.write_text(source.replace(old, new, 1), encoding="utf-8")
    print(f"Applied: {label}")

# Keep the stock intro video/audio, but guarantee that the greeting remains visible
# for a full ten seconds even if the video finishes or fails early.
boot = JAVA / "BootSplashActivity.kt"
replace_once(
    boot,
    "    private var playingCustom = false\n",
    "    private var playingCustom = false\n    private var splashStartedAtMs = 0L\n",
    "track the ten-second gift intro duration",
)
replace_once(
    boot,
    "        rootView = findViewById(R.id.boot_splash_root)\n",
    "        rootView = findViewById(R.id.boot_splash_root)\n        splashStartedAtMs = android.os.SystemClock.elapsedRealtime()\n",
    "start the ten-second gift intro clock",
)
replace_once(
    boot,
    "    private fun launchMainAndFinish() {\n        if (launchedMain) return\n",
    """    private fun launchMainAndFinish() {
        // Do not let a short/failed video cut the personal dedication short.
        if (!preview && splashStartedAtMs > 0L) {
            val remaining = GIFT_INTRO_MS - (android.os.SystemClock.elapsedRealtime() - splashStartedAtMs)
            if (remaining > 0L) {
                rootView?.removeCallbacks(timeoutRunnable)
                rootView?.postDelayed(timeoutRunnable, remaining)
                return
            }
        }
        if (launchedMain) return
""",
    "hold the gift dedication for ten seconds",
)
replace_once(
    boot,
    "        const val HARD_TIMEOUT_MS = 6000L\n",
    "        const val HARD_TIMEOUT_MS = 10_000L\n        const val GIFT_INTRO_MS = 10_000L\n",
    "set splash timeout to ten seconds",
)

# Premium glass panel behind the dedication.
panel = RES / "drawable/clayko_gift_panel.xml"
panel.parent.mkdir(parents=True, exist_ok=True)
panel.write_text("""<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <corners android:radius="26dp"/>
            <gradient android:angle="0" android:startColor="#EE17182F" android:centerColor="#E51A2440" android:endColor="#EE32152F"/>
            <stroke android:width="1dp" android:color="#99FF69B4"/>
        </shape>
    </item>
    <item android:left="1dp" android:top="1dp" android:right="1dp" android:bottom="1dp">
        <shape android:shape="rectangle">
            <corners android:radius="25dp"/>
            <stroke android:width="1dp" android:color="#3365B8FF"/>
        </shape>
    </item>
</layer-list>
""", encoding="utf-8")

layout_path = RES / "layout/activity_boot_splash.xml"
layout = layout_path.read_text(encoding="utf-8")
if "clayko_gift_overlay" in layout:
    raise SystemExit("Gift dedication overlay already exists; refusing duplicate insertion.")
gift = """
    <LinearLayout
        android:id="@+id/clayko_gift_overlay"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:layout_marginStart="28dp"
        android:layout_marginEnd="28dp"
        android:gravity="center"
        android:orientation="vertical"
        android:paddingStart="24dp"
        android:paddingTop="25dp"
        android:paddingEnd="24dp"
        android:paddingBottom="25dp"
        android:background="@drawable/clayko_gift_panel"
        android:alpha="0"
        android:elevation="16dp">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:fontFamily="sans-serif-black"
            android:letterSpacing="0.24"
            android:text="A SPECIAL GIFT"
            android:textColor="#FFFF79B8"
            android:textSize="12sp" />

        <View
            android:layout_width="62dp"
            android:layout_height="2dp"
            android:layout_marginTop="13dp"
            android:layout_marginBottom="15dp"
            android:background="#FF65B8FF" />

        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:fontFamily="sans-serif-medium"
            android:gravity="center"
            android:letterSpacing="0.035"
            android:text="THIS EMULATOR IS A GIFT FROM"
            android:textColor="#FFDCE8FF"
            android:textSize="12sp" />

        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="9dp"
            android:fontFamily="sans-serif-black"
            android:gravity="center"
            android:letterSpacing="0.09"
            android:shadowColor="#FFFF4FA3"
            android:shadowRadius="15"
            android:text="MOHAMED ALI"
            android:textColor="#FFFFFFFF"
            android:textSize="25sp" />

        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="5dp"
            android:fontFamily="sans-serif-bold"
            android:gravity="center"
            android:letterSpacing="0.08"
            android:text="TO MY DEAR HUSSEIN"
            android:textColor="#FF78C7FF"
            android:textSize="17sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:fontFamily="sans-serif"
            android:gravity="center"
            android:text="WITH LOVE • CLAYKO STATION"
            android:textColor="#FFB5C5DE"
            android:textSize="9sp" />
    </LinearLayout>
"""
layout = layout.replace("</FrameLayout>", gift + "\n</FrameLayout>", 1)
if "boot_splash_video" not in layout:
    raise SystemExit("Original splash video is missing; refusing to alter the intro.")
layout_path.write_text(layout, encoding="utf-8")

# Animate the dedication independently of the existing CLAYKO logo overlay.
replace_once(
    boot,
    "        findViewById<View>(R.id.clayko_brand_overlay)?.let { brand ->\n",
    """        findViewById<View>(R.id.clayko_gift_overlay)?.let { gift ->
            gift.alpha = 0f
            gift.scaleX = 0.92f
            gift.scaleY = 0.92f
            gift.translationY = 24f
            gift.animate()
                .alpha(1f)
                .scaleX(1f)
                .scaleY(1f)
                .translationY(0f)
                .setStartDelay(300L)
                .setDuration(1_050L)
                .start()
        }
        findViewById<View>(R.id.clayko_brand_overlay)?.let { brand ->
""",
    "add cinematic fade-and-scale dedication entrance",
)

# Remove both the manual updater card and its optional launch-time auto-check.
# Keep no-op composables so any existing call sites remain source-compatible.
updater = UP / "github/java/com/armsx2/update/UpdaterEntry.kt"
updater.parent.mkdir(parents=True, exist_ok=True)
updater.write_text("""package com.armsx2.update

import androidx.compose.runtime.Composable

/**
 * CLAYKO STATION build: in-app update checking is intentionally removed.
 * App updates are distributed as verified full APK releases instead.
 */
@Composable
fun UpdaterEntry() = Unit

@Composable
fun AutoUpdateGate() = Unit
""", encoding="utf-8")
print("Removed the in-app update checker and automatic update gate.")
print("Installed the ten-second animated Mohamed Ali → Hussein dedication.")
