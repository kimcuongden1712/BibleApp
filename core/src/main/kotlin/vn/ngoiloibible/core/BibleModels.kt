package vn.ngoiloibible.core

import kotlin.random.Random

/** A reference within one [BibleContent.editionId], never a display-list offset. */
data class Reference(val bookId: String, val chapter: Int, val verse: Int) {
    init {
        require(bookId.isNotBlank() && ':' !in bookId) { "Book ID must be non-empty and cannot contain ':'" }
        require(chapter > 0 && verse > 0) { "Chapter and verse must be positive" }
    }

    val key: String get() = "$bookId:$chapter:$verse"

    companion object {
        /** Malformed persisted references remain unresolved instead of silently becoming verse 1. */
        fun parse(value: String): Reference? {
            val pieces = value.split(':')
            if (pieces.size != 3) return null
            val chapter = pieces[1].toIntOrNull() ?: return null
            val verse = pieces[2].toIntOrNull() ?: return null
            return runCatching { Reference(pieces[0], chapter, verse) }.getOrNull()
        }
    }
}

data class BibleBook(val id: String, val name: String, val chapterCount: Int) {
    val displayName: String get() = BookLabels.name(id, name)
    init {
        require(id.isNotBlank() && ':' !in id)
        require(name.isNotBlank())
        require(chapterCount > 0)
    }
}

/** One source text unit, including a source range such as 1–2 without splitting its text. */
data class BibleVerse(
    val reference: Reference,
    val bookName: String,
    val text: String,
    val endVerse: Int = reference.verse,
) {
    init {
        require(bookName.isNotBlank())
        require(text.isNotBlank())
        require(endVerse >= reference.verse) { "Verse range ends before its starting label" }
    }

    val numberLabel: String get() = if (endVerse == reference.verse) reference.verse.toString() else "${reference.verse}–$endVerse"
    val address: String get() = "$bookName ${reference.chapter}:$numberLabel"
    val displayAddress: String get() = "${BookLabels.name(reference.bookId, bookName)} ${reference.chapter}:$numberLabel"
}

/** Source-preserved heading position; headings are excluded from searchable scripture. */
data class BibleSection(
    val title: String,
    val beforeVerse: Int? = null,
    val withinVerse: Int? = null,
    val placement: String? = null,
    val offset: Int? = null,
) {
    init {
        require(title.isNotBlank())
        require((beforeVerse != null) xor (withinVerse != null)) { "Section needs exactly one verse anchor" }
        require((beforeVerse ?: withinVerse ?: 0) > 0) { "Section verse anchor must be positive" }
        require(if (beforeVerse != null) placement == null && offset == null else
            (placement == "after_first_sentence" && offset == null) ||
                (placement == "at_offset" && offset != null && offset >= 0)) {
            "Unsupported section placement"
        }
    }
}

data class BibleChapter(
    val bookId: String,
    val bookName: String,
    val number: Int,
    val title: String,
    val verses: List<BibleVerse>,
    val sections: List<BibleSection> = emptyList(),
) {
    val displayBookName: String get() = BookLabels.name(bookId, bookName)
    init {
        require(bookId.isNotBlank() && bookName.isNotBlank())
        require(number > 0)
        require(verses.isNotEmpty())
        require(verses.map { it.reference.verse }.distinct().size == verses.size) { "Duplicate verse in chapter" }
        require(verses.all {
            it.reference.bookId == bookId && it.reference.chapter == number && it.bookName == bookName
        }) { "Verse belongs to another chapter/book" }
        val labels = mutableSetOf<Int>()
        verses.forEach { verse ->
            for (label in verse.reference.verse..verse.endVerse) {
                require(labels.add(label)) { "Overlapping verse labels in chapter" }
            }
        }
        require(sections.all { (it.beforeVerse ?: it.withinVerse ?: -1) in labels }) { "Section points to an absent verse" }
        require(sections.filter { it.placement == "at_offset" }.all { section ->
            val verse = verses.firstOrNull { it.reference.verse == section.withinVerse }
            verse != null && checkNotNull(section.offset) <= verse.text.length
        }) { "Section offset is outside its scripture unit" }
    }
}

