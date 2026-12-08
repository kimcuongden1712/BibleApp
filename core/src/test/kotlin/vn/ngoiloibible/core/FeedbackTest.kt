package vn.ngoiloibible.core

import org.junit.Assert.*
import org.junit.Test

class FeedbackTest {
    @Test fun `retry of unchanged draft retains ID including trimmed input`() {
        val session = FeedbackSession()
        val first = session.prepare("Báo lỗi", "Một góp ý đủ dài.", "reader@example.com")
        assertEquals(first, session.prepare("Báo lỗi", " Một góp ý đủ dài. ", " reader@example.com "))
    }
    @Test fun `editing any payload field creates another request`() {
        val s = FeedbackSession()
        val a = s.prepare("Báo lỗi", "Một góp ý đủ dài.", "reader@example.com")
        val b = s.prepare("Báo lỗi", "Nội dung khác đủ dài.", "reader@example.com")
        assertNotEquals(a.requestId, b.requestId)
        assertNotEquals(b.requestId, s.prepare("Báo lỗi", b.message, "other@example.com").requestId)
    }
    @Test fun `accepted request can be followed by intentional identical new feedback`() {
        val s = FeedbackSession(); val a = s.prepare("Góp ý cải tiến", "Nội dung đủ dài.", "reader@example.com")
        s.complete(a.requestId)
        assertNotEquals(a.requestId, s.prepare("Góp ý cải tiến", a.message, "reader@example.com").requestId)
    }
    @Test fun `invalid message email and type are rejected before sending`() {
        for (action in listOf<() -> Unit>(
            { FeedbackSession().prepare("Báo lỗi", "short", "reader@example.com") },
            { FeedbackSession().prepare("Báo lỗi", "x".repeat(2001), "reader@example.com") },
            { FeedbackSession().prepare("Báo lỗi", "Nội dung đủ dài.", "x@example.com\r\nBcc:y@example.com") },
            { FeedbackSession().prepare("Other", "Nội dung đủ dài.", "reader@example.com") }
        )) { assertTrue(runCatching(action).isFailure) }
    }
    @Test fun `completing a different request does not discard pending retry`() {
        val s = FeedbackSession();val a = s.prepare("Nội dung Kinh Thánh", "Nội dung đủ dài.", "reader@example.com")
        s.complete(java.util.UUID.randomUUID().toString())
        assertEquals(a, s.prepare("Nội dung Kinh Thánh", a.message, "reader@example.com"))
    }
    @Test fun `email is mandatory and invalid addresses never become pending requests`() {
        for (email in listOf("", "   ", "reader", "reader@", "@example.com", "a@example.com\r\nBcc:b@example.com")) {
            assertTrue(email, runCatching { FeedbackSession().prepare("Báo lỗi", "Nội dung đủ dài.", email) }.isFailure)
        }
    }
}
