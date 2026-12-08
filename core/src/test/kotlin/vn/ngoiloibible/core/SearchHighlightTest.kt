package vn.ngoiloibible.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class SearchHighlightTest {
    private fun fragments(text: String, query: String, ignoreAccents: Boolean = true): List<String> =
        SearchHighlight.ranges(text, query, ignoreAccents).map { text.substring(it.start, it.endExclusive) }

    @Test fun `accent-free and uppercase query marks original Vietnamese characters`() {
        assertEquals(listOf("ĐỨC", "ánh"), fragments("ĐỨC Chúa Trời ban ánh sáng.", "duc ANH"))
    }

    @Test fun `strict matching does not highlight a plain spelling for an accented word`() {
        assertTrue(fragments("Ban đầu.", "dau", false).isEmpty())
        assertEquals(listOf("đầu"), fragments("Ban đầu.", "ĐẦU", false))
    }

    @Test fun `decomposed combining marks belong to the entire highlighted original word`() {
        val original = "Đu\u031b\u0301c Chúa Trời"
        val range = SearchHighlight.ranges(original, "duc", true).single()
        assertEquals(SearchTextMatch(0, 5), range)
        assertEquals("Đu\u031b\u0301c", original.substring(range.start, range.endExclusive))
    }

    @Test fun `strict NFC query maps back to decomposed display spelling`() {
        val original = "Ban đa\u0302\u0300u."
        assertEquals(listOf("đa\u0302\u0300u"), fragments(original, "đầu", false))
    }

    @Test fun `whole-word boundaries reject partial words and include repeated matches`() {
        assertEquals(listOf("sáng", "SÁNG"), fragments("ánh sáng, sángsuốt; SÁNG!", "sang"))
    }

    @Test fun `literal punctuation in a whitespace token is not split into separate words`() {
        assertEquals(listOf("ánh,sáng"), fragments("ánh,sáng và ánh sáng", "anh,sang"))
    }

    @Test fun `duplicate query tokens do not create duplicate styles`() {
        assertEquals(listOf("ánh", "ÁNH"), fragments("ánh và ÁNH", "anh anh"))
    }

    @Test fun `reference search does not mark unrelated book and number words in verse text`() {
        assertTrue(fragments("Giăng thấy người thứ 1.", "Giang 1:1").isEmpty())
    }

    @Test fun `empty and punctuation-only queries have no text highlight`() {
        for (query in listOf("", "  ", ".", "!?")) assertTrue(fragments("Ban đầu. !?", query).isEmpty())
    }

    @Test fun `offsets after supplementary Unicode use original UTF16 positions`() {
        assertEquals(listOf(SearchTextMatch(3, 6)), SearchHighlight.ranges("🙂 Đức Chúa Trời", "duc", true))
    }

    @Test fun `context-sensitive lowercase retains whole-string engine matching`() {
        assertEquals(listOf("ΟΣ"), fragments("ΟΣ", "ΟΣ", false))
    }

    @Test fun `overlapping literal token matches merge without extending unrelated text`() {
        assertEquals(listOf("ánh,sáng"), fragments("ánh,sáng và đêm", "anh anh,sang"))
    }

    @Test fun `combining-only query token does not create an empty highlight range`() {
        assertEquals(listOf("Đức"), fragments("Đức Chúa Trời.", "duc \u0301"))
    }

    @Test fun `lowercase expansion maps to the single original display character`() {
        assertEquals(listOf(SearchTextMatch(0, 1)), SearchHighlight.ranges("İ là một ký tự", "İ", false))
    }
}
