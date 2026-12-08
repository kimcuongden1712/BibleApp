package vn.ngoiloibible

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.json.JSONObject
import org.junit.Assert.*
import org.junit.Rule
import org.junit.Test
import org.junit.rules.ExternalResource
import org.junit.rules.RuleChain
import org.junit.runner.RunWith
import vn.ngoiloibible.data.BibleContentLoader
import vn.ngoiloibible.core.Reference

@RunWith(AndroidJUnit4::class)
class SettingsRevisionTest {
    private val compose = createAndroidComposeRule<MainActivity>()
    private val resetEdition = object : ExternalResource() {
        override fun before() {
            val context = InstrumentationRegistry.getInstrumentation().targetContext
            val manifest = JSONObject(context.assets.open("bible_content.manifest.json").bufferedReader().use { it.readText() })
            val edition = manifest.getString("edition_id")
            check(edition.matches(Regex("[a-zA-Z0-9_-]+")))
            for (suffix in listOf("", ".bak", ".new")) {
                val file = File(context.noBackupFilesDir, "personal-$edition.json$suffix")
                check(!file.exists() || file.delete())
            }
        }
    }
    @get:Rule val rules: RuleChain = RuleChain.outerRule(resetEdition).around(compose)

    private fun ready() {
        compose.waitUntil(45_000) { compose.onAllNodesWithTag("reader-screen").fetchSemanticsNodes().isNotEmpty() }
    }

    @Test fun installedApplicationHasTheRequestedLauncherAndInstallerLabel() {
        ready()
        val activity = compose.activity
        assertEquals("Ngôi lời Bible Kinh Thánh", activity.packageManager.getApplicationLabel(activity.applicationInfo).toString())
    }

    private fun footerAddress(): String {
        compose.onNodeWithTag("settings-verse-address").performScrollTo()
        return compose.onNodeWithTag("settings-verse-address").fetchSemanticsNode().config[SemanticsProperties.Text].single().text
    }

    @Test fun settingsFooterChangesOnReentryButNotOnRecompositionOrRepeatedTabTap() {
        ready()
        compose.onNodeWithTag("tab-settings").performClick()
        val first = footerAddress()
        compose.onNodeWithTag("tab-reader").performClick()
        compose.onNodeWithTag("tab-settings").performClick()
        val second = footerAddress()
        assertNotEquals(first, second)
        compose.onNodeWithTag("tab-settings").performClick()
        assertEquals(second, footerAddress())
    }

    @Test fun aboutDisplaysTheExactProductOwnerContent() {
        ready()
        compose.onNodeWithTag("tab-settings").performClick()
        compose.onNodeWithText("Về Ngôi lời").performScrollTo().performClick()
        compose.onNodeWithText("Ngôi lời: Bible Kinh Thánh").assertExists()
        compose.onNodeWithText("Đừng để ai lừa dối anh em bằng bất cứ giá nào, vì sự bội đạo phải đến trước và người gian ác, đứa con của sự hủy diệt, phải xuất hiện - 2 Tê 2:1~3").assertExists()
        compose.onNodeWithText("Bản phát triển là ứng dụng giúp bạn tránh xa sự bội đạo, vì sự hủy diệt sẽ xảy ra khiến bạn không thể tưởng tượng được, liệu bạn có thể vượt qua để đón nhận sự cứu rỗi?").assertExists()
        val image = compose.onNodeWithTag("modal-content").captureToImage().asAndroidBitmap()
        val target = File(compose.activity.filesDir, "test-evidence/about.png")
        target.parentFile!!.mkdirs()
        target.outputStream().use { image.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test fun correctedRevelationWordsAreBundledAndDisplayedWithoutSplitLetters() {
        ready()
        val bible = BibleContentLoader(compose.activity.assets).load()
        val verse = bible.verse(Reference("source-book-066", 1, 7))!!
        assertTrue(verse.text.contains("Kìa, ngài sẽ cưỡi mây mà đến."))
        assertFalse(verse.text.contains("s ẽ"))
        assertFalse(verse.text.contains("đ ến"))
        compose.onNodeWithTag("tab-search").performClick()
        compose.onNodeWithTag("search-input").performTextInput("Khai Huyen 1:7")
        compose.waitUntil(15_000) { compose.onAllNodesWithText("Khải Huyền (KH) 1:7").fetchSemanticsNodes().isNotEmpty() }
        compose.onNodeWithText("Khải Huyền (KH) 1:7").performClick()
        compose.onNodeWithText("Kìa, ngài sẽ cưỡi mây mà đến.", substring = true).assertExists()
    }
}
