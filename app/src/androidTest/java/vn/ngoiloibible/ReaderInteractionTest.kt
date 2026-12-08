package vn.ngoiloibible

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.json.JSONObject
import org.junit.Rule
import org.junit.Test
import org.junit.rules.ExternalResource
import org.junit.rules.RuleChain
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class ReaderInteractionTest {
    private val compose = createAndroidComposeRule<MainActivity>()
    private val cleanEditionState = object : ExternalResource() {
        override fun before() {
            val context = InstrumentationRegistry.getInstrumentation().targetContext
            val manifest = JSONObject(context.assets.open("bible_content.manifest.json")
                .bufferedReader(Charsets.UTF_8).use { it.readText() })
            val edition = manifest.getString("edition_id")
            check(edition.matches(Regex("[a-zA-Z0-9_-]+")))
            for (suffix in listOf("", ".bak", ".new")) {
                File(context.noBackupFilesDir, "personal-$edition.json$suffix").let { file ->
                    check(!file.exists() || file.delete()) { "Cannot reset test edition state" }
                }
            }
        }
    }
    @get:Rule val rules: RuleChain = RuleChain.outerRule(cleanEditionState).around(compose)

    private fun ready() {
        compose.waitUntil(45_000) { compose.onAllNodesWithTag("reader-screen").fetchSemanticsNodes().isNotEmpty() }
    }

    @Test fun tappingVerseOpensItsAddressTextAndSaveAction() {
        ready()
        compose.onNodeWithText("Chạm vào câu để lưu dấu trang, hoặc chọn “Lưu câu”.").assertExists()
        // Real pointer input exercises cooperation with the text-selection container.
        compose.onNodeWithTag("reader-verse-source-book-001:1:1").performTouchInput { click() }
        compose.onNodeWithText("Sáng Thế Ký (STK) 1:1").assertIsDisplayed()
        compose.onNodeWithText("Lưu dấu trang").assertIsDisplayed()
        compose.onAllNodesWithText("Kinh Thánh tiếng Việt · Bản nội dung đang thẩm định").assertCountEquals(0)
        capture("verse-popup.png")
        compose.onNodeWithTag("save-selected-verse").performClick()
        compose.waitUntil(15_000) { compose.onAllNodesWithTag("save-selected-verse").fetchSemanticsNodes().isEmpty() }
        compose.onNodeWithTag("tab-saved").performClick()
        compose.onNodeWithText("Sáng Thế Ký (STK) 1:1").assertExists()
    }

    @Test fun saveVerseToolbarRemainsAnAlternativeToTappingText() {
        ready()
        compose.onNodeWithText("Lưu câu").performClick()
        compose.onNodeWithText("Chọn câu để lưu").assertIsDisplayed()
        compose.onNodeWithContentDescription("Chọn câu 1").performClick()
        compose.onNodeWithText("Sáng Thế Ký (STK) 1:1").assertIsDisplayed()
        compose.onNodeWithTag("save-selected-verse").assertIsDisplayed()
    }

    @Test fun locationPickerStartsAtCurrentChapterAndKeepsBookSearch() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("Thi Thien 119:176")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Thi Thiên (TT) 119:176").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Thi Thiên (TT) 119:176").performClick()
        compose.onNodeWithTag("open-picker").performClick()
        // D-20 changes entry to book search; the old D-18 run remains historical.
        compose.onNodeWithText("Chọn đoạn").assertIsDisplayed()
        compose.onNodeWithTag("book-filter").performTextInput("thi thien")
        compose.onNodeWithText("Thi Thiên (TT)").performClick()
        compose.onNodeWithContentDescription("Chương 119, đang chọn").assertIsDisplayed()
        capture("current-chapter-picker.png")
        compose.onNodeWithText("Chọn sách khác").performClick()
        compose.onNodeWithTag("book-filter").performTextClearance()
        compose.onNodeWithTag("book-filter").performTextInput("khai huyen")
        compose.onNodeWithText("Khải Huyền (KH)").performClick()
        compose.onNodeWithContentDescription("Chương 1, đang chọn").assertIsDisplayed()
        compose.onNodeWithText("Chọn sách khác").performClick()
        compose.onNodeWithTag("book-filter").assert(SemanticsMatcher.expectValue(SemanticsProperties.EditableText, AnnotatedString("khai huyen")))
    }

    private fun capture(name: String) {
        compose.waitForIdle()
        // A modal has its own Compose root; capture the topmost root rather than
        // assuming the activity is the only semantics tree.
        val image = compose.onNodeWithTag("modal-content").captureToImage().asAndroidBitmap()
        val directory = File(compose.activity.filesDir, "test-evidence").apply { mkdirs() }
        File(directory, name).outputStream().use { image.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}
