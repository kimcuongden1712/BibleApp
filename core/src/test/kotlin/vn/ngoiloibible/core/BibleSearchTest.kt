package vn.ngoiloibible.core

import java.text.Normalizer
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class BibleSearchTest {
    private val content = testContent()
    private val search = BibleSearch(content)

    @Test fun `empty input is distinct from no matches`() {
        assertEquals(SearchResult.EmptyQuery, search.search("  \t"))
        assertEquals(SearchResult.Matches(emptyList()), search.search("khôngtồntại"))
        assertEquals(SearchResult.Matches(emptyList()), search.search(",!?"))
    }

    @Test fun `Vietnamese accents and crossed d fold only when requested`() {
        assertEquals(matches("ĐƯỜNG"), matches("duong"))
        assertEquals(4, matches("duong").size)
        assertEquals(0, matches("duong", ignoreAccents = false).size)
        assertEquals(4, matches("ĐƯỜNG", ignoreAccents = false).size)
    }

    @Test fun `composed and decomposed Unicode have identical strict results`() {
        val query = "ánh sáng"
        assertEquals(matches(query, false), matches(Normalizer.normalize(query, Normalizer.Form.NFD), false))
        assertEquals(3, matches(query, false).size)
    }

    @Test fun `normalization never rewrites the displayed source text`() {
        val original = content.chapters.first()
        val unchangedText = Normalizer.normalize(original.verses.first().text, Normalizer.Form.NFD)
        val decomposed = original.copy(verses = listOf(original.verses.first().copy(text = unchangedText)))
        val edition = content.copy(chapters = listOf(decomposed))
        val result = BibleSearch(edition).search("bóng tối", ignoreAccents = false) as SearchResult.Matches
        assertEquals(unchangedText, result.verses.single().text)
    }

    @Test fun `all complete query tokens must occur in the same verse`() {
        assertEquals(listOf("source-book-001:1:1", "source-book-001:1:2", "source-book-043:1:1"), matches("sáng đường").map { it.reference.key })
        assertEquals(matches("sáng đường").toSet(), matches("đường sáng").toSet())
        assertEquals("source-book-043:1:1", matches("đường sáng").first().reference.key)
        assertEquals(0, matches("người sáng").size)
        assertEquals(0, matches("sán").size)
        assertEquals(1, matches("an").size)
    }

    @Test fun `tokens split on whitespace without silently splitting punctuation`() {
        assertEquals(matches("ánh sáng"), matches("ánh\u00a0sáng"))
        assertEquals(1, matches("ánh,sáng").size)
        assertEquals("source-book-019:23:1", matches("ánh,sáng").single().reference.key)
        assertEquals(0, matches("ánh+sáng").size)
    }

    @Test fun `query regex metacharacters are literal not executable patterns`() {
        assertEquals(0, matches(".*").size)
        assertEquals(0, matches("[sáng]").size)
    }

    @Test fun `reference names aliases and no accent forms open the same exact target`() {
        val expected = listOf(content.verse(Reference("source-book-001", 1, 2))!!)
        for (query in listOf("STK 1:2", "Sáng Thế Ký 1:2", "Sang The Ky 1:2", "Genesis1:2", "gen 1 : 2")) {
            assertEquals(query, SearchResult.Matches(expected), search.search(query))
        }
        assertEquals("source-book-019:23:1", matches("TT 23:1").single().reference.key)
        assertEquals("source-book-043:1:1", matches("John 1:1").single().reference.key)
    }

    @Test fun `ambiguous initial exposes every candidate without guessing from fixture availability`() {
        val result = search.search("G 1:1") as SearchResult.AmbiguousBooks
        assertEquals(listOf("Gióp", "Giăng"), result.books.map { it.name })
        assertEquals(1, result.chapter)
        assertEquals(1, result.verse)
        assertTrue(search.search("Gióp 1:1") is SearchResult.UnavailableChapter)
        assertTrue(search.search("Giăng 1:1") is SearchResult.Matches)
    }

    @Test fun `invalid and out of fixture references never return a replacement verse`() {
        for (query in listOf("STK 0:1", "STK 1:0", "STK 4:1", "STK 1:99", "Không Có 1:1", "STK 999999999999:1", "STK 1:x", "1:1")) {
            assertTrue(query, search.search(query) is SearchResult.InvalidReference)
        }
        val result = search.search("STK 3:1") as SearchResult.UnavailableChapter
        assertEquals("source-book-001", result.book.id)
        assertEquals(3, result.chapter)
    }

    @Test fun `result order follows declared books chapters and verse labels`() {
        assertEquals(listOf("source-book-001:1:1", "source-book-001:1:2", "source-book-001:2:1", "source-book-043:1:1"), matches("đường").map { it.reference.key })
    }

    @Test fun `injected reviewed aliases replace fixture assumptions`() {
        val custom = BibleSearch(content, mapOf("source-book-043" to listOf("Gospel")))
        assertTrue(custom.search("Gospel 1:1") is SearchResult.Matches)
        assertTrue(custom.search("STK 1:1") is SearchResult.InvalidReference)
    }

    @Test fun `colliding reviewed aliases require explicit book selection`() {
        val custom = BibleSearch(content, mapOf(
            "source-book-018" to listOf("Sách G"),
            "source-book-043" to listOf("Sách G"),
        ))
        val result = custom.search("Sách G 1:1") as SearchResult.AmbiguousBooks
        assertEquals(listOf("source-book-018", "source-book-043"), result.books.map { it.id })
    }

    @Test fun `reference inside a source range returns the original whole range and never fills a gap`() {
        val ranged = rangeContent()
        val search = BibleSearch(ranged)
        val first = search.search("STK 1:1") as SearchResult.Matches
        val second = search.search("STK 1:2") as SearchResult.Matches
        assertEquals(first, second)
        assertEquals("Sáng Thế Ký 1:1–2", second.verses.single().address)
        assertEquals(ranged.allVerses.first().text, second.verses.single().text)
        assertTrue(search.search("STK 1:3") is SearchResult.InvalidReference)
    }

    @Test fun `cached keyword views preserve ranged source text and return each unit once`() {
        val ranged = rangeContent()
        val search = BibleSearch(ranged)
        val strict = search.search("NGUYÊN dòng", ignoreAccents = false) as SearchResult.Matches
        val folded = search.search("nguyen dong", ignoreAccents = true) as SearchResult.Matches
        assertEquals(listOf(ranged.allVerses.first()), strict.verses)
        assertEquals(strict, folded)
        assertEquals("Nguyên văn gộp dòng đầu.\nDòng tiếp theo giữ nguyên.", folded.verses.single().text)
        assertEquals(strict, search.search("dòng nguyên", ignoreAccents = false))
    }

    private fun matches(query: String, ignoreAccents: Boolean = true): List<BibleVerse> =
        (search.search(query, ignoreAccents) as SearchResult.Matches).verses
}

