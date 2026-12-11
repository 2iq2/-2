from pathlib import Path

RES = Path("upstream/ARMSX2/platforms/android/app/src/main/res")

def write(rel, body):
    path = RES / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.strip() + "\n", encoding="utf-8")
    print(f"Installed {rel}")

write("values/clayko_icon_colors.xml", """
<resources>
    <color name="clayko_icon_bg">#080D1B</color>
</resources>
""")

# Minimal, scalable C monogram: two clean arcs and a restrained cyan orbit.
# No crown, clip-art gamepad, gradients that break on older launchers, or tiny text.
mark = """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:pathData="M76,27 C68,19 58,15 47,15 C25,15 10,32 10,54 C10,76 25,93 47,93 C58,93 68,89 76,81"
        android:fillColor="#00000000"
        android:strokeColor="#FFFF5AA8"
        android:strokeWidth="8"
        android:strokeLineCap="round"/>
    <path
        android:pathData="M70,37 C64,32 56,29 48,29 C33,29 22,40 22,54 C22,68 33,79 48,79 C56,79 64,76 70,71"
        android:fillColor="#00000000"
        android:strokeColor="#FF65B8FF"
        android:strokeWidth="2.5"
        android:strokeLineCap="round"/>
    <path
        android:pathData="M67,54 L91,54"
        android:fillColor="#00000000"
        android:strokeColor="#FF65B8FF"
        android:strokeWidth="4"
        android:strokeLineCap="round"/>
    <path
        android:pathData="M88,47 L95,54 L88,61"
        android:fillColor="#00000000"
        android:strokeColor="#FFFF5AA8"
        android:strokeWidth="3"
        android:strokeLineCap="round"
        android:strokeLineJoin="round"/>
    <path
        android:pathData="M82,21 L84,27 L90,29 L84,31 L82,37 L80,31 L74,29 L80,27 Z"
        android:fillColor="#FFB8E4FF"/>
</vector>
"""
write("drawable/clayko_brand_mark.xml", mark)

adaptive = """
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/clayko_icon_bg"/>
    <foreground android:drawable="@drawable/clayko_brand_mark"/>
    <monochrome android:drawable="@drawable/clayko_brand_mark"/>
</adaptive-icon>
"""
write("mipmap-anydpi-v26/ic_launcher.xml", adaptive)
write("mipmap-anydpi-v26/ic_launcher_round.xml", adaptive)

legacy = """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:pathData="M0,0 L108,0 L108,108 L0,108 Z" android:fillColor="#080D1B"/>
    <path android:pathData="M76,27 C68,19 58,15 47,15 C25,15 10,32 10,54 C10,76 25,93 47,93 C58,93 68,89 76,81"
        android:fillColor="#00000000" android:strokeColor="#FFFF5AA8" android:strokeWidth="8" android:strokeLineCap="round"/>
    <path android:pathData="M70,37 C64,32 56,29 48,29 C33,29 22,40 22,54 C22,68 33,79 48,79 C56,79 64,76 70,71"
        android:fillColor="#00000000" android:strokeColor="#FF65B8FF" android:strokeWidth="2.5" android:strokeLineCap="round"/>
    <path android:pathData="M67,54 L91,54 M88,47 L95,54 L88,61"
        android:fillColor="#00000000" android:strokeColor="#FFFF5AA8" android:strokeWidth="4" android:strokeLineCap="round" android:strokeLineJoin="round"/>
</vector>
"""
for path in ["mipmap-anydpi/ic_launcher.xml", "mipmap-anydpi/ic_launcher_round.xml", "mipmap-nodpi/ic_launcher.xml", "mipmap-nodpi/ic_launcher_round.xml"]:
    write(path, legacy)

print("CLAYKO minimal monogram launcher icon installed.")
