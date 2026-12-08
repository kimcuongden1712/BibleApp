package vn.ngoiloibible

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.After
import org.junit.Assert.*
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import vn.ngoiloibible.core.Reference
import vn.ngoiloibible.data.PersonalState
import vn.ngoiloibible.data.PersonalStateStore

@RunWith(AndroidJUnit4::class)
class PersonalStateStoreTest {
    private lateinit var directory: File
    @Before fun prepare() {
        directory = File(InstrumentationRegistry.getInstrumentation().targetContext.cacheDir, "store-test-${System.nanoTime()}")
        check(directory.mkdirs())
    }
    @After fun clean() { directory.deleteRecursively() }

    @Test fun stateRoundTripsAcrossNewStoreInstance() {
        val ref = Reference("sample-book", 2, 4)
        val original = PersonalState("sample", ref, setOf(ref), 27f, "dark", false)
        PersonalStateStore(directory, "sample").write(original)
        assertEquals(original, PersonalStateStore(directory, "sample").read())
    }

    @Test fun editionsKeepIndependentPersonalState() {
        val ref = Reference("sample-book", 1, 1)
        PersonalStateStore(directory, "edition-a").write(PersonalState("edition-a", ref, setOf(ref)))
        assertTrue(PersonalStateStore(directory, "edition-b").read().bookmarks.isEmpty())
        assertEquals(setOf(ref), PersonalStateStore(directory, "edition-a").read().bookmarks)
    }

    @Test fun unresolvedReferencesArePreservedInsteadOfRemapped() {
        val unknown = Reference("missing-book", 9, 99)
        val original = PersonalState("sample", unknown, setOf(unknown), unresolvedPosition = unknown)
        PersonalStateStore(directory, "sample").write(original)
        assertEquals(original, PersonalStateStore(directory, "sample").read())
    }

    @Test fun interruptedLegacyAtomicWriteRecoversBackup() {
        val ref = Reference("sample-book", 1, 1)
        val original = PersonalState("sample", ref, setOf(ref))
        val store = PersonalStateStore(directory, "sample")
        store.write(original)
        val base = File(directory, "personal-sample.json")
        assertTrue(base.renameTo(File(directory, base.name + ".bak")))
        assertEquals(original, PersonalStateStore(directory, "sample").read())
    }

    @Test fun corruptStateIsReportedAndNotSilentlyRewritten() {
        val base = File(directory, "personal-sample.json")
        base.writeText("broken state")
        assertTrue(runCatching { PersonalStateStore(directory, "sample").read() }.isFailure)
        assertEquals("broken state", base.readText())
    }

    @Test fun searchHistoryRoundTripsAtMostThreeAndLegacyStateStillLoads() {
        val store = PersonalStateStore(directory, "sample")
        store.write(PersonalState("sample", searchHistory = listOf("Đức Chúa Trời", "TT 23:1", "Giăng (GI) 1:1")))
        assertEquals(listOf("Đức Chúa Trời", "TT 23:1", "Giăng (GI) 1:1"), PersonalStateStore(directory, "sample").read().searchHistory)
        assertTrue(runCatching { store.write(PersonalState("sample", searchHistory = listOf("a","b","c","d"))) }.isFailure)
        val file = File(directory, "personal-sample.json")
        val json = org.json.JSONObject(file.readText()).apply { remove("searchHistory") }
        file.writeText(json.toString())
        assertEquals(emptyList<String>(), store.read().searchHistory)
    }

    @Test fun readingHintPreferenceRoundTripsAndDefaultsVisibleForLegacyState() {
        val store = PersonalStateStore(directory, "sample")
        store.write(PersonalState("sample", readingHintDismissed = true))
        assertTrue(PersonalStateStore(directory, "sample").read().readingHintDismissed)
        val base = File(directory, "personal-sample.json")
        val json = org.json.JSONObject(base.readText()).apply { remove("readingHintDismissed") }
        base.writeText(json.toString())
        assertFalse(store.read().readingHintDismissed)
    }

    @Test fun blockedCommitDoesNotReturnSuccessOrRemoveExistingTarget() {
        val base = File(directory, "personal-sample.json")
        check(base.mkdir())
        val sentinel = File(base, "keep.txt").apply { writeText("existing data") }
        assertTrue(runCatching { PersonalStateStore(directory, "sample").write(PersonalState("sample")) }.isFailure)
        assertEquals("existing data", sentinel.readText())
    }
}
