from pathlib import Path
import ast
import sys

ROOT = Path(".")
UP = ROOT / "upstream/ARMSX2/platforms/android/app/src/main"
JAVA = UP / "java/com/armsx2"
checks = []

def check(label, condition):
    checks.append((label, bool(condition)))

# Syntax-check every project customization script before any Gradle work.
script_files = sorted((ROOT / "scripts").glob("*.py"))
syntax_ok = True
for path in script_files:
    try:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except Exception as exc:
        syntax_ok = False
        print(f"PYTHON SYNTAX ERROR: {path}: {exc}")
check("all Python customization scripts parse", syntax_ok and len(script_files) >= 5)

boot = (JAVA / "BootSplashActivity.kt").read_text(encoding="utf-8")
layout = (UP / "res/layout/activity_boot_splash.xml").read_text(encoding="utf-8")
home = (JAVA / "ui/home/HomeScreen.kt").read_text(encoding="utf-8")
touch = (JAVA / "ui/touch/TouchControlsOverlay.kt").read_text(encoding="utf-8")
drawer = (JAVA / "navigation/NavigationDrawer.kt").read_text(encoding="utf-8")
about = (JAVA / "ui/about/AboutScreen.kt").read_text(encoding="utf-8")
navigation = (JAVA / "navigation/AppNavigation.kt").read_text(encoding="utf-8")

check("original splash VideoView retained", "R.id.boot_splash_video" in boot and "VideoView" in layout)
check("bundled original intro retained", "R.raw.boot_intro" in boot and (UP / "res/raw/boot_intro.mp4").is_file())
check("user-selected intro fallback retained", "BootIntro.customFile(this)" in boot and "setOnErrorListener" in boot)
check("splash timeout and tap-to-skip retained", "HARD_TIMEOUT_MS" in boot and "setOnClickListener" in boot)
check("CLAYKO animated splash overlay exists", "clayko_brand_overlay" in layout and "clayko_brand_overlay" in boot)
check("temporary splash audio does not replace original", not (UP / "res/raw/clayko_intro.wav").exists())
check("adaptive launcher icon exists", (UP / "res/mipmap-anydpi-v26/ic_launcher.xml").is_file())
check("brand icon vector exists", (UP / "res/drawable/clayko_brand_mark.xml").is_file())
check("premium library hero exists", "clayko-station-hero" in home and "CLAYKO STATION" in home)
check("animated touch-button response exists", "clayko-touch-button-press" in touch and "animateFloatAsState" in touch)
check("analog stick animation exists", "clayko-analog-thumb" in touch)
check("drawer opens from right in RTL", "Alignment.CenterEnd" in drawer and "LayoutDirection.Rtl" in drawer)
check("drawer has no visible external community rows", all(x not in drawer for x in ['DrawerItem("about.discord"', 'DrawerItem("about.github"', 'DrawerItem("about.website"']))
check("GPL/legal panel retained", "about.license.title" in about and "showLicense = true" in about)
check("third-party music attribution retained", "app.credits.music" in about and "app.credits.museumMusic" in about and "app.credits.texturesMusic" in about)
check("CLAYKO creator credit present", "صُنع بحب بواسطة CLAYKO" in about and "صُنع بحب بواسطة CLAYKO" in layout)
gift_layout = (UP / "res/layout/activity_boot_splash.xml").read_text(encoding="utf-8")
updater = (ROOT / "upstream/ARMSX2/platforms/android/app/src/github/java/com/armsx2/update/UpdaterEntry.kt").read_text(encoding="utf-8")
check("ten-second dedication is installed", "GIFT_INTRO_MS = 10_000L" in boot and "HARD_TIMEOUT_MS = 10_000L" in boot)
check("Mohamed Ali to Hussein dedication is present", "MOHAMED ALI" in gift_layout and "TO MY DEAR HUSSEIN" in gift_layout and "clayko_gift_overlay" in boot)
check("in-app and automatic update checks are disabled", "fun UpdaterEntry() = Unit" in updater and "fun AutoUpdateGate() = Unit" in updater)
check("responsive centered bottom navigation", "widthIn(max = 560.dp)" in navigation and "heightIn(min = 54.dp)" in navigation)

failed = [label for label, ok in checks if not ok]
for index, (label, ok) in enumerate(checks, 1):
    print(f"{index:02d}. {'PASS' if ok else 'FAIL'} — {label}")
print(f"\nCLAYKO PREFLIGHT: {len(checks) - len(failed)}/{len(checks)} checks passed.")
if failed:
    print("Failed checks: " + "; ".join(failed))
    sys.exit(1)
