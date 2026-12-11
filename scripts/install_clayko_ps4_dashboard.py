from pathlib import Path

ROOT = Path("upstream/ARMSX2/platforms/android/app/src/main/java/com/armsx2")
HOME = ROOT / "ui/home/HomeScreen.kt"

def replace_once(source: str, old: str, new: str, label: str) -> str:
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one anchor, found {count}")
    print(f"Applied: {label}")
    return source.replace(old, new, 1)

source = HOME.read_text(encoding="utf-8")
source = replace_once(
    source,
    """        // The keyboard is hosted once in WindowImpl, above every surface — hosting it here as
        // well would draw it twice, and a per-screen host is what made it invisible from
        // Settings (a nav destination that unmounts this screen).""",
    """        ClaykoPs4Dashboard(
            games = state.visibleGames,
            selectedIndex = state.selectedIndex,
            scanning = state.scanning,
            initialized = state.initialized,
            onLaunch = { viewModel.launch(it) },
            onDetails = { menuGame = it },
            onOpenMenu = onOpenMenu,
            onRefresh = { viewModel.refresh() },
            modifier = Modifier.fillMaxSize(),
        )

        // The keyboard is hosted once in WindowImpl, above every surface — hosting it here as
        // well would draw it twice, and a per-screen host is what made it invisible from
        // Settings (a nav destination that unmounts this screen).""",
    "mount PS4-style dashboard over the existing functional library",
)

