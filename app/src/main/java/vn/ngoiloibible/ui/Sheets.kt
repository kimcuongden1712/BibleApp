package vn.ngoiloibible.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.lazy.grid.rememberLazyGridState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import vn.ngoiloibible.AppAction
import vn.ngoiloibible.UiState
import vn.ngoiloibible.core.BibleContent
import vn.ngoiloibible.core.BibleSearch
import vn.ngoiloibible.core.BibleVerse
import vn.ngoiloibible.core.Reference

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun ModalFrame(title: String, onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true)
    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = sheetState,
        scrimColor = readerSheetScrim(),
        containerColor = MaterialTheme.colorScheme.background, dragHandle = { BottomSheetDefaults.DragHandle() }) {
        Column(Modifier.fillMaxWidth().heightIn(max = (LocalConfiguration.current.screenHeightDp * .86f).dp)
            .imePadding().padding(start = 20.dp, end = 20.dp, bottom = 20.dp).testTag("modal-content")) {
            Row(Modifier.fillMaxWidth().padding(bottom = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(title, style = MaterialTheme.typography.headlineSmall, modifier = Modifier.weight(1f).semantics { heading() })
                IconButton(onClick = onDismiss) { Icon(Icons.Outlined.Close, contentDescription = "Đóng") }
            }
            content()
        }
    }
}

