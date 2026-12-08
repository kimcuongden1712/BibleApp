package vn.ngoiloibible.core

import java.text.BreakIterator
import java.util.Locale

/** UTF-16 offsets into the unchanged display text, as used by Compose AnnotatedString. */
data class SearchTextMatch(val start: Int, val endExclusive: Int)

/** Maps the search engine's normalized matches back to the original text and diacritics. */
object SearchHighlight {
    private val whitespace = Regex("[\\s\\p{Z}]+")

    fun ranges(text: String, query: String, ignoreAccents: Boolean): List<SearchTextMatch> {
        val trimmed = query.trim()
        // Reference queries navigate to a passage; their book/number tokens are not scripture keywords.
        if (text.isEmpty() || trimmed.isEmpty() || ':' in trimmed) return emptyList()
        val tokens = BibleSearch.normalize(trimmed, ignoreAccents).split(whitespace).filter { it.isNotEmpty() }.distinct()
        if (tokens.none { token -> token.any(Char::isLetterOrDigit) }) return emptyList()
        val normalized = BibleSearch.normalize(text, ignoreAccents)
        if (normalized.isEmpty()) return emptyList()

        val starts = IntArray(normalized.length)
        val ends = IntArray(normalized.length)
        val clusters = mutableListOf<Pair<Int, Int>>()
        val pieces = mutableListOf<String>()
        val iterator = BreakIterator.getCharacterInstance(Locale.ROOT).apply { setText(text) }
        var start = iterator.first()
        var end = iterator.next()
        while (end != BreakIterator.DONE) {
            clusters += start to end
            pieces += BibleSearch.normalize(text.substring(start, end), ignoreAccents)
            start = end
            end = iterator.next()
        }

        if (pieces.joinToString("") == normalized) {
            var offset = 0
            clusters.forEachIndexed { index, (originalStart, originalEnd) ->
                repeat(pieces[index].length) {
                    starts[offset] = originalStart
                    ends[offset] = originalEnd
                    offset++
                }
            }
        } else {
            // Context-sensitive lowercase (for example Greek final sigma) must still use
            // the whole-string search representation. Prefix lengths retain its offsets.
            clusters.forEach { (originalStart, originalEnd) ->
                val normalizedStart = BibleSearch.normalize(text.substring(0, originalStart), ignoreAccents).length
                val normalizedEnd = BibleSearch.normalize(text.substring(0, originalEnd), ignoreAccents).length
                for (index in normalizedStart until normalizedEnd.coerceAtMost(normalized.length)) {
                    starts[index] = originalStart
                    ends[index] = originalEnd
                }
            }
        }

        val matches = tokens.flatMap { token ->
            // Keep whitespace tokenization and literal punctuation identical to BibleSearch.
            Regex("(?<![\\p{L}\\p{N}])${Regex.escape(token)}(?![\\p{L}\\p{N}])")
                .findAll(normalized).map { match ->
                    SearchTextMatch(starts[match.range.first], ends[match.range.last])
                }.filter { it.endExclusive > it.start }.toList()
        }.sortedWith(compareBy<SearchTextMatch> { it.start }.thenBy { it.endExclusive })

        val merged = mutableListOf<SearchTextMatch>()
        for (match in matches) {
            val previous = merged.lastOrNull()
            if (previous != null && match.start <= previous.endExclusive) {
                merged[merged.lastIndex] = SearchTextMatch(previous.start, maxOf(previous.endExclusive, match.endExclusive))
            } else merged += match
        }
        return merged
    }
}
