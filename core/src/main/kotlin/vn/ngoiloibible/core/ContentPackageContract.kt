package vn.ngoiloibible.core

/** Technical integrity only; local release packaging is not publication approval. */
data class ContentPackageMetadata(
    val schema: String, val purpose: String, val releaseReady: Boolean, val status: String,
    val asset: String, val assetHash: String, val pdfHash: String, val editionId: String,
)

object ContentPackageContract {
    fun validate(m: ContentPackageMetadata, variant: String, actualHash: String, sourceHash: String, sourceStatus: String): String {
        val purpose = when (variant) {
            "debug" -> "debug_only_full_corpus"
            "release" -> "release_candidate_full_corpus"
            else -> error("Unsupported content build variant")
        }
        require(m.schema == "1.0") { "Unsupported content manifest schema" }
        require(m.purpose == purpose) { "Content package belongs to another build variant" }
        require(!m.releaseReady) { "Reviewed release content requires its own approved contract" }
        require(m.status == "full_corpus_unreviewed" && sourceStatus == m.status) { "Content review status mismatch" }
        require(m.asset == "bible_content.json") { "Unexpected content asset name" }
        require(actualHash.matches(Regex("[0-9a-f]{64}")) && m.assetHash == actualHash) { "Bundled content checksum mismatch" }
        require(sourceHash.matches(Regex("[0-9a-f]{64}")) && m.pdfHash == sourceHash) { "PDF source checksum mismatch" }
        val edition = "bb-full-${sourceHash.take(12)}-v1"
        require(m.editionId == edition) { "Content edition identity mismatch" }
        return edition
    }
}
