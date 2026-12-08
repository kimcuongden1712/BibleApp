package vn.ngoiloibible

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Test
import org.junit.Rule
import org.junit.rules.ExternalResource
import org.junit.rules.RuleChain
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PrototypeParityTest {
    private val compose = createAndroidComposeRule<MainActivity>()
    private val cleanState = object : ExternalResource() {
        override fun before() {
            val directory = InstrumentationRegistry.getInstrumentation().targetContext.noBackupFilesDir
            for (suffix in listOf("", ".bak", ".new")) {
                File(directory, "personal-bb-full-81c0c4553133-v1.json$suffix").let {
                    check(!it.exists() || it.delete())
                }
            }
        }
    }
    @get:Rule val rules: RuleChain = RuleChain.outerRule(cleanState).around(compose)
    private fun ready() {
        compose.waitUntil(45_000) { compose.onAllNodesWithTag("reader-screen").fetchSemanticsNodes().isNotEmpty() }
    }
    private fun capture(tag: String, name: String) {
        compose.waitForIdle()
        val image = compose.onNodeWithTag(tag).captureToImage().asAndroidBitmap()
        val directory = File(compose.activity.filesDir, "test-evidence").apply { mkdirs() }
        File(directory, name).outputStream().use { image.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test fun readingHintHasDismissControlAndRemembersSuccessfulDismissal() {
        ready()
        compose.onNodeWithTag("reading-hint").assertIsDisplayed()
        compose.onNodeWithContentDescription("Ẩn hướng dẫn lưu câu").performClick()
        compose.waitUntil(15_000) { compose.onAllNodesWithTag("reading-hint").fetchSemanticsNodes().isEmpty() }
        val state = vn.ngoiloibible.data.PersonalStateStore(compose.activity.noBackupFilesDir, "bb-full-81c0c4553133-v1").read()
        org.junit.Assert.assertTrue(state.readingHintDismissed)
    }

    @Test fun currentChapterAndAllThreePickerStepsAreVisible() {
        ready()
        compose.onNodeWithTag("current-chapter-navigation").assertTextEquals("Chương 1")
        compose.onNodeWithTag("open-picker").performClick()
        compose.onNodeWithText("Chọn đoạn").assertIsDisplayed()
        for (step in 0..2) compose.onNodeWithTag("picker-step-$step").assertIsDisplayed()
        compose.onNodeWithText("1/3", substring = true).assertDoesNotExist()
        capture("modal-content", "picker-three-steps.png")
    }

    @Test fun completedSearchHistoryKeepsOnlyThreeOnDiskAndClearDoesNotEraseIt() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithText("GỢI Ý TÌM KIẾM").assertDoesNotExist()
        val storage = vn.ngoiloibible.data.PersonalStateStore(compose.activity.noBackupFilesDir, "bb-full-81c0c4553133-v1")
        lateinit var model: BibleViewModel
        compose.runOnIdle { model = androidx.lifecycle.ViewModelProvider(compose.activity)[BibleViewModel::class.java] }
        val queries = listOf("STK 1:1", "TT 23:1", "GI 1:1", "KH 1:7")
        queries.forEach { query ->
            compose.onNodeWithTag("search-input").performTextInput(query)
            compose.onNodeWithTag("search-input").performImeAction()
            // AtomicFile.openRead may remove an in-progress .new file. Observe
            // the post-commit state, then inspect disk only once writing is done.
            compose.waitUntil(15_000) { model.state.value.searchHistory.firstOrNull() == query }
            compose.onNodeWithContentDescription("Xóa tìm kiếm").performClick()
        }
        compose.waitUntil(15_000) { compose.onAllNodesWithTag("search-suggestion-KH 1:7").fetchSemanticsNodes().isNotEmpty() }
        org.junit.Assert.assertEquals(listOf("KH 1:7", "GI 1:1", "TT 23:1"), storage.read().searchHistory)
        compose.onNodeWithTag("search-suggestion-STK 1:1").assertDoesNotExist()
        capture("search-screen", "search-history-three.png")
        compose.onNodeWithTag("search-suggestion-TT 23:1").performClick()
        compose.waitUntil(15_000) { model.state.value.searchHistory.firstOrNull() == "TT 23:1" }
        org.junit.Assert.assertEquals(3, storage.read().searchHistory.size)
        compose.onNodeWithTag("search-input").assertTextContains("TT 23:1")
    }

    @Test fun suggestedSearchPopulatesInputAndReturnsRealCorpusResults() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithText("GỢI Ý TÌM KIẾM").assertDoesNotExist()
        compose.onNodeWithTag("search-input").performTextInput("ban dau")
        compose.onNodeWithTag("search-input").performImeAction()
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Sáng Thế Ký (STK) 1:1").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithContentDescription("Xóa tìm kiếm").performClick()
        compose.waitUntil(15_000) { compose.onAllNodesWithTag("search-suggestion-ban dau").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("GỢI Ý TÌM KIẾM").assertIsDisplayed()
        compose.onNodeWithTag("search-suggestion-ban dau").performClick()
        compose.onNodeWithTag("search-input").assertTextContains("ban dau")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Sáng Thế Ký (STK) 1:1").fetchSemanticsNodes().isNotEmpty() }
    }

    @Test fun appearanceProvidesPreviewFontButtonsAndThreeThemeTiles() {
        ready()
        compose.onNodeWithText("Aa").performClick()
        compose.onNodeWithText("Dễ đọc hơn, theo cách của bạn.").assertIsDisplayed()
        compose.onNodeWithText("20 sp").assertIsDisplayed()
        compose.onNodeWithContentDescription("Tăng cỡ chữ").performClick()
        compose.onNodeWithText("21 sp").assertIsDisplayed()
        compose.onNodeWithContentDescription("Giảm cỡ chữ").performClick()
        compose.onNodeWithText("20 sp").assertIsDisplayed()
        compose.onNodeWithText("Sáng").assertIsDisplayed()
        compose.onNodeWithText("Tối").assertIsDisplayed().performClick()
        compose.onNodeWithText("Theo máy").assertIsDisplayed()
        capture("modal-content", "appearance-dark-tiles.png")
        compose.onNodeWithText("Sáng").performClick()
        capture("modal-content", "appearance-prototype-layout.png")
        compose.onNodeWithText("Xong").performClick()
        compose.onNodeWithTag("reader-screen").assertIsDisplayed()
    }
}
