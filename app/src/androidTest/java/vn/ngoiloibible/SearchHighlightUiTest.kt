package vn.ngoiloibible

import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.text.font.FontWeight
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import vn.ngoiloibible.core.BibleVerse
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.core.SearchResult
import vn.ngoiloibible.ui.SearchScreen

@RunWith(AndroidJUnit4::class)
class SearchHighlightUiTest {
    @get:Rule val compose = createComposeRule()

    @Test fun searchResultsDisplayYellowBoldMatchesWithoutChangingScripture() {
        val text = "Ban đầu, Đức Chúa Trời sáng tạo trời và đất."
        val verse = BibleVerse(Reference("source-book-001", 1, 1), "Sáng Thế Ký", text)
        compose.setContent {
            MaterialTheme {
                SearchScreen(UiState(query = "duc", ignoreAccents = true,
                    searchResult = SearchResult.Matches(listOf(verse))), rememberLazyListState()) { }
            }
        }
        val node = compose.onNodeWithTag("verse-result-text-${verse.reference.key}", useUnmergedTree = true)
            .assertExists().fetchSemanticsNode()
        val annotated = node.config[SemanticsProperties.Text].single()
        assertEquals(text, annotated.text)
        val style = annotated.spanStyles.single()
        assertEquals("Đức", text.substring(style.start, style.end))
        assertEquals(FontWeight.Bold, style.item.fontWeight)
        assertEquals(Color(0xFFFFE38A), style.item.background)
        assertTrue(style.item.color != Color.Unspecified)
    }

    @Test fun typingSearchTextShowsClearButtonAndClearingRestoresSuggestions() {
        var query by mutableStateOf("")
        compose.setContent {
            MaterialTheme {
                SearchScreen(UiState(query = query), rememberLazyListState()) { action ->
                    if (action is AppAction.ChangeQuery) query = action.query
                }
            }
        }
        compose.onNodeWithTag("search-input").performTextInput("ban dau")
        compose.onNodeWithTag("search-input").assertTextContains("ban dau")
        compose.onNodeWithContentDescription("Xóa tìm kiếm").assertIsDisplayed().performClick()
        compose.onNodeWithTag("search-input").assertTextContains("")
        compose.onAllNodesWithContentDescription("Xóa tìm kiếm").assertCountEquals(0)
        compose.onNodeWithText("GỢI Ý TÌM KIẾM").assertDoesNotExist()
    }
}
