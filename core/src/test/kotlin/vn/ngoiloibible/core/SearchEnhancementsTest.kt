package vn.ngoiloibible.core

import org.junit.Assert.*
import org.junit.Test

class SearchEnhancementsTest {
    @Test fun `approved catalogue has 66 unique codes and resolves spaced codes and display labels`() {
        assertEquals(66, BookLabels.abbreviations.size)
        assertEquals(66, BookLabels.abbreviations.values.toSet().size)
        val books = BookLabels.abbreviations.map { (id, _) -> BibleBook(id, "Sách $id", 1) }
        val chapters = books.map { b -> BibleChapter(b.id, b.name, 1, "", listOf(BibleVerse(Reference(b.id, 1, 1), b.name, "Nội dung."))) }
        val search = BibleSearch(BibleContent("all-codes-test", books, chapters))
        books.forEach { b ->
            val code = BookLabels.abbreviations.getValue(b.id)
            for (name in listOf(code.lowercase(), code.replace(Regex("^(\\d)"), "$1 "), b.displayName)) {
                val result = search.search("$name 1:1") as SearchResult.Matches
                assertEquals(b.id, result.verses.single().reference.bookId)
            }
            assertEquals("${b.name} ($code)", b.displayName)
            assertEquals("${b.displayName} 1:1", chapters.first { it.bookId == b.id }.verses.single().displayAddress)
        }
    }

    @Test fun `history persists only three distinct completed searches newest first`() {
        var history = emptyList<String>()
        listOf("một", "hai", "ba", "bốn").forEach { history = SearchHistory.remember(history, it) }
        assertEquals(listOf("bốn", "ba", "hai"), history)
        history = SearchHistory.remember(history, "  HAI  ")
        assertEquals(listOf("HAI", "bốn", "ba"), history)
        assertEquals(history, SearchHistory.remember(history, " \t"))
        assertTrue(SearchHistory.valid(history))
        assertFalse(SearchHistory.valid(listOf("a", "b", "c", "d")))
        assertFalse(SearchHistory.valid(listOf("a", "A")))
        assertFalse(SearchHistory.valid(listOf("")))
    }

    @Test fun `phrase promotion preserves AND matches and stable canonical order in each group`() {
        val b = BibleBook("source-book-001", "Sáng Thế Ký", 1)
        val texts = listOf("Đức luôn ở cùng Chúa trên Trời.", "Đức Chúa Trời sáng tạo.", "Đức\nChúa   Trời yêu thương.", "Trời Chúa Đức.", "Đức Chúa.")
        val verses = texts.mapIndexed { index, text -> BibleVerse(Reference(b.id, 1, index + 1), b.name, text) }
        val search = BibleSearch(BibleContent("rank-test", listOf(b), listOf(BibleChapter(b.id, b.name, 1, "", verses))))
        fun result(query: String, fold: Boolean = true) = (search.search(query, fold) as SearchResult.Matches).verses.map { it.reference.verse }
        assertEquals(listOf(2, 3, 1, 4), result("duc chua troi"))
        assertEquals(listOf(2, 3, 1, 4), result("ĐỨC CHÚA TRỜI", false))
        assertEquals(emptyList<Int>(), result("duc chua troi", false))
        assertEquals(listOf(4, 1, 2, 3), result("Trời Chúa Đức"))
        assertEquals(texts, verses.map { it.text })
    }

    @Test fun `repeated words and literal punctuation rank by the actual ordered phrase`() {
        val b = BibleBook("source-book-001", "Sáng Thế Ký", 1)
        val verses = listOf("Lời Chúa.", "Lời Lời Chúa.", "Lời,Chúa.").mapIndexed { i, text -> BibleVerse(Reference(b.id, 1, i + 1), b.name, text) }
        val s = BibleSearch(BibleContent("repeat-test", listOf(b), listOf(BibleChapter(b.id,b.name,1,"",verses))))
        assertEquals(listOf(2,1,3), (s.search("Lời Lời Chúa") as SearchResult.Matches).verses.map { it.reference.verse })
        assertEquals(listOf(3), (s.search("Lời,Chúa") as SearchResult.Matches).verses.map { it.reference.verse })
    }
}
