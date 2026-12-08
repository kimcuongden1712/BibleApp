package vn.ngoiloibible.core

import kotlin.random.Random
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class BibleContentTest {
    private val content = testContent()

    @Test fun `footer selection excludes the previous unit including aliases of a range`() {
        val previous = content.allVerses.first()
        for (seed in 0..40) {
            assertNotEquals(previous.reference, content.randomVerse(Random(seed), excluding = previous.reference).reference)
        }
    }

    @Test fun `footer handles a single available verse without an endless retry`() {
        val verse = content.allVerses.first()
        val single = BibleContent("single", listOf(content.books.first()),
            listOf(BibleChapter(verse.reference.bookId, verse.bookName, verse.reference.chapter, "Single", listOf(verse))))
        assertEquals(verse, single.randomVerse(Random(1), excluding = verse.reference))
    }

    @Test fun `reference serialization preserves exact identity and rejects malformed values`() {
        val reference = Reference("source-book-019", 23, 1)
        assertEquals(reference, Reference.parse(reference.key))
        assertNotEquals(reference, Reference("source-book-043", 23, 1))
        for (bad in listOf("", "book:0:1", "book:1:0", ":1:1", "book:1", "book:1:1:extra", "book:x:1", "book:999999999999:1")) {
            assertNull(bad, Reference.parse(bad))
        }
    }

    @Test fun `first reading reference follows canonical order not fixture insertion order`() {
        assertEquals(Reference("source-book-001", 1, 1), content.initialReference())
        assertEquals("Ánh sáng trên đường.", content.verse(content.initialReference())!!.text)
    }

    @Test fun `missing chapter and missing verse stay unresolved`() {
        assertNull(content.chapter("source-book-001", 3))
        assertNull(content.verse(Reference("source-book-001", 1, 99)))
        assertTrue(!content.contains(Reference("source-book-001", 1, 99)))
    }

    @Test fun `adjacent available chapter is returned and unavailable fixture chapter is not skipped`() {
        val next = content.adjacentChapter("source-book-001", 1, 1) as ChapterNavigation.Available
        assertEquals(2, next.chapter.number)
        val missing = content.adjacentChapter("source-book-001", 2, 1) as ChapterNavigation.Unavailable
        assertEquals("source-book-001", missing.book.id)
        assertEquals(3, missing.chapter)
    }

    @Test fun `navigation respects book transitions and total corpus boundaries`() {
        assertEquals(ChapterNavigation.Boundary, content.adjacentChapter("source-book-001", 1, -1))
        assertEquals(ChapterNavigation.Boundary, content.adjacentChapter("source-book-043", 21, 1))
        val forward = content.adjacentChapter("source-book-001", 3, 1) as ChapterNavigation.Unavailable
        assertEquals("source-book-018", forward.book.id)
        assertEquals(1, forward.chapter)
        val backward = content.adjacentChapter("source-book-043", 1, -1) as ChapterNavigation.Available
        assertEquals("source-book-019", backward.chapter.bookId)
        assertEquals(23, backward.chapter.number)
    }

    @Test fun `footer selection always pairs original text with its actual reference`() {
        val selected = (1..100).map { seed -> content.randomVerse(Random(seed)) }
        assertTrue(selected.all { content.verse(it.reference) == it })
        assertTrue(selected.map { it.reference }.distinct().size > 1)
        assertEquals(content.randomVerse(Random(17)), content.randomVerse(Random(17)))
    }

    @Test(expected = IllegalArgumentException::class)
    fun `duplicate chapter references reject an invalid content package`() {
        content.copy(chapters = content.chapters + content.chapters.first())
    }

    @Test(expected = IllegalArgumentException::class)
    fun `chapter belonging to a different book cannot be silently accepted`() {
        val chapter = content.chapters.first()
        chapter.copy(bookId = "source-book-001")
    }

    @Test(expected = IllegalArgumentException::class)
    fun `duplicate verse labels reject ambiguous identity`() {
        val chapter = content.chapters.first()
        chapter.copy(verses = chapter.verses + chapter.verses.first())
    }

    @Test(expected = IllegalArgumentException::class)
    fun `font size outside supported reading range is rejected`() {
        ReadingSettings(fontSize = Float.NaN)
    }

    @Test fun `section headings retain their source position without changing verse text`() {
        val original = content.chapter("source-book-001", 1)!!
        val sections = listOf(
            BibleSection("Tiêu đề trước câu", beforeVerse = 1),
            BibleSection("Tiêu đề trong câu", withinVerse = 2, placement = "after_first_sentence"),
        )
        val chapter = original.copy(sections = sections)
        assertEquals(original.verses, chapter.verses)
        assertEquals(sections, chapter.sections)
        assertTrue(BibleSearch(content.copy(chapters = listOf(chapter))).search("Tiêu đề") == SearchResult.Matches(emptyList()))
    }

    @Test(expected = IllegalArgumentException::class)
    fun `section pointing to an absent verse rejects the invalid package`() {
        content.chapters.first().copy(sections = listOf(BibleSection("Sai vị trí", beforeVerse = 99)))
    }

    @Test fun `range labels resolve to one original unit while missing source labels remain absent`() {
        val ranged = rangeContent()
        val unit = ranged.allVerses.first()
        assertEquals("1–2", unit.numberLabel)
        assertEquals("Sáng Thế Ký 1:1–2", unit.address)
        assertEquals("Nguyên văn gộp dòng đầu.\nDòng tiếp theo giữ nguyên.", unit.text)
        assertTrue(ranged.verse(Reference("source-book-001", 1, 1)) === unit)
        assertTrue(ranged.verse(Reference("source-book-001", 1, 2)) === unit)
        assertTrue(ranged.contains(Reference("source-book-001", 1, 2)))
        assertNull(ranged.verse(Reference("source-book-001", 1, 3)))
        assertTrue(!ranged.contains(Reference("source-book-001", 1, 3)))
        assertEquals(2, ranged.allVerses.size)
    }

    @Test(expected = IllegalArgumentException::class)
    fun `overlapping source ranges reject ambiguous verse ownership`() {
        val original = rangeContent().chapters.single()
        original.copy(verses = listOf(
            original.verses.first(),
            BibleVerse(Reference(original.bookId, 1, 2), original.bookName, "Chồng lấn.", endVerse = 4),
        ))
    }

    @Test(expected = IllegalArgumentException::class)
    fun `range ending before its start rejects malformed source metadata`() {
        BibleVerse(Reference("source-book-001", 1, 4), "Sáng Thế Ký", "Nguyên văn.", endVerse = 2)
    }

    @Test fun `multiple within verse headings preserve exact text offsets`() {
        val chapter = content.chapters.first()
        val verse = chapter.verses.first()
        val sections = listOf(0, verse.text.length).map {
            BibleSection("Tiêu đề $it", withinVerse = verse.reference.verse, placement = "at_offset", offset = it)
        }
        assertEquals(sections, chapter.copy(sections = sections).sections)
        assertEquals(verse.text, chapter.copy(sections = sections).verses.first().text)
    }

    @Test(expected = IllegalArgumentException::class)
    fun `within verse heading outside text rejects malformed package`() {
        val chapter = content.chapters.first()
        val verse = chapter.verses.first()
        chapter.copy(sections = listOf(BibleSection("Sai", withinVerse = verse.reference.verse,
            placement = "at_offset", offset = verse.text.length + 1)))
    }

    @Test fun `footer draws canonical source units without splitting ranged text`() {
        val ranged = rangeContent()
        val selected = (1..100).map { ranged.randomVerse(Random(it)) }
        assertTrue(selected.all { it in ranged.allVerses })
        assertEquals(setOf("1–2", "4"), selected.map { it.numberLabel }.toSet())
        assertTrue(selected.filter { it.endVerse == 2 }.all {
            it.reference.verse == 1 && it.text == ranged.allVerses.first().text
        })
    }
}
