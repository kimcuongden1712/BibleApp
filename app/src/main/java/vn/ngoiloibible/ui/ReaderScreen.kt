package vn.ngoiloibible.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.Bookmark
import androidx.compose.material.icons.outlined.BookmarkAdd
import androidx.compose.material.icons.outlined.ChevronLeft
import androidx.compose.material.icons.outlined.ChevronRight
import androidx.compose.material.icons.outlined.ExpandMore
import androidx.compose.material.icons.outlined.Close
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.flow.distinctUntilChanged
import vn.ngoiloibible.AppAction
import vn.ngoiloibible.UiState
import vn.ngoiloibible.core.ChapterNavigation
import vn.ngoiloibible.core.Reference

@Composable
internal fun ReaderScreen(
    state: UiState, list: LazyListState,
    onAction: (AppAction) -> Unit, onPicker: () -> Unit, onSaveVerse: () -> Unit, onAppearance: () -> Unit,
    onVerseSelect: (Reference) -> Unit,
) {
    val content = state.content ?: return
    val chapter = content.chapter(state.bookId, state.chapter)
    if (chapter == null) { EmptyMessage("Chưa thể mở chương", "Đoạn đã lưu không có trong nội dung trên máy.", "Chọn đoạn", onPicker); return }
    var unavailable by remember { mutableStateOf<String?>(null) }
    val previous = content.adjacentChapter(state.bookId, state.chapter, -1)
    val next = content.adjacentChapter(state.bookId, state.chapter, 1)
    fun navigate(target: ChapterNavigation) {
        when (target) {
            is ChapterNavigation.Available -> onAction(AppAction.OpenReference(target.chapter.verses.first().reference))
            is ChapterNavigation.Unavailable -> unavailable = "${target.book.displayName} ${target.chapter} chưa có trong gói nội dung trên máy."
            ChapterNavigation.Boundary -> Unit
        }
    }
    LaunchedEffect(list, chapter.bookId, chapter.number) {
        snapshotFlow { list.firstVisibleItemIndex }.distinctUntilChanged().collect { index ->
            chapter.verses.getOrNull((index - 2).coerceAtLeast(0))?.let { onAction(AppAction.RememberReading(it.reference)) }
        }
    }
    Column(Modifier.fillMaxSize().testTag("reader-screen")) {
        Row(Modifier.fillMaxWidth().padding(horizontal = 12.dp), verticalAlignment = Alignment.CenterVertically) {
            TextButton(onClick = onPicker, modifier = Modifier.weight(1f).heightIn(min = 48.dp).testTag("open-picker")) {
                Text("${chapter.displayBookName} ${chapter.number}", Modifier.weight(1f), style = MaterialTheme.typography.bodyLarge)
                Icon(Icons.Outlined.ExpandMore, contentDescription = null)
            }
            TextButton(onClick = onSaveVerse, modifier = Modifier.heightIn(min = 48.dp)) {
                Icon(Icons.Outlined.BookmarkAdd, contentDescription = null, modifier = Modifier.size(18.dp))
                Spacer(Modifier.width(4.dp)); Text("Lưu câu")
            }
            TextButton(onClick = onAppearance, modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp)) { Text("Aa", fontFamily = FontFamily.Serif, fontSize = 20.sp) }
        }
        HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
        LazyColumn(state = list, modifier = Modifier.weight(1f).fillMaxWidth().testTag("reading-content"), contentPadding = PaddingValues(20.dp)) {
            item(key = "title") {
                val prefixAlreadyContainsTitle = chapter.sections.any { section ->
                    section.beforeVerse == chapter.verses.first().reference.verse &&
                        section.title.lineSequence().any { it.trim() == chapter.title.trim() }
                }
                Text(if (prefixAlreadyContainsTitle || chapter.title == "${chapter.bookName} ${chapter.number}") "${chapter.displayBookName} ${chapter.number}" else chapter.title,
                    style = MaterialTheme.typography.headlineMedium, modifier = Modifier.padding(bottom = 16.dp).semantics { heading() })
            }
            // Retain this list item even when hidden: reading anchors count two header items.
            item(key = "hint") {
                if (!state.readingHintDismissed) Surface(
                    color = if (readerIsLight()) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surfaceVariant,
                    shape = MaterialTheme.shapes.small,
                    modifier = Modifier.fillMaxWidth().padding(bottom = 20.dp).testTag("reading-hint")) {
                    Row(Modifier.padding(start = 12.dp, top = 4.dp, bottom = 4.dp), verticalAlignment = Alignment.Top) {
                        Icon(Icons.Outlined.Bookmark, contentDescription = null,
                            tint = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(top = 12.dp).size(16.dp))
                        Text("Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”.", style = MaterialTheme.typography.bodyMedium,
                            fontSize = 13.sp, lineHeight = 19.5.sp,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.weight(1f).padding(start = 8.dp, top = 10.dp, bottom = 10.dp))
                        IconButton(onClick = { onAction(AppAction.DismissReadingHint) }) {
                            Icon(Icons.Outlined.Close, contentDescription = "Ẩn hướng dẫn lưu câu")
                        }
                    }
                }
            }
            items(chapter.verses, key = { it.reference.key }) { verse ->
                chapter.sections.filter { it.beforeVerse == verse.reference.verse }.forEach { section -> SectionHeading(section.title) }
                SelectionContainer {
                    Row(Modifier.fillMaxWidth().heightIn(min = 48.dp)
                        .clickable(onClickLabel = "Lưu dấu trang ${verse.displayAddress}") { onVerseSelect(verse.reference) }
                        .testTag("reader-verse-${verse.reference.key}")
                        .padding(bottom = 18.dp).semantics(mergeDescendants = true) {}) {
                        Text(verse.numberLabel, style = MaterialTheme.typography.labelSmall,
                            fontSize = (MaterialTheme.typography.labelSmall.fontSize.value + 1).sp,
                            fontWeight = FontWeight.Bold,
                            color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(top = 4.dp, end = 8.dp))
                        val within = chapter.sections.filter { it.withinVerse == verse.reference.verse }.map { section ->
                            section to (section.offset ?: (verse.text.indexOf('.') + 1).coerceAtLeast(0))
                        }.sortedBy { it.second }
                        Column(Modifier.weight(1f)) {
                            var start = 0
                            within.forEach { (section, offset) ->
                                if (offset > start) Text(verse.text.substring(start, offset), fontFamily = FontFamily.Serif, fontSize = state.fontSize.sp, lineHeight = (state.fontSize * 1.78f).sp)
                                SectionHeading(section.title)
                                start = offset
                            }
                            if (start < verse.text.length) Text(verse.text.substring(start), fontFamily = FontFamily.Serif, fontSize = state.fontSize.sp, lineHeight = (state.fontSize * 1.78f).sp)
                        }
                        if (verse.reference in state.bookmarks) Icon(Icons.Outlined.Bookmark, contentDescription = "Đã lưu",
                            tint = MaterialTheme.colorScheme.primary, modifier = Modifier.padding(start = 6.dp, top = 7.dp).size(16.dp))
                    }
                }
            }
        }
        HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
        Row(Modifier.fillMaxWidth().padding(horizontal = 8.dp, vertical = 2.dp), verticalAlignment = Alignment.CenterVertically) {
            TextButton(onClick = { navigate(previous) }, enabled = previous != ChapterNavigation.Boundary, modifier = Modifier.weight(1f).heightIn(min = 48.dp)) {
                Icon(Icons.Outlined.ChevronLeft, contentDescription = null); Text("Chương trước")
            }
            Text("Chương ${chapter.number}", style = MaterialTheme.typography.labelSmall,
                modifier = Modifier.padding(horizontal = 4.dp).testTag("current-chapter-navigation"))
            TextButton(onClick = { navigate(next) }, enabled = next != ChapterNavigation.Boundary, modifier = Modifier.weight(1f).heightIn(min = 48.dp)) {
                Text("Chương sau"); Icon(Icons.Outlined.ChevronRight, contentDescription = null)
            }
        }
    }
    unavailable?.let { detail -> AlertDialog(onDismissRequest = { unavailable = null }, title = { Text("Chưa thể mở chương") },
        text = { Text(detail) }, confirmButton = { TextButton(onClick = { unavailable = null; onPicker() }) { Text("Chọn đoạn khác") } },
        dismissButton = { TextButton(onClick = { unavailable = null }) { Text("Đóng") } }) }
}

@Composable
private fun SectionHeading(title: String) {
    Text(title, fontSize = 18.sp, fontWeight = FontWeight.Bold, lineHeight = 26.sp, color = MaterialTheme.colorScheme.primary,
        modifier = Modifier.padding(top = 20.dp, bottom = 12.dp).semantics { heading() })
}
