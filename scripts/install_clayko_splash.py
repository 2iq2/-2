from pathlib import Path
import math
import random
import struct
import wave

APP = Path("upstream/ARMSX2/platforms/android/app/src/main")
RES = APP / "res"
JAVA = APP / "java/com/armsx2"

def write(rel, body):
    path = RES / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.strip() + "\n", encoding="utf-8")
    print(f"Installed {rel}")

write("drawable/clayko_splash_bg.xml", """
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <gradient android:angle="0" android:startColor="#080A17" android:centerColor="#160A25" android:endColor="#07172C" android:type="linear"/>
        </shape>
    </item>
    <item android:gravity="top|left">
        <shape android:shape="oval">
            <size android:width="310dp" android:height="310dp"/>
            <solid android:color="#24FF258F"/>
        </shape>
    </item>
    <item android:gravity="bottom|right">
        <shape android:shape="oval">
            <size android:width="340dp" android:height="340dp"/>
            <solid android:color="#1D168BFF"/>
        </shape>
    </item>
</layer-list>
""")

write("drawable/clayko_splash_mark.xml", """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="220dp" android:height="220dp"
    android:viewportWidth="220" android:viewportHeight="220">
    <path android:pathData="M110,10 A100,100 0,1 1,109.9 10"
        android:fillColor="#0010182B" android:strokeColor="#55FF4FA3" android:strokeWidth="2"/>
    <path android:pathData="M110,22 A88,88 0,1 1,109.9 22"
        android:fillColor="#0010182B" android:strokeColor="#7765B8FF" android:strokeWidth="1.5"/>
    <path android:pathData="M45,72 C51,49 64,39 77,51 L91,38 L105,52 L119,38 L133,52 L147,40 L160,70 L151,82 L55,82 Z"
        android:fillColor="#FF702044" android:strokeColor="#FFFF78BD" android:strokeWidth="3" android:strokeLineJoin="round"/>
    <path android:pathData="M110,79 C72,79 48,105 48,137 C48,170 73,193 108,193 C132,193 150,183 163,165"
        android:fillColor="#0010182B" android:strokeColor="#FFFF4FA3" android:strokeWidth="13" android:strokeLineCap="round"/>
    <path android:pathData="M119,82 C150,87 171,110 171,138 C171,165 151,185 126,191"
        android:fillColor="#0010182B" android:strokeColor="#FF65B8FF" android:strokeWidth="8" android:strokeLineCap="round"/>
    <path android:pathData="M83,111 L83,164 L96,164 L96,145 L117,164 L135,164 L109,139 L132,111 L115,111 L96,134 L96,111 Z"
        android:fillColor="#FFFFFFFF"/>
    <path android:pathData="M171,42 L176,53 L188,55 L179,63 L181,75 L171,69 L160,75 L163,63 L154,55 L166,53 Z"
        android:fillColor="#FF65B8FF"/>
    <path android:pathData="M43,116 L47,124 L56,126 L49,132 L51,141 L43,136 L35,141 L37,132 L30,126 L39,124 Z"
        android:fillColor="#FFFF4FA3"/>
</vector>
""")

write("layout/activity_boot_splash.xml", """
<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/boot_splash_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/clayko_splash_bg">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:gravity="center"
        android:orientation="vertical"
        android:paddingStart="24dp"
        android:paddingEnd="24dp">

        <ImageView
            android:layout_width="190dp"
            android:layout_height="190dp"
            android:contentDescription="CLAYKO STATION emblem"
            android:src="@drawable/clayko_splash_mark" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="14dp"
            android:fontFamily="sans-serif-black"
            android:letterSpacing="0.16"
            android:shadowColor="#FFFF4FA3"
            android:shadowDx="0"
            android:shadowDy="0"
            android:shadowRadius="22"
            android:text="CLAYKO"
            android:textColor="#FFFFFFFF"
            android:textSize="38sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:fontFamily="sans-serif"
            android:letterSpacing="0.42"
            android:text="STATION"
            android:textColor="#FFFF68B1"
            android:textSize="17sp"
            android:textStyle="bold" />

        <View
            android:layout_width="132dp"
            android:layout_height="2dp"
            android:layout_marginTop="18dp"
            android:background="#FF65B8FF" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:fontFamily="sans-serif-medium"
            android:text="مرحباً بك في عالم الألعاب"
            android:textColor="#FFF7D9EA"
            android:textSize="17sp" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="9dp"
            android:letterSpacing="0.12"
            android:text="YOUR GAMES. YOUR WORLD."
            android:textColor="#FF8EA8D0"
            android:textSize="10sp" />
    </LinearLayout>

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|center_horizontal"
        android:layout_marginBottom="30dp"
        android:fontFamily="sans-serif-medium"
        android:letterSpacing="0.04"
        android:text="صُنع بحب بواسطة CLAYKO"
        android:textColor="#FFB7C3DD"
        android:textSize="12sp" />
</FrameLayout>
""")