data class ReadingSettings(val theme: String = "system", val fontSize: Float = 20f) {
    init {
        require(theme in setOf("system", "light", "dark"))
        require(fontSize.isFinite() && fontSize in 16f..40f)
    }
}

sealed interface ChapterNavigation {
    data class Available(val chapter: BibleChapter) : ChapterNavigation
    data class Unavailable(val book: BibleBook, val chapter: Int) : ChapterNavigation
    data object Boundary : ChapterNavigation
}

/**
 * Read-only content boundary shared by the native reader and JVM tests.
 * Book metadata may cover more chapters than are bundled in a deliberately partial
 * package. The full-corpus loader separately requires every declared chapter.
 */
data class BibleContent(
    val editionId: String,
    val books: List<BibleBook>,
    val chapters: List<BibleChapter>,
) {
    private val booksById = books.associateBy { it.id }
    private val chaptersByReference = chapters.associateBy { it.bookId to it.number }
    private val canonicalOrder = books.mapIndexed { index, book -> book.id to index }.toMap()

    val allVerses: List<BibleVerse> = chapters.sortedWith(
        compareBy<BibleChapter> { canonicalOrder[it.bookId] ?: Int.MAX_VALUE }.thenBy { it.number },
    ).flatMap { chapter -> chapter.verses.sortedBy { it.reference.verse } }

    // Every label covered by a source range resolves to the same canonical unit.
    // No synthetic text or reference is created for labels absent from the source.
    private val versesByReference = buildMap {
        allVerses.forEach { verse ->
            for (label in verse.reference.verse..verse.endVerse) {
                val reference = verse.reference.copy(verse = label)
                require(put(reference, verse) == null) { "Overlapping references in content" }
            }
        }
    }

    init {
        require(editionId.isNotBlank())
        require(books.isNotEmpty() && booksById.size == books.size) { "Empty or duplicate book metadata" }
        require(chapters.isNotEmpty() && chaptersByReference.size == chapters.size) { "Empty or duplicate chapters" }
        require(chapters.all { chapter ->
            booksById[chapter.bookId]?.let { book ->
                book.name == chapter.bookName && chapter.number <= book.chapterCount
            } == true
        }) { "Chapter does not match the declared book metadata" }
    }

    fun book(bookId: String): BibleBook? = booksById[bookId]
    fun chapter(bookId: String, number: Int): BibleChapter? = chaptersByReference[bookId to number]
    fun chapter(reference: Reference): BibleChapter? = chapter(reference.bookId, reference.chapter)
    fun verse(reference: Reference): BibleVerse? = versesByReference[reference]
    fun contains(reference: Reference): Boolean = reference in versesByReference
    fun initialReference(): Reference = allVerses.first().reference

    /** Caller chooses the cadence. Exclude the previous unit when there is another choice. */
    fun randomVerse(random: Random = Random.Default, excluding: Reference? = null): BibleVerse {
        if (excluding == null || allVerses.size == 1) return allVerses.random(random)
        val previous = verse(excluding)?.reference
        return allVerses.filter { it.reference != previous }.random(random)
    }

    /**
     * Move in declared book/chapter order. Missing bundled chapters return Unavailable;
     * they never get replaced by a different available chapter.
     */
    fun adjacentChapter(bookId: String, chapter: Int, direction: Int): ChapterNavigation {
        require(direction == -1 || direction == 1) { "Direction must be -1 or 1" }
        val index = books.indexOfFirst { it.id == bookId }
        require(index >= 0) { "Unknown book ID" }
        require(chapter in 1..books[index].chapterCount) { "Chapter outside book metadata" }
        var nextBookIndex = index
        var nextChapter = chapter + direction
        if (nextChapter < 1) {
            nextBookIndex--
            if (nextBookIndex < 0) return ChapterNavigation.Boundary
            nextChapter = books[nextBookIndex].chapterCount
        } else if (nextChapter > books[index].chapterCount) {
            nextBookIndex++
            if (nextBookIndex >= books.size) return ChapterNavigation.Boundary
            nextChapter = 1
        }
        val nextBook = books[nextBookIndex]
        return this.chapter(nextBook.id, nextChapter)?.let { ChapterNavigation.Available(it) }
            ?: ChapterNavigation.Unavailable(nextBook, nextChapter)
    }
}
