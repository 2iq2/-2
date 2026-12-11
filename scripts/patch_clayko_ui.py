from pathlib import Path

ROOT = Path("upstream/ARMSX2/platforms/android/app/src/main/java/com/armsx2")

def patch(path, old, new, label):
    file = ROOT / path
    source = file.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one match in {path}, found {count}")
    file.write_text(source.replace(old, new, 1), encoding="utf-8")
    print(f"Patched {label}: {path}")

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """    val darkenOnPress = pressed && !hasPressedSprite(cfg.id)
    Box(modifier = mod, contentAlignment = Alignment.Center) {""",
    """    val darkenOnPress = pressed && !hasPressedSprite(cfg.id)
    // Spring-based visual feedback keeps the input path immediate while making the artwork feel
    // responsive. The pointer/JNI handling above is intentionally unchanged.
    val animatedScale by androidx.compose.animation.core.animateFloatAsState(
        targetValue = when {
            !pressed -> 1f
            hasPressedSprite(cfg.id) -> 0.92f
            else -> 0.85f
        },
        animationSpec = androidx.compose.animation.core.spring(
            dampingRatio = androidx.compose.animation.core.Spring.DampingRatioNoBouncy,
            stiffness = androidx.compose.animation.core.Spring.StiffnessHigh,
        ),
        label = "clayko-touch-button-press",
    )
    Box(modifier = mod, contentAlignment = Alignment.Center) {""",
    "smooth touch-button press animation",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """                .scale(
                    when {
                        !pressed -> 1f
                        hasPressedSprite(cfg.id) -> 0.92f
                        else -> 0.85f
                    }
                ),""",
    """                .scale(animatedScale),""",
    "animated button scale",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """    val thumb = remember(cfg.id) { mutableStateOf(Offset.Zero) }
    // Floating-stick state:""",
    """    val thumb = remember(cfg.id) { mutableStateOf(Offset.Zero) }
    // Animate only the thumb's subtle contact emphasis; axis values still follow the finger
    // immediately so this never adds control latency.
    val thumbScale by androidx.compose.animation.core.animateFloatAsState(
        targetValue = if (thumb.value == Offset.Zero) 1f else 1.045f,
        animationSpec = androidx.compose.animation.core.spring(
            dampingRatio = androidx.compose.animation.core.Spring.DampingRatioNoBouncy,
            stiffness = androidx.compose.animation.core.Spring.StiffnessMedium,
        ),
        label = "clayko-analog-thumb",
    )
    // Floating-stick state:""",
    "analog-stick contact animation",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """        Image(
            painter = skinPainter("analog_stick_$stickSide") ?: skinPainter("analog_stick")
                ?: painterResource(R.drawable.pad_thumb),
            contentDescription = cfg.id.label + " thumb",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .align(Alignment.Center)
                .stickShift { baseShift.value + thumb.value }
                .size(thumbSizeDp.dp),
        )""",
    """        Image(
            painter = skinPainter("analog_stick_$stickSide") ?: skinPainter("analog_stick")
                ?: painterResource(R.drawable.pad_thumb),
            contentDescription = cfg.id.label + " thumb",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .align(Alignment.Center)
                .stickShift { baseShift.value + thumb.value }
                .scale(thumbScale)
                .size(thumbSizeDp.dp),
        )""",
    "analog thumb polish",
)

patch(
    "ui/touch/TouchControlsOverlay.kt",
    """        Image(
            painter = skinPainter("analog_base_$stickSide") ?: skinPainter("analog_base")
                ?: painterResource(R.drawable.pad_stick_base),
            contentDescription = cfg.id.label + " base",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .fillMaxSize()
                .stickShift { baseShift.value },
        )
        val thumbSizeDp = cfg.sizeDp * 0.62f""",
    """        Image(
            painter = skinPainter("analog_base_$stickSide") ?: skinPainter("analog_base")
                ?: painterResource(R.drawable.pad_stick_base),
            contentDescription = cfg.id.label + " base",
            contentScale = ContentScale.Fit,
            alpha = opacity,
            modifier = Modifier
                .fillMaxSize()
                .stickShift { baseShift.value },
        )
        // Fine cyan rim gives the analog module a cleaner, modern hardware finish without
        // replacing the original PS2 artwork or changing its hit area.
        Box(
            Modifier
                .fillMaxSize()
                .padding(2.dp)
                .border(1.dp, Color(0xFF7DD3FC).copy(alpha = 0.24f * opacity), CircleShape)
        )
        val thumbSizeDp = cfg.sizeDp * 0.62f""",
    "analog-stick visual rim",
)

