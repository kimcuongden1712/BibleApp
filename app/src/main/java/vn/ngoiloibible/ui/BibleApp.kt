package vn.ngoiloibible.ui

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.BookmarkBorder
import androidx.compose.material.icons.outlined.MenuBook
import androidx.compose.material.icons.outlined.Search
import androidx.compose.material.icons.outlined.Tune
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import vn.ngoiloibible.AppAction
import vn.ngoiloibible.UiState
import vn.ngoiloibible.core.Reference

internal enum class ReaderSheet { Picker, SaveVerse, Appearance, Feedback, Privacy, About }

@Composable
fun BibleApp(state: UiState, onAction: (AppAction) -> Unit) {
    NgoiLoiTheme(state.theme) {
        var sheet by remember { mutableStateOf<ReaderSheet?>(null) }
        var selectedVerse by remember { mutableStateOf<Reference?>(null) }
        var expectedBookmark by remember { mutableStateOf<Pair<Reference, Boolean>?>(null) }
        var showDelete by remember { mutableStateOf(false) }
        var jumpToken by remember { mutableIntStateOf(0) }
        var requestedJump by remember { mutableStateOf<Reference?>(null) }
        val readingList = rememberLazyListState()
        val searchList = rememberLazyListState()
        val snackbar = remember { SnackbarHostState() }
        val act: (AppAction) -> Unit = { action ->
            if (action is AppAction.OpenReference) { requestedJump = action.reference; jumpToken++ }
            if (action == AppAction.ClearPersonalData) { requestedJump = state.content?.initialReference(); jumpToken++ }
            onAction(action)
        }
        LaunchedEffect(state.content, state.bookId, state.chapter, jumpToken) {
            val content = state.content ?: return@LaunchedEffect
            val requested = requestedJump ?: Reference(state.bookId, state.chapter, state.verse)
            val target = content.verse(requested)?.reference ?: requested
            val chapter = content.chapter(target) ?: return@LaunchedEffect
            val index = chapter.verses.indexOfFirst { it.reference == target }.coerceAtLeast(0)
            readingList.scrollToItem(if (index == 0) 0 else index + 2)
            requestedJump = null
        }
        LaunchedEffect(state.query, state.ignoreAccents) { searchList.scrollToItem(0) }
        LaunchedEffect(state.notice) {
            state.notice?.let { snackbar.showSnackbar(it); onAction(AppAction.DismissNotice) }
        }
        LaunchedEffect(state.bookmarks, expectedBookmark) {
            expectedBookmark?.let { (ref, shouldBeSaved) ->
                if ((ref in state.bookmarks) == shouldBeSaved) { selectedVerse = null; expectedBookmark = null }
            }
        }
        Scaffold(
            containerColor = MaterialTheme.colorScheme.background,
            snackbarHost = { SnackbarHost(snackbar) },
            topBar = { BrandHeader() },
            bottomBar = {
                NavigationBar(containerColor = MaterialTheme.colorScheme.surface, tonalElevation = if (readerIsLight()) 0.dp else 3.dp) {
                    listOf(
                        Triple("reader", "Đọc", Icons.Outlined.MenuBook),
                        Triple("search", "Tìm kiếm", Icons.Outlined.Search),
                        Triple("saved", "Đã lưu", Icons.Outlined.BookmarkBorder),
                        Triple("settings", "Cài đặt", Icons.Outlined.Tune),
                    ).forEach { (id, label, image) ->
                        NavigationBarItem(selected = state.tab == id,
                            colors = readerNavigationColors(),
                            onClick = { act(AppAction.SelectTab(id)) },
                            icon = { Icon(image, contentDescription = null) },
                            label = { Text(label, style = MaterialTheme.typography.labelSmall) },
                            modifier = Modifier.testTag("tab-$id"))
                    }
                }
            },
        ) { padding ->
            Column(Modifier.fillMaxSize().padding(padding)) {
                if (state.storageError != null && sheet == null && selectedVerse == null) {
                    StorageFailure(state.storageError, { act(AppAction.RetrySave) }, { act(AppAction.DismissStorageError) })
                }
                when {
                    state.loading -> Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { CircularProgressIndicator() }
                    state.error != null || state.content == null -> EmptyMessage("Chưa thể mở nội dung", state.error ?: "Không tìm thấy gói nội dung trên máy.", "Thử lại") { act(AppAction.RetryLoad) }
                    state.tab == "search" -> SearchScreen(state, searchList, act)
                    state.tab == "saved" -> SavedScreen(state, act)
                    state.tab == "settings" -> SettingsScreen(state, { sheet = it }, { showDelete = true })
                    else -> ReaderScreen(state, readingList, act, { sheet = ReaderSheet.Picker }, { sheet = ReaderSheet.SaveVerse }, { sheet = ReaderSheet.Appearance }, { selectedVerse = it })
                }
            }
        }
        if (state.content != null) {
            when (sheet) {
                ReaderSheet.Picker -> BookPicker(state.content, state.bookId, state.chapter,
                    onDismiss = { sheet = null }, onOpen = { sheet = null; act(AppAction.OpenReference(it)) })
                ReaderSheet.SaveVerse -> ChooseVerse(state, onDismiss = { sheet = null }, onSelect = { sheet = null; selectedVerse = it })
                ReaderSheet.Appearance -> AppearanceSheet(state, act) { sheet = null }
                ReaderSheet.Feedback -> FeedbackSheet { sheet = null }
                ReaderSheet.Privacy -> InformationSheet("Dữ liệu của bạn", listOf(
                    "Dấu trang, vị trí đọc, cài đặt và tối đa 3 lịch sử tìm kiếm được lưu trên thiết bị này khi lưu thành công.",
                    "Không cần tài khoản để đọc. Khi gỡ ứng dụng hoặc đổi thiết bị, dữ liệu cục bộ có thể không được khôi phục.",
                    "Ứng dụng không có form góp ý và không tự gửi dữ liệu. Mục Góp ý chỉ hiển thị địa chỉ email để bạn tự liên hệ bên ngoài ứng dụng.",
                ), link = "Chính sách quyền riêng tư (mở trình duyệt)" to "https://sites.google.com/view/dev7jobs-ngoi-loi/home") { sheet = null }
                ReaderSheet.About -> InformationSheet("Về Ngôi lời", listOf(
                    "Ngôi lời: Bible Kinh Thánh",
                    "Đừng để ai lừa dối anh em bằng bất cứ giá nào, vì sự bội đạo phải đến trước và người gian ác, đứa con của sự hủy diệt, phải xuất hiện - 2 Tê 2:1~3",
                    "Bản phát triển là ứng dụng giúp bạn tránh xa sự bội đạo, vì sự hủy diệt sẽ xảy ra khiến bạn không thể tưởng tượng được, liệu bạn có thể vượt qua để đón nhận sự cứu rỗi?",
                )) { sheet = null }
                null -> Unit
            }
            selectedVerse?.let { ref ->
                state.content.verse(ref)?.let { verse ->
                    VerseSheet(verse, ref in state.bookmarks, state.storageError,
                        onDismiss = { selectedVerse = null; expectedBookmark = null },
                        onRetry = { act(AppAction.RetrySave) },
                        onSave = {
                            val removing = ref in state.bookmarks
                            expectedBookmark = ref to !removing
                            act(if (removing) AppAction.RemoveBookmark(ref) else AppAction.SaveBookmark(ref))
                        })
                }
            }
        }
        if (showDelete) AlertDialog(onDismissRequest = { showDelete = false },
            title = { Text("Xóa dữ liệu cá nhân?") },
            text = { Text("Dấu trang, vị trí đọc và lịch sử tìm kiếm trên thiết bị này sẽ bị xóa. Nội dung Kinh Thánh được giữ lại.") },
            dismissButton = { TextButton(onClick = { showDelete = false }) { Text("Giữ lại") } },
            confirmButton = { TextButton(onClick = { showDelete = false; act(AppAction.ClearPersonalData) }) { Text("Xóa dữ liệu", color = MaterialTheme.colorScheme.error) } })
    }
}

