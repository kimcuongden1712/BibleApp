package vn.ngoiloibible.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.platform.LocalSoftwareKeyboardController
import vn.ngoiloibible.AppAction
import vn.ngoiloibible.UiState
import vn.ngoiloibible.core.BibleVerse
import vn.ngoiloibible.core.SearchResult
import vn.ngoiloibible.core.SearchHighlight

@Composable
@OptIn(ExperimentalLayoutApi::class)
internal fun SearchScreen(state: UiState, list: LazyListState, onAction: (AppAction) -> Unit) {
    val keyboard = LocalSoftwareKeyboardController.current
    Column(Modifier.fillMaxSize().testTag("search-screen")) {
        PageHeading("Tìm kiếm", "Tìm bằng địa chỉ hoặc những từ bạn nhớ.")
        OutlinedTextField(value = state.query, onValueChange = { onAction(AppAction.ChangeQuery(it)) },
            colors = readerFieldColors(),
            label = { Text("Địa chỉ hoặc từ khóa") }, placeholder = { Text("STK 1:1 hoặc ban đầu") },
            singleLine = true, leadingIcon = { Icon(Icons.Outlined.Search, contentDescription = null) },
            keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
            keyboardActions = KeyboardActions(onSearch = { onAction(AppAction.SubmitSearch); keyboard?.hide() },
                onDone = { onAction(AppAction.SubmitSearch); keyboard?.hide() }),
            trailingIcon = if (state.query.isNotEmpty()) {
                { IconButton(onClick = { onAction(AppAction.ChangeQuery("")) }, modifier = Modifier.testTag("clear-search")) {
                    Icon(Icons.Outlined.Close, contentDescription = "Xóa tìm kiếm")
                } }
            } else null,
            modifier = Modifier.fillMaxWidth().padding(horizontal = 20.dp).testTag("search-input"))
        Row(Modifier.fillMaxWidth().heightIn(min = 48.dp).toggleable(value = state.ignoreAccents, role = Role.Checkbox, onValueChange = { onAction(AppAction.ToggleAccents(it)) }).padding(horizontal = 16.dp), verticalAlignment = Alignment.CenterVertically) {
            Checkbox(checked = state.ignoreAccents, onCheckedChange = null)
            Text("Tìm không dấu", style = MaterialTheme.typography.bodyMedium)
        }
        HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
        when (val result = state.searchResult) {
            SearchResult.EmptyQuery -> Column(Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                if (state.searchHistory.isNotEmpty()) {
                Text("GỢI Ý TÌM KIẾM", style = MaterialTheme.typography.labelSmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(start = 20.dp, top = 20.dp, bottom = 8.dp))
                FlowRow(Modifier.fillMaxWidth().padding(horizontal = 20.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    state.searchHistory.forEach { query ->
                        SuggestionChip(onClick = { onAction(AppAction.UseSearchHistory(query)) }, label = { Text(query) },
                            colors = readerSuggestionColors(),
                            modifier = Modifier.testTag("search-suggestion-$query"))
                    }
                }
                }
                EmptyMessage("Một câu bạn đang tìm", "Nhập địa chỉ như “STK 1:1” hoặc vài từ bạn nhớ.")
            }
            is SearchResult.Matches -> {
                if (result.verses.isEmpty()) EmptyMessage("Chưa tìm thấy câu phù hợp", if (state.ignoreAccents) "Thử từ khóa khác hoặc kiểm tra chính tả." else "Thử bật tìm không dấu hoặc đổi từ khóa.")
                else LazyColumn(state = list, modifier = Modifier.fillMaxSize(), contentPadding = PaddingValues(horizontal = 20.dp, vertical = 12.dp)) {
                    item { Text("${result.verses.size} kết quả", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(bottom = 8.dp)) }
                    items(result.verses, key = { it.reference.key }) {
                        VerseResult(it, query = state.query, ignoreAccents = state.ignoreAccents,
                            onClick = { onAction(AppAction.OpenReference(it.reference)) })
                    }
                }
            }
            is SearchResult.InvalidReference -> EmptyMessage("Kiểm tra địa chỉ", result.message)
            is SearchResult.UnavailableChapter -> EmptyMessage("Chưa thể mở chương", "${result.book.displayName} ${result.chapter} chưa có trong gói nội dung. Chưa có kết quả thay thế.")
            is SearchResult.AmbiguousBooks -> LazyColumn(state = list, modifier = Modifier.fillMaxSize(), contentPadding = PaddingValues(20.dp)) {
                item { Text("Tên viết tắt này có thể chỉ nhiều sách. Bạn muốn mở sách nào?", style = MaterialTheme.typography.bodyLarge, modifier = Modifier.padding(bottom = 12.dp)) }
                items(result.books, key = { it.id }) { book ->
                    ListItem(headlineContent = { Text(book.displayName) }, trailingContent = { Icon(Icons.Outlined.ChevronRight, null) },
                        colors = readerListColors(),
                        modifier = Modifier.clickable { onAction(AppAction.ChangeQuery("${book.displayName} ${result.chapter}:${result.verse}")) })
                }
            }
        }
    }
}

@Composable
internal fun SavedScreen(state: UiState, onAction: (AppAction) -> Unit) {
    val references = state.bookmarks.toList().asReversed()
    Column(Modifier.fillMaxSize().testTag("saved-screen")) {
        PageHeading("Đã lưu", "Mở lại những câu bạn muốn ghi nhớ.")
        if (references.isEmpty()) EmptyMessage("Giữ lại một lời ý nghĩa", "Trong màn Đọc, chọn Lưu câu và số câu để thêm dấu trang.", "Bắt đầu đọc") { onAction(AppAction.SelectTab("reader")) }
        else LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(horizontal = 20.dp)) {
            item { Text("${references.size} dấu trang · Lưu trên thiết bị", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(bottom = 12.dp)) }
            items(references, key = { it.key }) { reference ->
                val verse = state.content?.verse(reference)
                val address = verse?.displayAddress ?: "${state.content?.book(reference.bookId)?.displayName ?: reference.bookId} ${reference.chapter}:${reference.verse}"
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(Modifier.weight(1f)) {
                        if (verse != null) VerseResult(verse, onClick = { onAction(AppAction.OpenReference(reference)) })
                        else Column(Modifier.fillMaxWidth().padding(vertical = 16.dp)) {
                            Text(address, color = MaterialTheme.colorScheme.primary, style = MaterialTheme.typography.titleSmall)
                            Spacer(Modifier.height(8.dp))
                            Text("Chưa có trong gói nội dung. Dấu trang này vẫn được giữ lại.", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(16.dp)); HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
                        }
                    }
                    IconButton(onClick = { onAction(AppAction.RemoveBookmark(reference)) }) { Icon(Icons.Outlined.BookmarkRemove, contentDescription = "Bỏ dấu trang $address") }
                }
            }
        }
    }
}

