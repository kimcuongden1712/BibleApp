package vn.ngoiloibible

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import vn.ngoiloibible.core.BibleSearch
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.core.SearchHistory
import vn.ngoiloibible.data.PersonalState
import vn.ngoiloibible.data.PersonalStateStore
import vn.ngoiloibible.data.BibleContentLoader

class BibleViewModel(application: Application) : AndroidViewModel(application) {
    private val mutableState = MutableStateFlow(UiState())
    val state = mutableState.asStateFlow()
    private var search: BibleSearch? = null
    private var store: PersonalStateStore? = null
    private var personal: PersonalState? = null
    private var pending: (() -> Unit)? = null
    private var pendingWrite = false
    private var readFailed = false
    private var positionJob: Job? = null
    private var searchJob: Job? = null
    private val writes = Mutex()

    init { load() }

    private fun load(): Job = viewModelScope.launch {
        mutableState.update { it.copy(loading = true, error = null) }
        val content = runCatching { withContext(Dispatchers.IO) { BibleContentLoader(getApplication<Application>().assets).load() } }
        content.onFailure {
            mutableState.update { it.copy(loading = false, error = "Không thể mở dữ liệu Kinh Thánh. Hãy kiểm tra bản cài hoặc thử lại.") }
        }.onSuccess { bible ->
            search = withContext(Dispatchers.Default) { BibleSearch(bible) }
            val storage = PersonalStateStore(getApplication<Application>().noBackupFilesDir, bible.editionId)
            store = storage
            val restored = runCatching { withContext(Dispatchers.IO) { storage.read() } }
            readFailed = restored.isFailure
            val saved = restored.getOrElse { PersonalState(bible.editionId) }
            personal = saved
            val unresolved = saved.position?.takeUnless { bible.contains(it) }
            val initial = saved.position?.let { bible.verse(it)?.reference } ?: bible.initialReference()
            if (unresolved != null) personal = saved.copy(unresolvedPosition = unresolved)
            mutableState.value = UiState(content = bible, loading = false, bookId = initial.bookId,
                chapter = initial.chapter, verse = initial.verse, bookmarks = saved.bookmarks,
                fontSize = saved.fontSize, theme = saved.theme, ignoreAccents = saved.ignoreAccents,
                searchHistory = saved.searchHistory,
                readingHintDismissed = saved.readingHintDismissed,
                footerVerse = mutableState.value.footerVerse ?: bible.randomVerse(),
                storageError = if (readFailed) "Chưa đọc được dữ liệu cá nhân. Dữ liệu cũ được giữ; hãy thử đọc lại trước khi lưu thay đổi." else null,
                notice = if (unresolved != null) "Vị trí đọc trước chưa có trong gói nội dung. Tham chiếu cũ được giữ lại; bạn có thể chọn đoạn khác." else null)
            if (readFailed) pending = { load() }
        }
    }

    fun dispatch(action: AppAction) {
        when (action) {
            is AppAction.SelectTab -> if (action.tab in listOf("reader", "search", "saved", "settings")) mutableState.update { previous ->
                val enteringSettings = action.tab == "settings" && previous.tab != "settings"
                previous.copy(tab = action.tab, footerVerse = if (enteringSettings)
                    previous.content?.randomVerse(excluding = previous.footerVerse?.reference) ?: previous.footerVerse
                    else previous.footerVerse)
            }
            is AppAction.ChangeQuery -> {
                mutableState.update { it.copy(query = action.query) }
                refreshSearch()
            }
            AppAction.SubmitSearch -> {
                val query = mutableState.value.query
                if (query.isNotBlank()) save({ it.copy(searchHistory = SearchHistory.remember(it.searchHistory, query)) })
                refreshSearch()
            }
            AppAction.DismissReadingHint -> save({ it.copy(readingHintDismissed = true) })
            is AppAction.UseSearchHistory -> {
                mutableState.update { it.copy(query = action.query) }
                save({ it.copy(searchHistory = SearchHistory.remember(it.searchHistory, action.query)) })
                refreshSearch()
            }
            is AppAction.ToggleAccents -> save({ it.copy(ignoreAccents = action.enabled) })
            is AppAction.ChangeTheme -> if (action.theme in listOf("system", "light", "dark")) save({ it.copy(theme = action.theme) })
            is AppAction.ChangeFont -> if (action.size.isFinite()) save({ it.copy(fontSize = action.size.coerceIn(16f, 40f)) })
            is AppAction.OpenReference -> open(action.reference)
            is AppAction.RememberReading -> {
                val shown = mutableState.value
                if (shown.content?.contains(action.reference) == true && action.reference.bookId == shown.bookId && action.reference.chapter == shown.chapter) {
                    mutableState.update { it.copy(verse = action.reference.verse) }
                    positionJob?.cancel()
                    positionJob = viewModelScope.launch { delay(350); save({ it.copy(position = action.reference) }) }
                }
            }
            is AppAction.SaveBookmark -> if (mutableState.value.content?.contains(action.reference) == true) save({ it.copy(bookmarks = it.bookmarks + action.reference, readingHintDismissed = true) }, "Đã lưu dấu trang trên thiết bị")
            is AppAction.RemoveBookmark -> save({ it.copy(bookmarks = it.bookmarks - action.reference, readingHintDismissed = true) }, "Đã bỏ dấu trang")
            AppAction.ClearPersonalData -> {
                positionJob?.cancel()
                save({ it.copy(position = null, unresolvedPosition = null, bookmarks = emptySet(), searchHistory = emptyList()) }, "Đã xóa dấu trang, vị trí đọc và lịch sử tìm kiếm", allowReadFailure = true, resetPosition = true)
            }
            AppAction.RetryLoad -> load()
            AppAction.RetrySave -> pending?.invoke()
            AppAction.DismissNotice -> mutableState.update { it.copy(notice = null) }
            AppAction.DismissStorageError -> {
                if (!readFailed) { pending = null; pendingWrite = false }
                mutableState.update { it.copy(storageError = null) }
            }
        }
    }

