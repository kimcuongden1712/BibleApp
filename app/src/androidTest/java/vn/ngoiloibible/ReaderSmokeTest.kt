package vn.ngoiloibible

import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.graphics.asAndroidBitmap
import android.graphics.Bitmap
import java.io.File
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.junit.Assert.*
import vn.ngoiloibible.core.ChapterNavigation
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.data.BibleContentLoader
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.rules.ExternalResource
import org.junit.rules.RuleChain

@RunWith(AndroidJUnit4::class)
class ReaderSmokeTest {
    private val compose = createAndroidComposeRule<MainActivity>()
    private val cleanEditionState = object : ExternalResource() {
        override fun before() {
            val directory = InstrumentationRegistry.getInstrumentation().targetContext.noBackupFilesDir
            for (suffix in listOf("", ".bak", ".new")) {
                File(directory, "personal-bb-full-81c0c4553133-v1.json$suffix").let { file ->
                    check(!file.exists() || file.delete()) { "Cannot reset test edition state" }
                }
            }
        }
    }
    @get:Rule val rules: RuleChain = RuleChain.outerRule(cleanEditionState).around(compose)

    private fun ready() {
        compose.waitUntil(45_000) { compose.onAllNodesWithTag("reader-screen").fetchSemanticsNodes().isNotEmpty() }
    }

    @Test fun startsIntoOfflineReaderAndShowsBundledScripture() {
        ready()
        compose.onNodeWithTag("reader-screen").assertIsDisplayed()
        compose.onNodeWithText("Ban đầu, Đức Chúa Trời sáng tạo trời và đất.", substring = true).assertExists()
        compose.onNodeWithTag("tab-search").assertIsDisplayed()
        capture("reader.png")
    }

    @Test fun accentFreeSearchFindsActualSampleReference() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("ban dau")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Sáng Thế Ký (STK) 1:1").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Sáng Thế Ký (STK) 1:1").assertExists()
        capture("search-highlight.png")
    }

    @Test fun fullContentContainsEveryBookAndChapterOffline() {
        ready()
        val bible = BibleContentLoader(compose.activity.assets).load()
        assertEquals(66, bible.books.size)
        assertEquals(1189, bible.chapters.size)
        assertEquals(31082, bible.allVerses.size)
        assertEquals("bb-full-81c0c4553133-v1", bible.editionId)
        bible.books.forEach { book ->
            (1..book.chapterCount).forEach { number ->
                val chapter = bible.chapter(book.id, number)
                assertNotNull("${book.id}:$number", chapter)
                assertTrue(chapter!!.verses.isNotEmpty())
                if (book != bible.books.last() || number != book.chapterCount)
                    assertTrue(bible.adjacentChapter(book.id, number, 1) is ChapterNavigation.Available)
            }
        }
        assertNotNull(bible.verse(Reference("source-book-066", 22, 21)))
        assertNull(bible.verse(Reference("source-book-040", 17, 21)))
    }

    @Test fun finalBookCanBeFoundAndOpenedBeyondFormerSample() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("Khai Huyen 22:21")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Khải Huyền (KH) 22:21").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Khải Huyền (KH) 22:21").performClick()
        compose.onNodeWithTag("reader-screen").assertIsDisplayed()
        compose.onNodeWithText("Ân điển của Đức Chúa Jesus", substring = true).assertExists()
        capture("last-chapter.png")
    }

    @Test fun sourceCombinedRangeResolvesBothLabelsWithoutInventedVerses() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("Giop 39:2")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Gióp (GIOP) 39:1–2").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Gióp (GIOP) 39:1–2").assertExists()
        compose.onNodeWithText("Gióp (GIOP) 39:1–2").performClick()
        compose.onNodeWithTag("reader-screen").assertIsDisplayed()
        compose.onNodeWithText("1–2").assertExists()
    }

    @Test fun longPsalmOutsideSampleCanBeOpenedAtItsLastVerse() {
        ready()
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("Thi Thien 119:176")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Thi Thiên (TT) 119:176").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Thi Thiên (TT) 119:176").performClick()
        compose.onNodeWithTag("reader-screen").assertIsDisplayed()
        compose.onNodeWithText("176").assertExists()
    }

    @Test fun settingsHasFeedbackAndNoSourceEntry() {
        ready()
        compose.onNodeWithTag("tab-settings").performClick()
        compose.onNodeWithText("Góp ý", useUnmergedTree = true).assertExists()
        compose.onAllNodesWithText("Nguồn Kinh Thánh").assertCountEquals(0)
        compose.onNodeWithText("Ngôi lời.").assertIsDisplayed()
        capture("settings-top.png")
        compose.onNodeWithTag("settings-verse").assertExists()
        compose.onNodeWithTag("settings-verse").performScrollTo()
        compose.onNodeWithText("Ngôi lời.").assertIsDisplayed()
        capture("settings.png")
    }

    private fun capture(name: String) {
        compose.waitForIdle()
        val image = compose.onRoot().captureToImage().asAndroidBitmap()
        val directory = File(compose.activity.filesDir, "test-evidence").apply { mkdirs() }
        File(directory, name).outputStream().use { image.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}
