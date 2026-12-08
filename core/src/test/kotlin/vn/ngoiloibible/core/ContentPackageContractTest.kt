package vn.ngoiloibible.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class ContentPackageContractTest {
    private val source = "a".repeat(64)
    private val asset = "b".repeat(64)
    private fun metadata(purpose: String = "debug_only_full_corpus") = ContentPackageMetadata(
        "1.0", purpose, false, "full_corpus_unreviewed", "bible_content.json", asset, source, "bb-full-${source.take(12)}-v1")
    private fun accepts(m: ContentPackageMetadata, variant: String = "debug", actual: String = asset, pdf: String = source) =
        ContentPackageContract.validate(m, variant, actual, pdf, "full_corpus_unreviewed")
    @Test fun `debug and release candidate retain the same edition without publication approval`() {
        assertEquals(accepts(metadata()), accepts(metadata("release_candidate_full_corpus"), "release"))
    }
    @Test fun `debug and release manifests cannot be interchanged`() {
        assertTrue(runCatching { accepts(metadata(), "release") }.isFailure)
        assertTrue(runCatching { accepts(metadata("release_candidate_full_corpus")) }.isFailure)
    }
    @Test fun `corrupt asset is rejected`() {
        assertTrue(runCatching { accepts(metadata(), actual = "c".repeat(64)) }.isFailure)
    }
    @Test fun `source and edition cannot silently change personal state identity`() {
        assertTrue(runCatching { accepts(metadata(), pdf = "d".repeat(64)) }.isFailure)
        assertTrue(runCatching { accepts(metadata().copy(editionId = "another-edition")) }.isFailure)
    }
    @Test fun `readiness and status cannot be relabelled approved`() {
        assertTrue(runCatching { accepts(metadata().copy(releaseReady = true)) }.isFailure)
        assertTrue(runCatching { accepts(metadata().copy(status = "approved")) }.isFailure)
    }
    @Test fun `unknown schema variant and asset names fail`() {
        assertTrue(runCatching { accepts(metadata().copy(schema = "2.0")) }.isFailure)
        assertTrue(runCatching { accepts(metadata(), variant = "unknown") }.isFailure)
        assertTrue(runCatching { accepts(metadata().copy(asset = "../other.json")) }.isFailure)
    }
}