@Composable
private fun BrandHeader() {
    Row(Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 20.dp, vertical = 12.dp),
        horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text("Ngôi lời.", fontFamily = FontFamily.Serif, fontSize = 24.sp, color = MaterialTheme.colorScheme.primary)
            Text("Kinh Thánh tiếng Việt", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Surface(color = MaterialTheme.colorScheme.primaryContainer, shape = MaterialTheme.shapes.small) {
            Text("Bản nội bộ", Modifier.padding(horizontal = 10.dp, vertical = 7.dp),
                style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onPrimaryContainer)
        }
    }
}

@Composable
internal fun StorageFailure(message: String, onRetry: () -> Unit, onDismiss: (() -> Unit)? = null) {
    Surface(color = MaterialTheme.colorScheme.errorContainer, modifier = Modifier.fillMaxWidth().semantics { liveRegion = LiveRegionMode.Assertive }) {
        Column(Modifier.padding(16.dp)) {
            Text(message, color = MaterialTheme.colorScheme.onErrorContainer, style = MaterialTheme.typography.bodyMedium)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                TextButton(onClick = onRetry) { Text("Thử lưu lại") }
                onDismiss?.let { TextButton(onClick = it) { Text("Đóng") } }
            }
        }
    }
}

@Composable
internal fun EmptyMessage(title: String, detail: String, action: String? = null, onClick: () -> Unit = {}) {
    Column(Modifier.fillMaxSize().padding(28.dp), verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
        Text(title, style = MaterialTheme.typography.headlineSmall)
        Spacer(Modifier.height(12.dp))
        Text(detail, style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
        action?.let { Spacer(Modifier.height(20.dp)); OutlinedButton(onClick = onClick, modifier = Modifier.heightIn(min = 48.dp)) { Text(it) } }
    }
}
