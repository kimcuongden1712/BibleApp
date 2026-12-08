package vn.ngoiloibible

import android.Manifest
import android.content.pm.PackageManager
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.test.*
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import vn.ngoiloibible.ui.FeedbackSheet

/** D-27 replaces the form; historical sources/results are preserved in docs1.1.8. */
class FeedbackFormTest {
    @get:Rule val compose = createComposeRule()
    @Test fun contactDisplaysExactOwnerCopyWithoutInputOrSendButton() {
        compose.setContent { MaterialTheme { FeedbackSheet {} } }
        compose.onNodeWithText("Cảm ơn bạn đã góp ý, mọi chi tiết có thể gửi mail về địa chỉ anhtt.coder@gmail.com").assertIsDisplayed()
        compose.onAllNodes(hasSetTextAction()).assertCountEquals(0)
        compose.onNodeWithTag("feedback-submit").assertDoesNotExist()
        compose.onNodeWithTag("feedback-email").assertDoesNotExist()
        compose.onNodeWithTag("feedback-message").assertDoesNotExist()
        compose.onNodeWithText("Gửi góp ý").assertDoesNotExist()
    }
    @Test fun contactSheetCanCloseWithoutSendingAnything() {
        var closes = 0
        compose.setContent { MaterialTheme { FeedbackSheet { closes++ } } }
        compose.onNodeWithContentDescription("Đóng").performClick()
        compose.runOnIdle { assertEquals(1, closes) }
    }
    @Test fun installedApplicationDoesNotRequestInternetPermission() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        @Suppress("DEPRECATION")
        val permissions = context.packageManager.getPackageInfo(context.packageName, PackageManager.GET_PERMISSIONS).requestedPermissions.orEmpty()
        assertEquals(false, Manifest.permission.INTERNET in permissions)
        assertEquals(PackageManager.PERMISSION_DENIED, context.checkSelfPermission(Manifest.permission.INTERNET))
    }
}
