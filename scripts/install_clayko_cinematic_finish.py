from pathlib import Path
import re
import subprocess

UPSTREAM = Path("upstream/ARMSX2")
JAVA = UPSTREAM / "platforms/android/app/src/main/java/com/armsx2"
RES = UPSTREAM / "platforms/android/app/src/main/res"

def original(path: str) -> str:
    result = subprocess.run(
        ["git", "show", f"HEAD:{path}"],
        cwd=UPSTREAM, check=True, capture_output=True, text=True,
    )
    return result.stdout

def replace_once(source: str, old: str, new: str, label: str) -> str:
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one anchor, found {count}")
    print(f"Applied: {label}")
    return source.replace(old, new, 1)

# 1) Keep the upstream boot video, user-selected intro, timeout/fallback behavior,
# and its original audio. The previous splash replacement bypassed all of those.
boot_path = JAVA / "BootSplashActivity.kt"
boot = original("platforms/android/app/src/main/java/com/armsx2/BootSplashActivity.kt")
boot = replace_once(
    boot,
    "        setContentView(R.layout.activity_boot_splash)\n",
    """        setContentView(R.layout.activity_boot_splash)
        // CLAYKO identity animates over the original intro; the VideoView and its soundtrack
        // remain the upstream implementation, including custom intro selection and fallback.
        findViewById<View>(R.id.clayko_brand_overlay)?.let { brand ->
            brand.alpha = 0f
            brand.translationY = 18f
            brand.animate().alpha(1f).translationY(0f).setStartDelay(180L).setDuration(900L).start()
        }
        findViewById<View>(R.id.clayko_brand_mark)?.let { mark ->
            android.animation.ObjectAnimator.ofFloat(mark, View.SCALE_X, 1f, 1.045f, 1f).apply {
                duration = 2400L
                repeatCount = android.animation.ValueAnimator.INFINITE
                start()
            }
            android.animation.ObjectAnimator.ofFloat(mark, View.SCALE_Y, 1f, 1.045f, 1f).apply {
                duration = 2400L
                repeatCount = android.animation.ValueAnimator.INFINITE
                start()
            }
        }
""",
    "restore original boot playback and add animated CLAYKO overlay",
)
boot_path.write_text(boot, encoding="utf-8")

layout_path = RES / "layout/activity_boot_splash.xml"
layout = original("platforms/android/app/src/main/res/layout/activity_boot_splash.xml")
overlay = """
    <LinearLayout
        android:id="@+id/clayko_brand_overlay"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|center_horizontal"
        android:layout_marginStart="20dp"
        android:layout_marginEnd="20dp"
        android:layout_marginBottom="26dp"
        android:gravity="center"
        android:orientation="horizontal"
        android:alpha="0"
        android:elevation="12dp">

        <ImageView
            android:id="@+id/clayko_brand_mark"
            android:layout_width="48dp"
            android:layout_height="48dp"
            android:contentDescription="CLAYKO STATION"
            android:src="@drawable/clayko_brand_mark" />

        <LinearLayout
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginStart="12dp"
            android:gravity="center_vertical"
            android:orientation="vertical">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:fontFamily="sans-serif-black"
                android:letterSpacing="0.16"
                android:shadowColor="#FFFF4FA3"
                android:shadowRadius="10"
                android:text="CLAYKO"
                android:textColor="#FFFFFFFF"
                android:textSize="20sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:fontFamily="sans-serif-medium"
                android:letterSpacing="0.26"
                android:text="STATION"
                android:textColor="#FF78C7FF"
                android:textSize="10sp" />

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="3dp"
                android:text="صُنع بحب بواسطة CLAYKO"
                android:textColor="#FFFFD8EA"
                android:textSize="9sp" />
        </LinearLayout>
    </LinearLayout>
"""
layout = replace_once(layout, "</FrameLayout>", overlay + "\n</FrameLayout>", "add animated brand overlay without replacing VideoView")
if "boot_splash_video" not in layout or "VideoView" not in layout:
    raise SystemExit("Original boot video view was not preserved")
layout_path.parent.mkdir(parents=True, exist_ok=True)
layout_path.write_text(layout, encoding="utf-8")

# Remove the temporary generated sting: the original boot_intro.mp4 remains the
# sole splash soundtrack, so the existing music is not replaced or layered.
temporary_audio = RES / "raw/clayko_intro.wav"
if temporary_audio.exists():
    temporary_audio.unlink()
print("Preserved original boot_intro.mp4 and removed temporary replacement audio.")