@Composable
internal fun BookPicker(content: BibleContent, currentBook: String, currentChapter: Int, onDismiss: () -> Unit, onOpen: (Reference) -> Unit) {
    // PO requested the book-search entry screen; chapter selection follows it.
    var step by remember { mutableIntStateOf(0) }
    var bookId by remember { mutableStateOf(currentBook) }
    var chapterNumber by remember { mutableIntStateOf(currentChapter) }
    var filter by remember { mutableStateOf("") }
    var unavailable by remember { mutableStateOf<String?>(null) }
    val book = content.book(bookId) ?: content.books.first()
    val chapter = content.chapter(book.id, chapterNumber)
    ModalFrame(when (step) { 0 -> "Chọn đoạn"; 1 -> "Chọn chương"; else -> "Chọn câu" }, onDismiss) {
        if (step > 0) TextButton(onClick = { step-- }, modifier = Modifier.heightIn(min = 48.dp)) {
            Icon(Icons.Outlined.ChevronLeft, contentDescription = null)
            Text(if (step == 1) "Chọn sách khác" else "Chọn chương khác")
        }
        Row(Modifier.fillMaxWidth().padding(bottom = 16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf("Sách", "Chương", "Câu").forEachIndexed { index, label ->
                val active = step == index
                Row(Modifier.weight(1f).testTag("picker-step-$index"), verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    Surface(shape = androidx.compose.foundation.shape.CircleShape,
                        color = if (active) MaterialTheme.colorScheme.primary else if (readerIsLight()) MaterialTheme.colorScheme.background else MaterialTheme.colorScheme.surfaceVariant,
                        border = if (!active && readerIsLight()) androidx.compose.foundation.BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant) else null) {
                        Box(Modifier.size(26.dp), contentAlignment = Alignment.Center) {
                            Text("${index + 1}", fontWeight = FontWeight.Bold, style = MaterialTheme.typography.labelLarge)
                        }
                    }
                    Text(label, style = MaterialTheme.typography.labelLarge,
                        fontWeight = if (active) FontWeight.Bold else FontWeight.Normal,
                        color = if (active) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
        }
        when (step) {
            0 -> {
                OutlinedTextField(value = filter, onValueChange = { filter = it }, label = { Text("Tìm tên sách") }, singleLine = true,
                    colors = readerFieldColors(),
                    leadingIcon = { Icon(Icons.Outlined.Search, null) }, modifier = Modifier.fillMaxWidth().padding(bottom = 12.dp).testTag("book-filter"))
                val matches = content.books.filter { BibleSearch.normalize(it.displayName, true).contains(BibleSearch.normalize(filter.trim(), true)) }
                LazyColumn(Modifier.fillMaxWidth().weight(1f, fill = false)) {
                    if (matches.isEmpty()) item { Text("Chưa tìm thấy sách. Thử tên đầy đủ hoặc không dấu.", Modifier.padding(vertical = 16.dp)) }
                    items(matches, key = { it.id }) { candidate ->
                        ListItem(headlineContent = { Text(candidate.displayName) }, supportingContent = { Text("${candidate.chapterCount} chương") },
                            colors = readerListColors(),
                            trailingContent = { Icon(if (candidate.id == currentBook) Icons.Outlined.Check else Icons.Outlined.ChevronRight, null) },
                            modifier = Modifier.clickable { bookId = candidate.id; chapterNumber = if (candidate.id == currentBook) currentChapter else 1; step = 1 })
                    }
                }
            }
            1 -> {
                Text("${book.displayName} · ${book.chapterCount} chương", style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(bottom = 12.dp))
                NumberGrid((1..book.chapterCount).toList(), chapterNumber, "Chương", Modifier.weight(1f, fill = false)) { number ->
                    if (content.chapter(book.id, number) == null) unavailable = "${book.displayName} $number chưa có trong gói nội dung. Không có đoạn thay thế."
                    else { chapterNumber = number; step = 2 }
                }
            }
            else -> {
                Text("${book.displayName} $chapterNumber", style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(bottom = 12.dp))
                NumberGrid(chapter?.verses.orEmpty().map { it.reference.verse }, null, "Câu", Modifier.weight(1f, fill = false),
                    chapter?.verses.orEmpty().associate { it.reference.verse to it.numberLabel }) { onOpen(Reference(book.id, chapterNumber, it)) }
            }
        }
    }
    unavailable?.let { message -> AlertDialog(onDismissRequest = { unavailable = null }, title = { Text("Chưa thể mở chương") },
        text = { Text(message) }, confirmButton = { TextButton(onClick = { unavailable = null }) { Text("Chọn chương khác") } }) }
}

@Composable
internal fun ChooseVerse(state: UiState, onDismiss: () -> Unit, onSelect: (Reference) -> Unit) {
    val chapter = state.content?.chapter(state.bookId, state.chapter) ?: return
    ModalFrame("Chọn câu để lưu", onDismiss) {
        Text("${chapter.displayBookName} ${chapter.number}. Chọn số câu để xem nội dung và lưu dấu trang.", style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(bottom = 16.dp))
        NumberGrid(chapter.verses.map { it.reference.verse }, null, "Chọn câu", Modifier.weight(1f, fill = false),
            chapter.verses.associate { it.reference.verse to it.numberLabel }) { onSelect(Reference(chapter.bookId, chapter.number, it)) }
    }
}

@Composable
private fun NumberGrid(numbers: List<Int>, selected: Int?, label: String, modifier: Modifier = Modifier, labels: Map<Int, String> = emptyMap(), onSelect: (Int) -> Unit) {
    val columns = when { LocalDensity.current.fontScale > 1.5f -> 3; LocalConfiguration.current.screenWidthDp < 350 -> 4; else -> 5 }
    val selectedIndex = numbers.indexOf(selected).coerceAtLeast(0)
    val initialItem = ((selectedIndex / columns - 1).coerceAtLeast(0) * columns)
    val gridState = rememberLazyGridState(initialFirstVisibleItemIndex = initialItem)
    LaunchedEffect(selected, columns) {
        if (selected != null) gridState.scrollToItem(initialItem)
    }
    LazyVerticalGrid(state = gridState, columns = GridCells.Fixed(columns), modifier = modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp), contentPadding = PaddingValues(bottom = 12.dp)) {
        items(numbers, key = { it }) { number ->
            val display = labels[number] ?: number.toString()
            if (number == selected) Button(onClick = { onSelect(number) }, contentPadding = PaddingValues(4.dp), modifier = Modifier.heightIn(min = 48.dp).semantics { contentDescription = "$label $display, đang chọn" }) { Text(display) }
            else OutlinedButton(onClick = { onSelect(number) }, contentPadding = PaddingValues(4.dp), modifier = Modifier.heightIn(min = 48.dp).semantics { contentDescription = "$label $display" }) { Text(display) }
        }
    }
}

@Composable
internal fun VerseSheet(verse: BibleVerse, saved: Boolean, storageError: String?, onDismiss: () -> Unit, onRetry: () -> Unit, onSave: () -> Unit) {
    ModalFrame(verse.displayAddress, onDismiss) {
        Column(Modifier.weight(1f, fill = false).verticalScroll(rememberScrollState())) {
            Text(verse.text, fontFamily = FontFamily.Serif, fontSize = 21.sp, lineHeight = 36.sp, modifier = Modifier.padding(bottom = 20.dp))
            storageError?.let { StorageFailure(it, onRetry) }
        }
        Button(onClick = onSave, modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp).testTag("save-selected-verse")) {
            Icon(if (saved) Icons.Outlined.BookmarkRemove else Icons.Outlined.BookmarkAdd, contentDescription = null)
            Spacer(Modifier.width(8.dp)); Text(if (saved) "Bỏ dấu trang" else "Lưu dấu trang")
        }
    }
}

@Composable
internal fun AppearanceSheet(state: UiState, onAction: (AppAction) -> Unit, onDismiss: () -> Unit) {
    var fontSize by remember(state.fontSize) { mutableFloatStateOf(state.fontSize) }
    ModalFrame("Hiển thị", onDismiss) {
        Column(Modifier.weight(1f, fill = false).verticalScroll(rememberScrollState())) {
            Text("Dễ đọc hơn, theo cách của bạn.", style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(bottom = 16.dp))
            Surface(color = MaterialTheme.colorScheme.surface, shape = MaterialTheme.shapes.medium,
                border = androidx.compose.foundation.BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant)) {
                Column(Modifier.padding(16.dp)) {
                    Text("Ban đầu, Đức Chúa Trời sáng tạo trời và đất.", fontFamily = FontFamily.Serif, fontSize = fontSize.sp, lineHeight = (fontSize * 1.78f).sp)
                    Spacer(Modifier.height(10.dp)); Text("SÁNG THẾ KÝ (STK) 1:1", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            Row(Modifier.fillMaxWidth().padding(top = 20.dp), horizontalArrangement = Arrangement.SpaceBetween) { Text("Cỡ chữ"); Text("${fontSize.toInt()} sp") }
            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                TextButton(onClick = { fontSize = (fontSize - 1).coerceAtLeast(16f); onAction(AppAction.ChangeFont(fontSize)) },
                    enabled = fontSize > 16f, modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp).semantics { contentDescription = "Giảm cỡ chữ" }) { Text("A−") }
                Slider(value = fontSize, onValueChange = { fontSize = it }, onValueChangeFinished = { onAction(AppAction.ChangeFont(fontSize)) }, valueRange = 16f..40f, steps = 23,
                    modifier = Modifier.weight(1f).semantics { contentDescription = "Cỡ chữ đọc" })
                TextButton(onClick = { fontSize = (fontSize + 1).coerceAtMost(40f); onAction(AppAction.ChangeFont(fontSize)) },
                    enabled = fontSize < 40f, modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp).semantics { contentDescription = "Tăng cỡ chữ" }) { Text("A+") }
            }
            Text("Giao diện", modifier = Modifier.padding(top = 12.dp, bottom = 8.dp))
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf(Triple("light", "Sáng", Icons.Outlined.LightMode), Triple("dark", "Tối", Icons.Outlined.DarkMode),
                    Triple("system", "Theo máy", Icons.Outlined.DesktopWindows)).forEach { (id, title, glyph) ->
                    val selected = state.theme == id
                    Surface(Modifier.weight(1f), shape = MaterialTheme.shapes.medium,
                        color = if (selected) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surface,
                        border = androidx.compose.foundation.BorderStroke(if (selected) 2.dp else 1.dp,
                            if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant)) {
                        Column(Modifier.fillMaxWidth().heightIn(min = 88.dp).selectable(selected = selected, role = Role.RadioButton,
                            onClick = { onAction(AppAction.ChangeTheme(id)) }).padding(8.dp),
                            horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterVertically)) {
                            Icon(glyph, contentDescription = null); Text(title, style = MaterialTheme.typography.bodyMedium)
                        }
                    }
                }
            }
            state.storageError?.let { StorageFailure(it, { onAction(AppAction.RetrySave) }) }
            Spacer(Modifier.height(16.dp))
        }
        Button(onClick = onDismiss, modifier = Modifier.fillMaxWidth().heightIn(min = 48.dp)) {
            Text("Xong"); Spacer(Modifier.width(8.dp)); Icon(Icons.Outlined.Check, contentDescription = null)
        }
    }
}

@Composable
internal fun InformationSheet(title: String, paragraphs: List<String>, link: Pair<String, String>? = null, onDismiss: () -> Unit) {
    val uriHandler = LocalUriHandler.current
    val context = LocalContext.current
    ModalFrame(title, onDismiss) {
        Column(Modifier.weight(1f, fill = false).verticalScroll(rememberScrollState())) {
            paragraphs.forEach { Text(it, style = MaterialTheme.typography.bodyLarge, modifier = Modifier.padding(bottom = 16.dp)) }
            link?.let { (label, url) ->
                TextButton(onClick = {
                    try {
                        uriHandler.openUri(url)
                    } catch (_: android.content.ActivityNotFoundException) {
                        android.widget.Toast.makeText(context, "Không tìm thấy trình duyệt để mở chính sách.", android.widget.Toast.LENGTH_LONG).show()
                    }
                }, modifier = Modifier.testTag("privacy-policy-link")) { Text(label) }
            }
        }
    }
}

@Composable
internal fun FeedbackSheet(onDismiss: () -> Unit) {
    InformationSheet("Góp ý", listOf(
        "Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com"
    ), onDismiss = onDismiss)
}
