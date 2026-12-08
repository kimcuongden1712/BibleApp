// Legacy feedback transport retained only in test APK for historical mocked checks.
package vn.ngoiloibible.data

import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URI
import java.net.URL
import vn.ngoiloibible.core.FeedbackPayload

interface FeedbackGateway { fun send(payload: FeedbackPayload): String }

class FeedbackHttpGateway(private val endpoint: String,
    private val transport: (String, ByteArray) -> String = ::postToGoogle) : FeedbackGateway {
    override fun send(payload: FeedbackPayload): String {
        check(endpoint.isNotBlank()) { "Kênh gửi email đang chờ kích hoạt. Nội dung vẫn được giữ để bạn gửi lại sau." }
        require(validEndpoint(endpoint)) { "Cấu hình địa chỉ nhận góp ý chưa hợp lệ." }
        val body = JSONObject().put("requestId", payload.requestId).put("category", payload.category)
            .put("message", payload.message).put("email", payload.email).toString().toByteArray(Charsets.UTF_8)
        val response = transport(endpoint, body)
        val reply = runCatching { JSONObject(response) }.getOrElse {
            error("Kênh góp ý hiện chưa sẵn sàng. Nội dung vẫn được giữ; vui lòng thử lại sau.")
        }
        if (!reply.optBoolean("ok")) {
            val message = when(reply.optString("code")) {
                "LIMIT" -> "Kênh góp ý đã đạt hạn mức tạm thời. Nội dung được giữ; hãy thử lại sau."
                "UNCERTAIN" -> "Chưa xác nhận được kết quả gửi. Nội dung được giữ; mã yêu cầu này sẽ không tự gửi trùng."
                "VALIDATION" -> "Nội dung chưa được chấp nhận. Hãy kiểm tra lại thông tin góp ý."
                "DISABLED" -> "Kênh góp ý đang tạm ngưng. Nội dung vẫn được giữ để gửi lại sau."
                "BUSY" -> "Kênh góp ý đang bận. Nội dung vẫn được giữ; hãy thử lại sau."
                else -> "Chưa gửi được góp ý. Nội dung vẫn được giữ; bạn có thể thử lại."
            }
            error(message)
        }
        check(reply.optString("requestId") == payload.requestId && reply.optString("receiptId") == "NL-${payload.requestId}") {
            "Chưa nhận được xác nhận hợp lệ. Nội dung vẫn được giữ để thử lại."
        }
        return reply.getString("receiptId")
    }
    companion object {
        fun validEndpoint(value: String): Boolean = runCatching {
            val uri = URI(value)
            uri.scheme == "https" && uri.host == "script.google.com" && uri.port == -1 && uri.userInfo == null &&
                uri.query == null && uri.fragment == null && Regex("/macros/s/[A-Za-z0-9_-]+/exec").matches(uri.path)
        }.getOrDefault(false)
    }
}

/** Apps Script ContentService redirects once to a Google-owned result URL. Never log payloads. */
private fun postToGoogle(endpoint: String, body: ByteArray): String {
    var url = URL(endpoint)
    var post = true
    repeat(4) {
        val connection = (url.openConnection() as HttpURLConnection).apply {
            instanceFollowRedirects = false; connectTimeout = 15_000; readTimeout = 20_000
            requestMethod = if (post) "POST" else "GET"
            setRequestProperty("Accept", "application/json")
        }
        try {
            if (post) {
                connection.doOutput = true
                connection.setRequestProperty("Content-Type", "application/json; charset=utf-8")
                connection.setFixedLengthStreamingMode(body.size)
                connection.outputStream.use { it.write(body) }
            }
            val code = connection.responseCode
            if (code in listOf(301, 302, 303)) {
                val location = connection.getHeaderField("Location") ?: error("Missing redirect")
                val next = URL(url, location)
                check(next.protocol == "https" && next.host == "script.googleusercontent.com" && next.userInfo == null && (next.port == -1 || next.port == 443)) {
                    "Kênh góp ý chưa được công khai đúng cấu hình."
                }
                url = next; post = false
            } else {
                check(code == 200) { "Chưa gửi được góp ý. Hãy thử lại khi có kết nối mạng." }
                val bytes = connection.inputStream.use { input ->
                    val output = java.io.ByteArrayOutputStream()
                    val buffer = ByteArray(1024)
                    while (true) {
                        val count = input.read(buffer)
                        if (count < 0) break
                        check(output.size() + count <= 16_384) { "Invalid response size" }
                        output.write(buffer, 0, count)
                    }
                    output.toByteArray()
                }
                return bytes.toString(Charsets.UTF_8)
            }
        } finally { connection.disconnect() }
    }
    error("Kênh góp ý chuyển hướng quá nhiều lần.")
}