@Composable
private fun VerseResult(verse: BibleVerse, query: String = "", ignoreAccents: Boolean = true, onClick: () -> Unit) {
    val highlighted = remember(verse.text, query, ignoreAccents) { searchHighlightedText(verse.text, query, ignoreAccents) }
    Column(Modifier.fillMaxWidth().clickable(onClick = onClick).padding(vertical = 16.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(verse.displayAddress, Modifier.weight(1f), color = MaterialTheme.colorScheme.primary, style = MaterialTheme.typography.titleSmall)
            Icon(Icons.Outlined.ChevronRight, contentDescription = null)
        }
        Spacer(Modifier.height(8.dp)); Text(highlighted, fontFamily = FontFamily.Serif, fontSize = 18.sp, lineHeight = 30.sp,
            modifier = Modifier.testTag("verse-result-text-${verse.reference.key}"))
        Spacer(Modifier.height(16.dp)); HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
    }
}

/** Styling changes presentation only; text and reference remain exactly as supplied. */
internal fun searchHighlightedText(text: String, query: String, ignoreAccents: Boolean): AnnotatedString = buildAnnotatedString {
    append(text)
    SearchHighlight.ranges(text, query, ignoreAccents).forEach { match ->
        addStyle(SpanStyle(background = Color(0xFFFFE38A), color = Color(0xFF1F2A20), fontWeight = FontWeight.Bold),
            match.start, match.endExclusive)
    }
}