internal fun rangeContent(): BibleContent {
    val book = BibleBook("source-book-001", "Sáng Thế Ký", 1)
    return BibleContent("source-range-test", listOf(book), listOf(BibleChapter(
        book.id, book.name, 1, "", listOf(
            BibleVerse(Reference(book.id, 1, 1), book.name, "Nguyên văn gộp dòng đầu.\nDòng tiếp theo giữ nguyên.", endVerse = 2),
            BibleVerse(Reference(book.id, 1, 4), book.name, "Chính văn có nhãn 4."),
        ),
    )))
}

internal fun testContent(): BibleContent {
    val genesis = BibleBook("source-book-001", "Sáng Thế Ký", 3)
    val job = BibleBook("source-book-018", "Gióp", 42)
    val psalm = BibleBook("source-book-019", "Thi Thiên", 23)
    val john = BibleBook("source-book-043", "Giăng", 21)
    fun chapter(book: BibleBook, number: Int, vararg texts: String): BibleChapter = BibleChapter(
        book.id, book.name, number, "Đoạn mẫu kiểm thử",
        texts.mapIndexed { index, text -> BibleVerse(Reference(book.id, number, index + 1), book.name, text) }.reversed(),
    )
    return BibleContent("test-edition", listOf(genesis, job, psalm, john), listOf(
        chapter(john, 1, "Đường sáng dẫn đến bình an.", "Bóng tối lùi xa."),
        chapter(genesis, 2, "Được nghỉ trên đường."),
        chapter(psalm, 23, "Ánh,sáng không tách dấu câu."),
        chapter(genesis, 1, "Ánh sáng trên đường.", "Đường rộng và ánh sáng.", "Con người bước tiếp."),
    ))
}
