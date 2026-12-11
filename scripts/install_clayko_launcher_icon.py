from pathlib import Path

RES = Path("upstream/ARMSX2/platforms/android/app/src/main/res")

def write(rel, body):
    path = RES / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body.strip() + "\n", encoding="utf-8")
    print(f"Created CLAYKO launcher resource: {rel}")

# Adaptive launcher icon for Android 8+, plus a vector fallback for older launchers.
write("values/clayko_icon_colors.xml", """
<resources>
    <color name="clayko_icon_bg">#0B1020</color>
</resources>
""")

write("drawable/clayko_icon_fg.xml", """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:pathData="M54,8 C28.6,8 8,28.6 8,54 C8,79.4 28.6,100 54,100 C67,100 78.7,94.6 87,85.8"
        android:fillColor="#00000000"
        android:strokeColor="#FF4FA3"
        android:strokeWidth="5"
        android:strokeLineCap="round"/>
    <path android:pathData="M54,8 C28.6,8 8,28.6 8,54 C8,79.4 28.6,100 54,100 C67,100 78.7,94.6 87,85.8"
        android:fillColor="#00000000"
        android:strokeColor="#65B8FF"
        android:strokeWidth="2"
        android:strokeLineCap="round"
        android:trimPathStart="0.48"
        android:trimPathEnd="1"/>
    <path android:pathData="M28,31 L34,17 L43,27 L54,11 L65,27 L74,17 L80,31 L76,38 L32,38 Z"
        android:fillColor="#702044"
        android:strokeColor="#FF78BD"
        android:strokeWidth="2"
        android:strokeLineJoin="round"/>
    <path android:pathData="M54,42 C42,42 34,50 34,61 C34,72 42,80 54,80 C61,80 67,77 71,72"
        android:fillColor="#00000000"
        android:strokeColor="#FF4FA3"
        android:strokeWidth="7"
        android:strokeLineCap="round"/>
    <path android:pathData="M57,42 C69,42 77,50 77,61 C77,72 69,80 57,80"
        android:fillColor="#00000000"
        android:strokeColor="#65B8FF"
        android:strokeWidth="5"
        android:strokeLineCap="round"/>
    <path android:pathData="M30,88 L78,88"
        android:fillColor="#00000000"
        android:strokeColor="#65B8FF"
        android:strokeWidth="2"
        android:strokeLineCap="round"/>
</vector>
""")

adaptive = """
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/clayko_icon_bg"/>
    <foreground android:drawable="@drawable/clayko_icon_fg"/>
    <monochrome android:drawable="@drawable/clayko_icon_fg"/>
</adaptive-icon>
"""
write("mipmap-anydpi-v26/ic_launcher.xml", adaptive)
write("mipmap-anydpi-v26/ic_launcher_round.xml", adaptive)

fallback = """
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:pathData="M54,5 C27,5 5,27 5,54 C5,81 27,103 54,103 C68,103 82,97 91,86"
        android:fillColor="#0B1020"
        android:strokeColor="#FF4FA3"
        android:strokeWidth="6"
        android:strokeLineCap="round"/>
    <path android:pathData="M28,31 L34,17 L43,27 L54,11 L65,27 L74,17 L80,31 L76,38 L32,38 Z"
        android:fillColor="#702044"
        android:strokeColor="#FF78BD"
        android:strokeWidth="2"/>
    <path android:pathData="M54,43 C42,43 34,51 34,62 C34,73 42,81 54,81 C66,81 76,72 76,62"
        android:fillColor="#00000000"
        android:strokeColor="#65B8FF"
        android:strokeWidth="7"
        android:strokeLineCap="round"/>
</vector>
"""
write("mipmap-anydpi/ic_launcher.xml", fallback)
write("mipmap-anydpi/ic_launcher_round.xml", fallback)
write("mipmap-nodpi/ic_launcher.xml", fallback)
write("mipmap-nodpi/ic_launcher_round.xml", fallback)

print("CLAYKO STATION launcher icon resources installed.")