@Composable
internal fun SettingsScreen(state: UiState, onSheet: (ReaderSheet) -> Unit, onDelete: () -> Unit) {
    Column(Modifier.fillMaxSize().testTag("settings-screen")) {
        PageHeading("Cài đặt", "Không gian đọc theo cách của bạn.")
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp)) {
            SettingsLabel("TRẢI NGHIỆM ĐỌC")
            SettingRow("Hiển thị", "${state.fontSize.toInt()} · ${when (state.theme) { "dark" -> "Giao diện tối"; "light" -> "Giao diện sáng"; else -> "Theo hệ thống" }}", Icons.Outlined.TextFields) { onSheet(ReaderSheet.Appearance) }
            SettingsLabel("DỮ LIỆU & THÔNG TIN")
            SettingRow("Dữ liệu cá nhân", "Dấu trang được lưu trên thiết bị", Icons.Outlined.Shield) { onSheet(ReaderSheet.Privacy) }
            SettingRow("Góp ý", "Cùng cải tiến Ngôi lời mỗi ngày", Icons.Outlined.ChatBubbleOutline) { onSheet(ReaderSheet.Feedback) }
            SettingRow("Về Ngôi lời", "Bible Kinh Thánh", Icons.Outlined.Info) { onSheet(ReaderSheet.About) }
            SettingRow("Xóa dữ liệu cá nhân", "Xóa dấu trang, vị trí đọc và lịch sử tìm kiếm", Icons.Outlined.DeleteOutline, onDelete)
            state.footerVerse?.let { verse ->
                Column(Modifier.fillMaxWidth().padding(vertical = 28.dp).testTag("settings-verse"), horizontalAlignment = Alignment.CenterHorizontally) {
                    HorizontalDivider(Modifier.width(32.dp), color = MaterialTheme.colorScheme.outlineVariant)
                    Spacer(Modifier.height(18.dp))
                    Text(verse.text, fontFamily = FontFamily.Serif, fontSize = 18.sp, lineHeight = 30.sp, textAlign = TextAlign.Center, color = MaterialTheme.colorScheme.primary)
                    Spacer(Modifier.height(10.dp)); Text(verse.displayAddress, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
                        modifier = Modifier.testTag("settings-verse-address"))
                }
            }
        }
    }
}

@Composable
private fun SettingRow(title: String, detail: String, icon: ImageVector, onClick: () -> Unit) {
    Column {
        Row(Modifier.fillMaxWidth().heightIn(min = 74.dp).clickable(onClick = onClick).padding(vertical = 12.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            Icon(icon, contentDescription = null, tint = MaterialTheme.colorScheme.primary)
            Column(Modifier.weight(1f)) { Text(title, style = MaterialTheme.typography.bodyLarge); Text(detail, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant) }
            Icon(Icons.Outlined.ChevronRight, contentDescription = null, tint = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
    }
}

@Composable
private fun SettingsLabel(text: String) { Text(text, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(top = 20.dp, bottom = 8.dp)) }

@Composable
private fun PageHeading(title: String, subtitle: String) {
    Column(Modifier.padding(horizontal = 20.dp, vertical = 16.dp)) {
        Text(title, style = MaterialTheme.typography.headlineLarge, modifier = Modifier.semantics { heading() })
        Spacer(Modifier.height(5.dp)); Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
    }
}
