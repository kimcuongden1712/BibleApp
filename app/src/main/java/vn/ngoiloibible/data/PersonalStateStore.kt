package vn.ngoiloibible.data

import android.util.AtomicFile
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.core.SearchHistory

data class PersonalState(
    val editionId: String,
    val position: Reference? = null,
    val bookmarks: Set<Reference> = emptySet(),
    val fontSize: Float = 20f,
    val theme: String = "system",
    val ignoreAccents: Boolean = true,
    val unresolvedPosition: Reference? = null,
    val searchHistory: List<String> = emptyList(),
    val readingHintDismissed: Boolean = false,
)

/** Private edition-scoped state; commit returns only after the atomic write succeeds. */
class PersonalStateStore(directory: File, editionId: String) {
    private val edition = editionId
    init { require(editionId.matches(Regex("[a-zA-Z0-9_-]+"))) { "Edition ID must be a safe stable key" } }
    private val file = AtomicFile(File(directory, "personal-$editionId.json"))

    fun read(): PersonalState {
        // openRead restores AtomicFile's legacy backup if a crash left no base.
        if (!file.baseFile.exists() && !File(file.baseFile.path + ".bak").exists()) return PersonalState(edition)
        val json = JSONObject(file.openRead().bufferedReader(Charsets.UTF_8).use { it.readText() })
        require(json.getInt("schemaVersion") == 1) { "Unsupported personal-state schema" }
        require(json.getString("editionId") == edition) { "State belongs to another edition" }
        val bookmarks = json.getJSONArray("bookmarks").let { array ->
            List(array.length()) { index -> Reference.parse(array.getString(index)) ?: error("Invalid saved reference") }.toSet()
        }
        val position = json.optString("position").takeIf { it.isNotBlank() }?.let { Reference.parse(it) ?: error("Invalid reading position") }
        val unresolved = json.optString("unresolvedPosition").takeIf { it.isNotBlank() }?.let { Reference.parse(it) ?: error("Invalid unresolved reading position") }
        val font = json.getDouble("fontSize").toFloat()
        val theme = json.getString("theme")
        require(font.isFinite() && font in 16f..40f && theme in listOf("light", "dark", "system"))
        val history = if (!json.has("searchHistory")) emptyList() else json.getJSONArray("searchHistory").let { array ->
            require(array.length() <= 3) { "Search history exceeds three entries" }
            List(array.length()) { index -> array.getString(index) }
        }
        require(SearchHistory.valid(history)) { "Invalid search history" }
        val hintDismissed = if (json.has("readingHintDismissed")) json.getBoolean("readingHintDismissed") else false
        return PersonalState(edition, position, bookmarks, font, theme, json.getBoolean("ignoreAccents"), unresolved, history, hintDismissed)
    }

    fun write(state: PersonalState) {
        require(state.editionId == edition)
        require(SearchHistory.valid(state.searchHistory)) { "Invalid search history" }
        require(state.fontSize.isFinite() && state.fontSize in 16f..40f && state.theme in listOf("light", "dark", "system"))
        val json = JSONObject().put("schemaVersion", 1).put("editionId", edition)
            .put("position", state.position?.key ?: "")
            .put("unresolvedPosition", state.unresolvedPosition?.key ?: "")
            .put("bookmarks", JSONArray(state.bookmarks.sortedBy { it.key }.map { it.key }))
            .put("fontSize", state.fontSize).put("theme", state.theme).put("ignoreAccents", state.ignoreAccents)
            .put("searchHistory", JSONArray(state.searchHistory))
            .put("readingHintDismissed", state.readingHintDismissed)
        val bytes = json.toString().toByteArray(Charsets.UTF_8)
        val output = file.startWrite()
        try {
            output.write(bytes)
            file.finishWrite(output)
        } catch (error: Exception) {
            file.failWrite(output)
            throw error
        }
        // AtomicFile can log some rename failures rather than throw. A failed
        // commit must not become a success notification in the view model.
        check(file.openRead().use { it.readBytes() }.contentEquals(bytes)) { "Personal-state commit verification failed" }
    }
}
