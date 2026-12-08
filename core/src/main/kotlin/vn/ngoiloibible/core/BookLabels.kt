package vn.ngoiloibible.core

/** PO-approved catalogue. IDs and source names remain unchanged. */
object BookLabels {
    val abbreviations: Map<String, String> = (
        "STK XAC LV DSK PTL GS CQX RT 1SM 2SM 1V 2V 1SK 2SK EXR NHM EXT GIOP TT CN TD NC ES GR CT EXC DN OS GE AM AD GN MIC NH HBC SPN AG XCR ML " +
        "MT MC LC GI CV RM 1CO 2CO GL EP PL CL 1TE 2TE 1TI 2TI TIT PLM HB GC 1PH 2PH 1GI 2GI 3GI GD KH"
    ).split(" ").mapIndexed { index, code -> "source-book-${(index + 1).toString().padStart(3, '0')}" to code }.toMap()

    fun name(bookId: String, sourceName: String): String = abbreviations[bookId]?.let { "$sourceName ($it)" } ?: sourceName
}