splash = r'''package com.armsx2

import android.content.Intent
import android.media.MediaPlayer
import android.os.Bundle
import android.view.View
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat

/** CLAYKO STATION ten-second cinematic brand intro. */
class BootSplashActivity : ComponentActivity() {
    private var launchedMain = false
    private var preview = false
    private var rootView: View? = null
    private var introPlayer: MediaPlayer? = null
    private val finishRunnable = Runnable { fadeOutAndLaunch() }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        applyImmersiveUi()

        preview = intent?.getBooleanExtra(BootIntro.EXTRA_PREVIEW, false) == true
        val prefs = getSharedPreferences("ARMSX2", MODE_PRIVATE)
        val bootLogoEnabled = prefs.getBoolean("ui.bootLogo", true)
        val ps2Mode = prefs.getBoolean(com.armsx2.ui.ps2.Ps2Mode.PREF_KEY, false)
        if (!preview && (!bootLogoEnabled || playedThisProcess || ps2Mode)) {
            launchMainNow()
            return
        }
        if (!preview) playedThisProcess = true

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() = fadeOutAndLaunch()
        })

        setContentView(R.layout.activity_boot_splash)
        rootView = findViewById(R.id.boot_splash_root)
        rootView?.alpha = 1f
        rootView?.postDelayed(finishRunnable, SPLASH_TOTAL_MS - FADE_OUT_MS)

        // Original, locally generated CLAYKO startup sting; no copyrighted game audio.
        introPlayer = MediaPlayer.create(this, R.raw.clayko_intro)?.apply {
            setVolume(0.72f, 0.72f)
            setOnCompletionListener { mp ->
                mp.release()
                if (introPlayer === mp) introPlayer = null
            }
            start()
        }
    }

    private fun fadeOutAndLaunch() {
        if (launchedMain) return
        launchedMain = true
        rootView?.removeCallbacks(finishRunnable)
        val root = rootView
        if (root == null) {
            launchMainNow()
            return
        }
        root.animate().cancel()
        root.animate()
            .alpha(0f)
            .setDuration(FADE_OUT_MS)
            .withEndAction { launchMainNow() }
            .start()
    }

    private fun launchMainNow() {
        if (!launchedMain) launchedMain = true
        rootView?.removeCallbacks(finishRunnable)
        if (preview) {
            finish()
            return
        }
        val launch = Intent(this, Main::class.java)
        intent?.let { source ->
            launch.action = source.action
            if (source.data != null || source.type != null) launch.setDataAndType(source.data, source.type)
            source.categories?.forEach(launch::addCategory)
            source.extras?.let(launch::putExtras)
            source.clipData?.let(launch::setClipData)
            launch.addFlags(
                source.flags and (
                    Intent.FLAG_GRANT_READ_URI_PERMISSION or
                        Intent.FLAG_GRANT_WRITE_URI_PERMISSION or
                        Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION or
                        Intent.FLAG_GRANT_PREFIX_URI_PERMISSION
                    ),
            )
        }
        launch.addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
        startActivity(launch)
        finish()
        if (android.os.Build.VERSION.SDK_INT >= 34) {
            overrideActivityTransition(OVERRIDE_TRANSITION_CLOSE, 0, 0)
        } else {
            @Suppress("DEPRECATION")
            overridePendingTransition(0, 0)
        }
    }

    override fun onDestroy() {
        rootView?.removeCallbacks(finishRunnable)
        rootView?.animate()?.cancel()
        introPlayer?.runCatching { stop() }
        introPlayer?.release()
        introPlayer = null
        super.onDestroy()
    }

    override fun onWindowFocusChanged(hasFocus: Boolean) {
        super.onWindowFocusChanged(hasFocus)
        if (hasFocus) applyImmersiveUi()
    }

    private fun applyImmersiveUi() {
        WindowCompat.setDecorFitsSystemWindows(window, false)
        WindowInsetsControllerCompat(window, window.decorView).apply {
            hide(WindowInsetsCompat.Type.systemBars())
            systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        }
    }

    private companion object {
        var playedThisProcess = false
        const val SPLASH_TOTAL_MS = 10_000L
        const val FADE_OUT_MS = 1_200L
    }
}
'''
path = JAVA / "BootSplashActivity.kt"
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(splash, encoding="utf-8")
print("Replaced BootSplashActivity with 10-second CLAYKO intro.")

# Generate a short original cinematic startup sound (synthesized locally).
raw = RES / "raw"
raw.mkdir(parents=True, exist_ok=True)
sample_rate = 44100
duration = 2.65
frames = int(sample_rate * duration)
random.seed(260611)
with wave.open(str(raw / "clayko_intro.wav"), "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(sample_rate)
    data = bytearray()
    for i in range(frames):
        t = i / sample_rate
        # Soft rising sub impact, airy filtered-noise sweep, and a two-note glass chime.
        attack = min(1.0, t / 0.12)
        release = max(0.0, min(1.0, (duration - t) / 0.72))
        env = attack * release
        sweep_freq = 82.0 + 210.0 * min(1.0, t / 1.75)
        sub = math.sin(2 * math.pi * sweep_freq * t) * 0.26
        sub += math.sin(2 * math.pi * 41.0 * t) * 0.15
        noise = (random.random() * 2.0 - 1.0) * (0.035 * (t / duration))
        chime_env = math.exp(-max(0.0, t - 1.18) * 3.1) if t >= 1.18 else 0.0
        chime = (math.sin(2 * math.pi * 659.25 * t) * 0.12 +
                 math.sin(2 * math.pi * 987.77 * t) * 0.085) * chime_env
        shimmer = math.sin(2 * math.pi * (1300 + 900 * t) * t) * 0.018 * env
        value = (sub + noise + chime + shimmer) * env
        value = max(-0.92, min(0.92, value))
        data.extend(struct.pack("<h", int(value * 32767)))
    wav.writeframes(data)
print("Generated original CLAYKO cinematic sound effect.")
