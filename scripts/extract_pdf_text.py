"""One-time, local PDF text extraction. Never saves the source password."""

from __future__ import annotations

import argparse
import getpass
import hashlib
import json
import os
from pathlib import Path
from datetime import datetime, timezone

from pypdf import PdfReader
import pypdf


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, default=Path("output/bible"))
    parser.add_argument("--password-env", default="BIBLE_PDF_PASSWORD")
    args = parser.parse_args()
    source = args.source.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(source)
    encrypted = reader.is_encrypted
    if encrypted:
        password = os.environ.get(args.password_env)
        if password is None:
            password = getpass.getpass("PDF password (not stored): ")
        result = reader.decrypt(password)
        del password
        if not result:
            raise SystemExit("Cannot open PDF with the supplied password.")

    paths = {"pages": output / "bb.pages.jsonl", "raw_text": output / "bb.raw.txt"}
    partial = {key: path.with_suffix(path.suffix + ".partial") for key, path in paths.items()}
    total_chars = 0
    empty_pages: list[int] = []
    replacement_pages: list[int] = []
    counts: list[int] = []
    with partial["pages"].open("w", encoding="utf-8", newline="\n") as page_file, partial[
        "raw_text"
    ].open("w", encoding="utf-8", newline="\n") as text_file:
        for number, page in enumerate(reader.pages, 1):
            text = (page.extract_text() or "").replace("\r\n", "\n").replace("\r", "\n")
            record = {
                "page": number,
                "width": float(page.mediabox.width),
                "height": float(page.mediabox.height),
                "char_count": len(text),
                "text": text,
            }
            page_file.write(json.dumps(record, ensure_ascii=False) + "\n")
            if number > 1:
                text_file.write("\n\f\n")
            text_file.write(f"[PDF PAGE {number:04d}]\n{text}\n")
            total_chars += len(text)
            counts.append(len(text))
            if not text.strip():
                empty_pages.append(number)
            if "\ufffd" in text:
                replacement_pages.append(number)
            if number % 100 == 0:
                print(f"Extracted {number}/{len(reader.pages)} pages", flush=True)

    for key, path in paths.items():
        partial[key].replace(path)
    manifest = {
        "schema_version": "1.0",
        "status": "extracted_text_unreviewed",
        "source": str(source),
        "source_size_bytes": source.stat().st_size,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "source_encrypted": encrypted,
        "source_metadata": {str(key): str(value) for key, value in (reader.metadata or {}).items()},
        "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
        "tool": {"name": "pypdf", "version": pypdf.__version__, "method": "extract_text"},
        "ocr_used": False,
        "page_count": len(reader.pages),
        "text_char_count": total_chars,
        "empty_pages": empty_pages,
        "replacement_character_pages": replacement_pages,
        "per_page_char_counts": counts,
        "files": {
            key: {
                "name": path.name,
                "size_bytes": path.stat().st_size,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
            for key, path in paths.items()
        },
        "limitations": [
            "PDF text-layer extraction is not a proofread edition.",
            "Line breaks, spacing, verse markers and reading order need source-page review.",
            "Translation identity and distribution rights are not inferred from file access.",
        ],
    }
    manifest_path = output / "bb.manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pages": len(reader.pages), "chars": total_chars, "empty_pages": empty_pages,
                      "replacement_character_pages": replacement_pages,
                      "manifest": str(manifest_path)}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