# 2) Remove visible upstream community/project link-outs from the drawer. The
# in-app news/update route and About/legal notices remain available.
drawer_path = JAVA / "navigation/NavigationDrawer.kt"
drawer = drawer_path.read_text(encoding="utf-8")
pattern = re.compile(
    r'    // Link-out rows:.*?    val about = listOf\(.*?\n    \)',
    re.S,
)
replacement = """    // CLAYKO drawer: keep useful in-app destinations; no upstream social/project link-outs.
    val about = listOf(
        DrawerItem("news.title", "📰", AppRoute.News),
        DrawerItem("friends.title", "👥", AppRoute.Friends, friendsBadge = true),
        DrawerItem("remoteplay.title", "📡", AppRoute.RemotePlay),
        DrawerItem("about.title", "ℹ️", AppRoute.About),
        DrawerItem("bugreport.menu.title", "⚑",
            onAction = { com.armsx2.ui.bugreport.BugReportFlow.openGeneral(context); onDismiss() }),
    )"""
drawer, n = pattern.subn(replacement, drawer, count=1)
if n != 1:
    raise SystemExit(f"Drawer link cleanup: expected one about list, found {n}")
drawer_path.write_text(drawer, encoding="utf-8")
print("Removed visible Discord/GitHub/website rows; kept in-app news and About.")

# 3) About screen: remove upstream project promo cards, retain required GPL and
# third-party notices, and make CLAYKO the product's visible creator identity.
about_path = JAVA / "ui/about/AboutScreen.kt"
about = about_path.read_text(encoding="utf-8")
pattern = re.compile(
    r'            if \(compact\) \{\n                ProjectCard\(\n                    title = str\("about\.repository\.title"\).*?'
    r'            \}\n            // The GPL asks for ARMSX2\'s own license',
    re.S,
)
replacement = """            Text(
                "صُنع بحب بواسطة CLAYKO",
                style = MaterialTheme.typography.titleMedium,
                color = MaterialTheme.colorScheme.primary,
                fontWeight = androidx.compose.ui.text.font.FontWeight.Bold,
                modifier = Modifier.fillMaxWidth().padding(vertical = 8.dp),
            )
            // The GPL asks for ARMSX2's own license"""
about, n = pattern.subn(replacement, about, count=1)
if n != 1:
    raise SystemExit(f"About screen cleanup: expected one project-card block, found {n}")
about_path.write_text(about, encoding="utf-8")
print("Replaced project promo cards with CLAYKO creator credit; retained GPL/open-source and music notices.")

# 4) Make the floating navigation a centered tablet-sized control instead of
# stretching across the full Honor Pad display; preserve four functional routes.
nav_path = JAVA / "navigation/AppNavigation.kt"
nav = nav_path.read_text(encoding="utf-8")
nav = replace_once(
    nav,
    "import androidx.compose.foundation.layout.fillMaxSize\n",
    "import androidx.compose.foundation.layout.fillMaxSize\nimport androidx.compose.foundation.layout.widthIn\nimport androidx.compose.foundation.layout.heightIn\n",
    "responsive navigation imports",
)
nav = replace_once(
    nav,
    """.fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 12.dp),""",
    """.fillMaxWidth()
            .widthIn(max = 560.dp)
            .padding(horizontal = 20.dp, vertical = 12.dp),""",
    "centered max-width navigation rail for tablets",
)
nav = replace_once(
    nav,
    """.padding(vertical = 7.dp),
        horizontalAlignment = Alignment.CenterHorizontally,""",
    """.heightIn(min = 54.dp)
            .padding(vertical = 8.dp),
        horizontalAlignment = Alignment.CenterHorizontally,""",
    "minimum 54dp navigation hit target",
)
nav_path.write_text(nav, encoding="utf-8")

# 5) Give the drawer a larger, orientation-aware panel while keeping the RTL
# direction and right-side entrance from the previous patch.
drawer = drawer_path.read_text(encoding="utf-8")
drawer = replace_once(
    drawer,
    ".fillMaxWidth(0.88f)\n                    .widthIn(max = 390.dp)",
    ".fillMaxWidth(if (LocalConfiguration.current.orientation == Configuration.ORIENTATION_LANDSCAPE) 0.56f else 0.88f)\n                    .widthIn(max = 430.dp)",
    "orientation-aware drawer sizing",
)
drawer_path.write_text(drawer, encoding="utf-8")

print("CLAYKO cinematic finishing pass completed.")