patch(
    "ui/about/AboutScreen.kt",
    """                        Text(
                            str("app.credits.sfx"),
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                        )""",
    """                        Text(
                            str("app.credits.sfx"),
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                        )
                        Text(
                            "صُنع بحب بواسطة CLAYKO",
                            style = MaterialTheme.typography.bodyMedium,
                            color = MaterialTheme.colorScheme.primary,
                            fontWeight = FontWeight.SemiBold,
                            modifier = Modifier.fillMaxWidth().padding(top = 14.dp, bottom = 16.dp),
                        )""",
    "CLAYKO creator credit",
)

print("CLAYKO UI patch applied successfully.")

# CLAYKO STATION midnight pink/blue identity.
# The default dark-blue theme keeps its deep navy surfaces, with pink as the primary
# brand accent and electric blue as the secondary highlight.
patch(
    "ui/theme/Theme.kt",
    """private val NightScheme = darkColorScheme(
    primary = ArmsBlueBright,
    onPrimary = Color(0xFF07101F),
    primaryContainer = Color(0xFF183B73),
    onPrimaryContainer = Color(0xFFD9E7FF),
    secondary = ArmsCyan,
    onSecondary = Color(0xFF001F25),
    secondaryContainer = Color(0xFF123944),
    onSecondaryContainer = Color(0xFFB9F3FF),
    tertiary = ArmsViolet,""",
    """private val NightScheme = darkColorScheme(
    primary = Color(0xFFFF4FA3),
    onPrimary = Color(0xFF210817),
    primaryContainer = Color(0xFF70234F),
    onPrimaryContainer = Color(0xFFFFD8EA),
    secondary = Color(0xFF65B8FF),
    onSecondary = Color(0xFF06182B),
    secondaryContainer = Color(0xFF173D68),
    onSecondaryContainer = Color(0xFFD6EBFF),
    tertiary = Color(0xFFFF78BD),""",
    "midnight pink and blue default theme",
)

patch(
    "ui/theme/Theme.kt",
    """private val PinkScheme = tintedDark(
    accent = Color(0xFFFFA6D2), accentContainer = Color(0xFF63284A), onAccentContainer = Color(0xFFFFD9E9),
    background = Color(0xFF1A0F16), surface = Color(0xFF22141D), surfaceRaised = Color(0xFF301C29),
    outline = Color(0xFF4E3241),
)""",
    """private val PinkScheme = tintedDark(
    accent = Color(0xFFFF4F9F), accentContainer = Color(0xFF702044), onAccentContainer = Color(0xFFFFD8E9),
    background = Color(0xFF0B1020), surface = Color(0xFF121A2B), surfaceRaised = Color(0xFF1C2940),
    outline = Color(0xFF49324F),
).copy(
    secondary = Color(0xFF65B8FF),
    onSecondary = Color(0xFF06182B),
    secondaryContainer = Color(0xFF173D68),
    onSecondaryContainer = Color(0xFFD6EBFF),
    tertiary = Color(0xFFFF8AC5),
)""",
    "deep pink theme with midnight-blue surfaces",
)

patch(
    "ui/Colors.kt",
    """    val pasx2_blue = Color(0xFF4C8DFF)""",
    """    val pasx2_blue = Color(0xFFFF4FA3)""",
    "legacy accent mapped to CLAYKO pink",
)


// CLAYKO STATION home-library animation: replace the stock blue XMB wave with a
// restrained deep-pink gradient and a soft rose ribbon. Geometry, timing and input stay intact.
patch(
    "ui/home/XmbGlView.kt",
    """        private val BG_TOP = floatArrayOf(0.02f, 0.07f, 0.20f)
        private val BG_BOT = floatArrayOf(0.18f, 0.46f, 0.96f)""",
    """        private val BG_TOP = floatArrayOf(0.12f, 0.015f, 0.065f)
        private val BG_BOT = floatArrayOf(0.88f, 0.12f, 0.43f)""",
    "premium CLAYKO pink animated home background",
)

patch(
    "ui/home/XmbGlView.kt",
    """   oColor = vec4(vec3(1.0), F * opacity * brightness);""",
    """   oColor = vec4(vec3(1.0, 0.48, 0.70), F * opacity * brightness);""",
    "soft rose XMB animated ribbon",
)

patch(
    "ui/theme/Theme.kt",
    """    const val DefaultDisplayColor: Int = 0xFF2E75F5.toInt()""",
    """    const val DefaultDisplayColor: Int = 0xFFE83E8C.toInt()""",
    "pink default library background color",
)
