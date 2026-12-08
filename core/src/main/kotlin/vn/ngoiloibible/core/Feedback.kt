package vn.ngoiloibible.core

import java.util.UUID

data class FeedbackPayload(val requestId: String, val category: String, val message: String, val email: String) {
    init {
        require(category in setOf("IMPROVEMENT", "BUG", "CONTENT"))
        require(message.length in 10..2000 && message == message.trim())
        require(email.isNotBlank() && email.length <= 254 && Regex("^[^\\s@<>]+@[^\\s@<>]+\\.[^\\s@<>]+$").matches(email))
        require(UUID.fromString(requestId).toString() == requestId)
    }
}

/** A retry retains the same ID and payload; editing the draft starts a new attempt. */
class FeedbackSession(private val nextId: () -> String = { UUID.randomUUID().toString() }) {
    private var pending: FeedbackPayload? = null
    fun prepare(type: String, message: String, email: String): FeedbackPayload {
        val category = when(type) { "Góp ý cải tiến" -> "IMPROVEMENT"; "Báo lỗi" -> "BUG"; "Nội dung Kinh Thánh" -> "CONTENT"; else -> error("Unknown feedback type") }
        val cleanMessage = message.trim()
        val cleanEmail = email.trim()
        val previous = pending
        if (previous != null && previous.category == category && previous.message == cleanMessage && previous.email == cleanEmail) return previous
        return FeedbackPayload(nextId(), category, cleanMessage, cleanEmail).also { pending = it }
    }
    fun complete(requestId: String) { if (pending?.requestId == requestId) pending = null }
}

data class FeedbackDelivery(val sending: Boolean = false, val receipt: String? = null, val error: String? = null)
