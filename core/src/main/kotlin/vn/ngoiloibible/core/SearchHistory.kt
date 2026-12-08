package vn.ngoiloibible.core

/** Only committed searches, newest first. No typed-prefix log or hidden extra history. */
object SearchHistory {
    private val whitespace = Regex("[\\s\\p{Z}]+")
    private fun clean(query: String) = query.trim().replace(whitespace, " ")
    private fun key(query: String) = BibleSearch.normalize(clean(query), false)
    fun remember(previous: List<String>, query: String): List<String> {
        val value = clean(query)
        return (if (value.isEmpty()) previous else listOf(value) + previous)
            .map(::clean).filter { it.isNotEmpty() }.distinctBy(::key).take(3)
    }
    fun valid(values: List<String>) = values.size <= 3 && remember(values, "") == values
}
