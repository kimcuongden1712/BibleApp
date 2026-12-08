package vn.ngoiloibible.core

import java.text.Normalizer
import java.util.Locale

sealed interface SearchResult {
    data object EmptyQuery : SearchResult
    data class Matches(val verses: List<BibleVerse>) : SearchResult
    data class AmbiguousBooks(val books: List<BibleBook>, val chapter: Int, val verse: Int) : SearchResult
    data class InvalidReference(val message: String) : SearchResult
    data class UnavailableChapter(val book: BibleBook, val chapter: Int) : SearchResult
}

/**
 * Literal whole-token search over a single edition. Aliases are injected by book ID
 * so a reviewed alias catalogue can replace the explicitly limited initial set.
 * Construct on an IO worker: both normalized views of the corpus are cached once.
 */
class BibleSearch(
    private val content: BibleContent,
    private val aliases: Map<String, List<String>> = initialAliases,
) {
    private data class IndexedVerse(val verse: BibleVerse, val strictText: String, val foldedText: String)
    private val indexedVerses = content.allVerses.map { verse ->
        IndexedVerse(verse, normalize(verse.text, false), normalize(verse.text, true))
    }
    private val bookNames = content.books.associateWith { bookToken(it.name) }
    private val aliasTokens = content.books.associateWith { book -> aliases[book.id].orEmpty().map(::bookToken).toSet() }

    fun search(query: String, ignoreAccents: Boolean = true): SearchResult {
        val trimmed = query.trim()
        if (trimmed.isEmpty()) return SearchResult.EmptyQuery
        val address = referencePattern.matchEntire(trimmed)
        if (address != null) {
            val chapter = address.groupValues[2].toIntOrNull()
            val verse = address.groupValues[3].toIntOrNull()
            if (chapter == null || verse == null || chapter < 1 || verse < 1) {
                return SearchResult.InvalidReference("Số chương và số câu phải bắt đầu từ 1.")
            }
            val candidates = lookupBooks(address.groupValues[1])
            if (candidates.isEmpty()) return SearchResult.InvalidReference("Chưa nhận ra tên sách. Hãy kiểm tra tên hoặc tên viết tắt.")
            if (candidates.size > 1) return SearchResult.AmbiguousBooks(candidates, chapter, verse)
            val book = candidates.single()
            if (chapter > book.chapterCount) return SearchResult.InvalidReference("${book.displayName} không có chương $chapter.")
            val passage = content.chapter(book.id, chapter) ?: return SearchResult.UnavailableChapter(book, chapter)
            val found = content.verse(Reference(passage.bookId, passage.number, verse))
                ?: return SearchResult.InvalidReference("${book.displayName} $chapter không có câu $verse.")
            return SearchResult.Matches(listOf(found))
        }
        if (':' in trimmed) return SearchResult.InvalidReference("Nhập theo dạng tên sách chương:câu, ví dụ STK 1:1.")

        // BR-05 splits the query by whitespace. Punctuation inside a token remains
        // literal: "ánh,sáng" must not silently become the two words "ánh sáng".
        val tokens = normalize(trimmed, ignoreAccents).split(whitespace).distinct()
        if (tokens.none { token -> token.any(Char::isLetterOrDigit) }) return SearchResult.Matches(emptyList())
        val patterns = tokens.map { token ->
            Regex("(?<![\\p{L}\\p{N}])${Regex.escape(token)}(?![\\p{L}\\p{N}])")
        }
        val results = indexedVerses.filter { indexed ->
            val text = if (ignoreAccents) indexed.foldedText else indexed.strictText
            patterns.all { pattern -> pattern.containsMatchIn(text) }
        }
        // Preserve whole-token AND matching; only promote the contiguous ordered phrase.
        // Source wrapping/extra whitespace is equivalent to a word separator.
        val phrase = normalize(trimmed, ignoreAccents).split(whitespace).joinToString("\\s+") { Regex.escape(it) }
        val phrasePattern = Regex("(?<![\\p{L}\\p{N}])$phrase(?![\\p{L}\\p{N}])")
        val (contiguous, remaining) = results.partition { indexed ->
            val text = if (ignoreAccents) indexed.foldedText else indexed.strictText
            phrasePattern.containsMatchIn(text.replace(whitespace, " "))
        }
        return SearchResult.Matches((contiguous + remaining).map { it.verse })
    }

    fun lookupBooks(name: String): List<BibleBook> {
        val token = bookToken(name)
        if (token.isEmpty()) return emptyList()
        val exact = content.books.filter { bookNames[it] == token }
        if (exact.isNotEmpty()) return exact
        val displayed = content.books.filter { bookToken(it.displayName) == token }
        if (displayed.isNotEmpty()) return displayed
        val matchingAliases = content.books.filter { book ->
            token in aliasTokens[book].orEmpty()
        }
        if (matchingAliases.isNotEmpty()) return matchingAliases
        // A single initial may identify multiple books. Expose every candidate,
        // including a book whose requested chapter is not part of a partial package.
        return if (token.length == 1) content.books.filter { bookNames[it]!!.startsWith(token) } else emptyList()
    }

    companion object {
        val initialAliases: Map<String, List<String>> = BookLabels.abbreviations.mapValues { listOf(it.value) }.toMutableMap().apply {
            val legacy = mapOf(
            "source-book-001" to listOf("STK", "Sang The", "Genesis", "Gen"),
            "source-book-019" to listOf("TT", "Thi", "Thi Thien", "Psalm", "Psalms", "Ps"),
            "source-book-043" to listOf("Gi", "Giang", "John", "Jn"),
            )
            legacy.forEach { (id, values) -> put(id, (get(id).orEmpty() + values).distinct()) }
        }.toMap()
        private val referencePattern = Regex("^(.+?)[\\s\\p{Z}]*(\\d+)[\\s\\p{Z}]*:[\\s\\p{Z}]*(\\d+)[\\s\\p{Z}]*$")
        private val whitespace = Regex("[\\s\\p{Z}]+")
        private val combiningMarks = Regex("\\p{M}+")
        private val nonBookToken = Regex("[^\\p{L}\\p{N}]")

        fun normalize(value: String, ignoreAccents: Boolean): String {
            val lower = Normalizer.normalize(value, Normalizer.Form.NFC).lowercase(Locale.ROOT)
            return if (ignoreAccents) Normalizer.normalize(lower, Normalizer.Form.NFD)
                .replace(combiningMarks, "").replace('đ', 'd') else lower
        }

        private fun bookToken(value: String): String = normalize(value, true).replace(nonBookToken, "")
    }
}
