package vn.ngoiloibible.data

import android.content.res.AssetManager
import org.json.JSONObject
import java.security.MessageDigest
import vn.ngoiloibible.BuildConfig
import vn.ngoiloibible.core.ContentPackageContract
import vn.ngoiloibible.core.ContentPackageMetadata
import vn.ngoiloibible.core.BibleBook
import vn.ngoiloibible.core.BibleChapter
import vn.ngoiloibible.core.BibleContent
import vn.ngoiloibible.core.BibleSection
import vn.ngoiloibible.core.BibleVerse
import vn.ngoiloibible.core.Reference

/** Variant-specific bundled corpus; technical packaging is not a distribution license. */
class BibleContentLoader(private val assets: AssetManager) {
    fun load(): BibleContent {
        val bytes = assets.open("bible_content.json").use { it.readBytes() }
        val manifest = JSONObject(assets.open("bible_content.manifest.json").bufferedReader(Charsets.UTF_8).use { it.readText() })
        val digest = MessageDigest.getInstance("SHA-256").digest(bytes).joinToString("") { "%02x".format(it) }
        val json = JSONObject(bytes.toString(Charsets.UTF_8))
        val source = json.getJSONObject("source")
        val sourceHash = source.getString("sha256")
        val editionId = ContentPackageContract.validate(ContentPackageMetadata(
            manifest.getString("schema_version"), manifest.getString("purpose"),
            manifest.getBoolean("release_ready"), manifest.getString("content_status"),
            manifest.getString("asset"), manifest.getString("asset_sha256"),
            manifest.getString("source_pdf_sha256"), manifest.getString("edition_id")
        ), BuildConfig.BUILD_TYPE, digest, sourceHash, source.getString("status"))
        val books = json.getJSONArray("books").let { array ->
            List(array.length()) { index ->
                val book = array.getJSONObject(index)
                BibleBook(book.getString("id"), book.getString("name"), book.getInt("chapters"))
            }
        }
        require(books.size == 66) { "Full PDF catalogue must contain all 66 books" }
        val chapters = json.getJSONArray("chapters").let { array ->
            List(array.length()) { index ->
                val chapter = array.getJSONObject(index)
                require(chapter.getString("status") == "full_corpus_unreviewed") { "Unexpected chapter review status" }
                val id = chapter.getString("bookId")
                val name = chapter.getString("bookName")
                val number = chapter.getInt("chapter")
                val verses = chapter.getJSONArray("verses").let { verses ->
                    List(verses.length()) { verseIndex ->
                        val verse = verses.getJSONObject(verseIndex)
                        val start = verse.getInt("number")
                        BibleVerse(Reference(id, number, start), name, verse.getString("text"),
                            endVerse = if (verse.has("endNumber")) verse.getInt("endNumber") else start)
                    }
                }
                val sections = chapter.optJSONArray("sections")?.let { sections ->
                    List(sections.length()) { sectionIndex ->
                        val section = sections.getJSONObject(sectionIndex)
                        BibleSection(section.getString("title"),
                            beforeVerse = if (section.has("beforeVerse")) section.getInt("beforeVerse") else null,
                            withinVerse = if (section.has("withinVerse")) section.getInt("withinVerse") else null,
                            placement = section.optString("placement").takeIf { it.isNotBlank() },
                            offset = if (section.has("offset")) section.getInt("offset") else null)
                    }
                }.orEmpty()
                BibleChapter(id, name, number, chapter.getString("title"), verses, sections)
            }
        }
        val content = BibleContent(editionId, books, chapters)
        require(chapters.size == books.sumOf { it.chapterCount }) { "Full content is missing declared chapters" }
        require(books.all { book -> (1..book.chapterCount).all { content.chapter(book.id, it) != null } }) {
            "Full content is missing a book/chapter"
        }
        val counts = manifest.getJSONObject("counts")
        require(counts.getInt("books") == books.size && counts.getInt("chapters") == chapters.size) { "Content catalogue count mismatch" }
        require(counts.getInt("verse_units") == content.allVerses.size) { "Content verse-unit count mismatch" }
        require(counts.getInt("covered_verse_labels") == content.allVerses.sumOf { it.endVerse - it.reference.verse + 1 }) {
            "Content verse-label count mismatch"
        }
        require(counts.getInt("range_units") == content.allVerses.count { it.endVerse > it.reference.verse }) {
            "Content range-unit count mismatch"
        }
        return content
    }
}
