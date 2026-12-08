package vn.ngoiloibible

import org.json.JSONObject
import org.junit.Assert.*
import org.junit.Test
import vn.ngoiloibible.core.FeedbackSession
import vn.ngoiloibible.data.FeedbackHttpGateway

class FeedbackGatewayTest {
    private val endpoint = "https://script.google.com/macros/s/localTestDeployment/exec"
    private val payload get() = FeedbackSession().prepare("Báo lỗi", "Nội dung góp ý đủ dài.", "reader@example.com")

    @Test fun acceptedReplyMatchesRequestAndContainsNoUnchosenFields() {
        val p = payload
        val gateway = FeedbackHttpGateway(endpoint) { url, raw ->
            assertEquals(endpoint, url)
            val json = JSONObject(raw.toString(Charsets.UTF_8))
            assertEquals(setOf("requestId", "category", "message", "email"), json.keys().asSequence().toSet())
            assertEquals("BUG", json.getString("category"))
            assertFalse(json.has("to"))
            JSONObject().put("ok",true).put("requestId",p.requestId).put("receiptId","NL-${p.requestId}").toString()
        }
        assertEquals("NL-${p.requestId}", gateway.send(p))
    }
    @Test fun wrongReceiptOrServerErrorIsNeverReportedAsAccepted() {
        for (reply in listOf("{\"ok\":true,\"requestId\":\"other\",\"receiptId\":\"fake\"}","{\"ok\":false,\"code\":\"LIMIT\"}","<html>login required</html>")) {
            assertTrue(runCatching { FeedbackHttpGateway(endpoint) { _, _ -> reply }.send(payload) }.isFailure)
        }
    }
    @Test fun unconfiguredAndUntrustedEndpointsNeverCallTransport() {
        var calls=0
        for (value in listOf("", "http://script.google.com/macros/s/id/exec", "https://script.google.com.evil.example/macros/s/id/exec", "https://script.google.com/macros/s/id/dev")) {
            assertTrue(runCatching { FeedbackHttpGateway(value) { _, _ -> calls++; "{}" }.send(payload) }.isFailure)
        }
        assertEquals(0,calls)
    }
    @Test fun htmlErrorPageGivesActionableUnavailableMessageWithoutFalseSuccess() {
        val failure = runCatching { FeedbackHttpGateway(endpoint) { _, _ -> "<html>Script function not found: doGet</html>" }.send(payload) }.exceptionOrNull()
        assertEquals("Kênh góp ý hiện chưa sẵn sàng. Nội dung vẫn được giữ; vui lòng thử lại sau.", failure?.message)
    }
}