source += r'''

/** CLAYKO STATION dashboard inspired by the PlayStation 4 Dynamic Menu. */
@Composable
private fun ClaykoPs4Dashboard(
    games: List<GameInfo>,
    selectedIndex: Int,
    scanning: Boolean,
    initialized: Boolean,
    onLaunch: (GameInfo) -> Unit,
    onDetails: (GameInfo) -> Unit,
    onOpenMenu: () -> Unit,
    onRefresh: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val safeIndex = selectedIndex.coerceIn(0, (games.size - 1).coerceAtLeast(0))
    val selectedGame = games.getOrNull(safeIndex)

    Box(
        modifier = modifier.background(
            Brush.verticalGradient(
                0f to Color(0xFF06142D),
                0.52f to Color(0xFF102C58),
                1f to Color(0xFF07152C),
            ),
        ),
    ) {
        Box(
            Modifier.fillMaxSize().background(
                Brush.radialGradient(
                    colors = listOf(Color(0x553B83D5), Color.Transparent),
                    radius = 1100f,
                ),
            ),
        )
        Column(
            modifier = Modifier.fillMaxSize().padding(horizontal = 30.dp, vertical = 20.dp),
            verticalArrangement = Arrangement.SpaceBetween,
        ) {
            Row(
                Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween,
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("CLAYKO", color = Color.White, fontSize = 20.sp,
                        fontWeight = FontWeight.Black, letterSpacing = 2.4.sp)
                    Spacer(Modifier.width(7.dp))
                    Text("STATION", color = Color(0xFF8FC8FF), fontSize = 10.sp,
                        fontWeight = FontWeight.Bold, letterSpacing = 2.2.sp)
                }
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Ps4FunctionButton("◉", "المستخدم", onOpenMenu)
                    Ps4FunctionButton("♜", "الإنجازات", onOpenMenu)
                    Ps4FunctionButton("⚙", "الإعدادات", onOpenMenu)
                    Ps4FunctionButton("↻", "تحديث المكتبة", onRefresh)
                }
            }

            Row(
                modifier = Modifier.fillMaxWidth().weight(1f),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween,
            ) {
                Column(
                    modifier = Modifier.weight(1f).padding(end = 28.dp),
                    verticalArrangement = Arrangement.Center,
                ) {
                    Text("محتوى الشاشة الرئيسية", color = Color(0xFF9CCBFF),
                        fontSize = 12.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 1.3.sp)
                    Spacer(Modifier.height(13.dp))
                    Text(
                        selectedGame?.displayTitle(EnglishTitles.enabled.value) ?: "مكتبة CLAYKO",
                        color = Color.White, fontSize = 30.sp, fontWeight = FontWeight.Bold,
                        maxLines = 2, overflow = TextOverflow.Ellipsis,
                    )
                    Spacer(Modifier.height(10.dp))
                    Text(
                        when {
                            scanning -> "جارٍ فحص مجلدات الألعاب..."
                            !initialized -> "تهيئة مكتبة الألعاب..."
                            selectedGame != null -> "اضغط لبدء اللعبة  •  اضغط مطولاً لعرض الخيارات"
                            else -> "أضف ألعاب PS2 إلى مكتبتك للبدء"
                        },
                        color = Color(0xFFD0DDF0), fontSize = 13.sp,
                        maxLines = 2, overflow = TextOverflow.Ellipsis,
                    )
                    Spacer(Modifier.height(18.dp))
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Surface(
                            modifier = Modifier.clip(RoundedCornerShape(5.dp)).combinedClickable(
                                onClick = { selectedGame?.let(onLaunch) ?: onOpenMenu() },
                                onLongClick = { selectedGame?.let(onDetails) },
                            ),
                            shape = RoundedCornerShape(5.dp), color = Color.White, shadowElevation = 8.dp,
                        ) {
                            Text(
                                if (selectedGame == null) "فتح القائمة" else "▶   ابدأ",
                                color = Color(0xFF0A1A35), fontSize = 14.sp,
                                fontWeight = FontWeight.Bold,
                                modifier = Modifier.padding(horizontal = 22.dp, vertical = 11.dp),
                            )
                        }
                        Spacer(Modifier.width(12.dp))
                        Text("${games.size} لعبة", color = Color(0xFFB8D5F5), fontSize = 12.sp)
                    }
                }

                if (selectedGame != null) {
                    Box(
                        Modifier.width(170.dp).height(224.dp).clip(RoundedCornerShape(8.dp))
                            .border(1.dp, Color.White.copy(alpha = 0.72f), RoundedCornerShape(8.dp))
                            .background(Color(0xFF13294B)),
                    ) {
                        GameCover(selectedGame, Modifier.fillMaxSize())
                    }
                } else {
                    Box(
                        Modifier.size(170.dp).clip(RoundedCornerShape(12.dp))
                            .background(Color.White.copy(alpha = 0.06f)),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text("PS2", color = Color(0xFF9CCBFF), fontSize = 38.sp,
                            fontWeight = FontWeight.Black)
                    }
                }
            }

            Column(Modifier.fillMaxWidth()) {
                Row(
                    Modifier.fillMaxWidth().padding(bottom = 12.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.SpaceBetween,
                ) {
                    Text("الألعاب", color = Color.White, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
                    Text(
                        if (games.isEmpty()) "لا توجد ألعاب" else "${safeIndex + 1} / ${games.size}",
                        color = Color(0xFFB5CDEB), fontSize = 11.sp,
                    )
                }

                if (games.isEmpty()) {
                    Surface(
                        modifier = Modifier.fillMaxWidth().height(112.dp).clickable(onClick = onOpenMenu),
                        color = Color.White.copy(alpha = 0.07f), shape = RoundedCornerShape(8.dp),
                        border = BorderStroke(1.dp, Color.White.copy(alpha = 0.14f)),
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            Text(
                                if (scanning) "جارٍ البحث عن الألعاب..." else "افتح القائمة لإضافة مجلد ألعاب",
                                color = Color.White, fontSize = 13.sp,
                            )
                        }
                    }
                } else {
                    val ribbonState = rememberLazyListState()
                    LaunchedEffect(safeIndex) {
                        ribbonState.animateScrollToItem(safeIndex.coerceAtLeast(0))
                    }
                    LazyRow(
                        state = ribbonState,
                        horizontalArrangement = Arrangement.spacedBy(14.dp),
                        contentPadding = PaddingValues(horizontal = 5.dp, vertical = 7.dp),
                        modifier = Modifier.fillMaxWidth().height(142.dp),
                    ) {
                        itemsIndexed(games, key = { _, game -> "ps4-${game.uri}" }) { index, game ->
                            val selected = index == safeIndex
                            Surface(
                                modifier = Modifier.width(112.dp).fillMaxSize()
                                    .graphicsLayer {
                                        val scale = if (selected) 1.06f else 1f
                                        scaleX = scale
                                        scaleY = scale
                                    }
                                    .combinedClickable(
                                        onClick = { onLaunch(game) },
                                        onLongClick = { onDetails(game) },
                                    ),
                                shape = RoundedCornerShape(7.dp), color = Color(0xFF10264A),
                                border = BorderStroke(
                                    if (selected) 2.dp else 1.dp,
                                    if (selected) Color.White else Color.White.copy(alpha = 0.22f),
                                ),
                                shadowElevation = if (selected) 12.dp else 2.dp,
                            ) {
                                GameCover(game, Modifier.fillMaxSize())
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun Ps4FunctionButton(glyph: String, label: String, onClick: () -> Unit) {
    Column(
        modifier = Modifier.clip(RoundedCornerShape(7.dp)).clickable(onClick = onClick)
            .background(Color.White.copy(alpha = 0.055f))
            .padding(horizontal = 12.dp, vertical = 7.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(glyph, color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.Medium)
        Text(label, color = Color(0xFFC4D7F0), fontSize = 9.sp, maxLines = 1)
    }
}
'''
HOME.write_text(source, encoding="utf-8")
print("CLAYKO PS4 Dynamic Menu dashboard installed.")
