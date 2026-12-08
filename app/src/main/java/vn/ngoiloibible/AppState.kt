package vn.ngoiloibible

import vn.ngoiloibible.core.BibleContent
import vn.ngoiloibible.core.BibleVerse
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.core.SearchResult

data class UiState(
    val content: BibleContent? = null,
    val loading: Boolean = true,
    val error: String? = null,
    val tab: String = "reader",
    val bookId: String = "source-book-001",
    val chapter: Int = 1,
    val verse: Int = 1,
    val fontSize: Float = 20f,
    val theme: String = "system",
    val bookmarks: Set<Reference> = emptySet(),
    val query: String = "",
    val searchHistory: List<String> = emptyList(),
    val readingHintDismissed: Boolean = false,
    val ignoreAccents: Boolean = true,
    val searchResult: SearchResult = SearchResult.EmptyQuery,
    val storageError: String? = null,
    val notice: String? = null,
    val footerVerse: BibleVerse? = null,
)

sealed interface AppAction {
    data class SelectTab(val tab: String) : AppAction
    data class OpenReference(val reference: Reference) : AppAction
    data class RememberReading(val reference: Reference) : AppAction
    data class ChangeQuery(val query: String) : AppAction
    data object SubmitSearch : AppAction
    data object DismissReadingHint : AppAction
    data class UseSearchHistory(val query: String) : AppAction
    data class ToggleAccents(val enabled: Boolean) : AppAction
    data class SaveBookmark(val reference: Reference) : AppAction
    data class RemoveBookmark(val reference: Reference) : AppAction
    data class ChangeFont(val size: Float) : AppAction
    data class ChangeTheme(val theme: String) : AppAction
    data object ClearPersonalData : AppAction
    data object RetryLoad : AppAction
    data object RetrySave : AppAction
    data object DismissNotice : AppAction
    data object DismissStorageError : AppAction
}
