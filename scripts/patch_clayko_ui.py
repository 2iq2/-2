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