    private fun open(ref: Reference) {
        val canonical = mutableState.value.content?.verse(ref)?.reference
        if (canonical == null) {
            mutableState.update { it.copy(notice = "Không tìm thấy nhãn câu này trong nội dung nguồn. Tham chiếu không bị thay thế.") }
            return
        }
        positionJob?.cancel()
        val committedQuery = mutableState.value.query.takeIf { mutableState.value.tab == "search" }
        mutableState.update { it.copy(tab = "reader", bookId = canonical.bookId, chapter = canonical.chapter, verse = canonical.verse) }
        save({ it.copy(position = canonical, searchHistory = committedQuery?.let { query -> SearchHistory.remember(it.searchHistory, query) } ?: it.searchHistory) })
    }

    private fun refreshSearch() {
        searchJob?.cancel()
        val snapshot = mutableState.value
        val engine = search ?: return
        searchJob = viewModelScope.launch {
            // Keep full-corpus scans off the main thread and publish only the latest query.
            val result = withContext(Dispatchers.Default) { engine.search(snapshot.query, snapshot.ignoreAccents) }
            mutableState.update { current ->
                if (current.query == snapshot.query && current.ignoreAccents == snapshot.ignoreAccents)
                    current.copy(searchResult = result) else current
            }
        }
    }

    private fun save(transform: (PersonalState) -> PersonalState, message: String? = null,
                     allowReadFailure: Boolean = false, resetPosition: Boolean = false, isRetry: Boolean = false) {
        viewModelScope.launch {
            writes.withLock {
                // A passive scroll/onStop save must not replace a failed explicit
                // bookmark/delete transaction or clear its retry action.
                if (pendingWrite && !isRetry) return@withLock
                if (readFailed && !allowReadFailure) {
                    mutableState.update { it.copy(storageError = "Chưa đọc được dữ liệu cũ nên chưa ghi thay đổi. Hãy thử đọc lại.") }
                    pending = { load() }
                    return@withLock
                }
                val before = personal ?: return@withLock
                val candidate = transform(before)
                val result = runCatching { withContext(Dispatchers.IO) { checkNotNull(store).write(candidate) } }
                if (result.isSuccess) {
                    personal = candidate; pending = null; pendingWrite = false; readFailed = false
                    mutableState.update { previous ->
                        val anchor = if (resetPosition) checkNotNull(previous.content).initialReference() else Reference(previous.bookId, previous.chapter, previous.verse)
                        previous.copy(bookmarks = candidate.bookmarks, fontSize = candidate.fontSize,
                            theme = candidate.theme, ignoreAccents = candidate.ignoreAccents,
                            searchHistory = candidate.searchHistory,
                            readingHintDismissed = candidate.readingHintDismissed,
                            storageError = null, notice = message ?: previous.notice,
                            bookId = anchor.bookId, chapter = anchor.chapter, verse = anchor.verse)
                    }
                    if (before.ignoreAccents != candidate.ignoreAccents) refreshSearch()
                } else {
                    // Keep the exact candidate for retry, rather than recomputing from changed UI state.
                    pendingWrite = true
                    pending = { save({ candidate }, message, allowReadFailure, resetPosition, isRetry = true) }
                    mutableState.update { it.copy(storageError = "Chưa lưu được thay đổi. Dữ liệu đã lưu trước đó vẫn được giữ. Hãy thử lại.") }
                }
            }
        }
    }

    fun flushReadingPosition() {
        positionJob?.cancel()
        val ui = mutableState.value
        if (ui.content != null) save({ it.copy(position = Reference(ui.bookId, ui.chapter, ui.verse)) })
    }
}
