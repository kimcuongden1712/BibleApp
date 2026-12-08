"""Read-only evidence capture; writes only this audit's inventory and observations.

Run with Python 3.10+ standard library:
    python docs/audits/2026-10-25/capture_audit.py --root .
No build/test/feature scripts or remote services are executed. Existing files are
read and hashed, never changed. Reports are evidence, not product approval.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
from urllib.parse import unquote


DOC_PURPOSE = {
    "README.md": "Existing project entry point, phase/scope claims and document links.",
    "docs/01-yeu-cau-san-pham.md": "Product scope, assumptions, FR/NFR, business rules, data concepts and risks.",
    "docs/02-khao-sat-va-quyet-dinh.md": "Research plan, owner-discovery statements and open product decisions.",
    "docs/03-product-backlog.md": "Prioritized user stories and acceptance criteria, release dependencies.",
    "docs/04-chuyen-doi-pdf-mot-lan.md": "One-time PDF pipeline, observed extraction facts and proposed release-content acceptance.",
    "docs/05-ten-ung-dung-va-aso.md": "Name/ASO research and selected official name; recommendations remain distinct from approval.",
    "docs/06-nen-tang-va-lo-trinh.md": "Proposed platform, store-cost research and phased roadmap; not a release authorization.",
    "docs/07-thiet-ke-ux-va-handoff.md": "UX flows, frame inventory, tokens, component/handoff rules and FR-to-screen links.",
    "docs/08-danh-gia-ux-va-do-phu-requirements.md": "Historical UX evaluation, UX-01..12 and requirement-coverage assessment.",
    "docs/09-cap-nhat-thiet-ke-sau-ux-review.md": "Historical v0.2 UX resolution log, recorded tests and unresolved Figma work.",
    "docs/10-cai-dat-gop-y-va-cau-kinh.md": "v0.3 settings/feedback/footer change log and distinction between preview and real sending.",
    "design/README.md": "Prototype entry point, assets, limitations, review tasks and reproduction guidance.",
    "output/bible/README.md": "Data handoff, artifact roles, extraction evidence and unreviewed-content limitations.",
    "scripts/figma/05-ux-revision-pending.md": "Pending native Figma repair order and recorded quota/guest-access blockers.",
}

# Peer UX audit inspected these stored images during this audit. This records
# that bounded review; it does not claim a live Figma/native acceptance test.
MANUALLY_VIEWED_IMAGES = {
    "design/screens/figma-native-picker-known-issue.png",
    "design/mockup-overview.png",
    "design/screens/09-feedback.png",
    "design/screens/11-settings-footer-live.png",
}


def image_metadata(raw: bytes) -> dict:
    if raw.startswith(b"\x89PNG\r\n\x1a\n") and len(raw) >= 24:
        return {"image_format": "PNG", "dimensions": list(struct.unpack(">II", raw[16:24]))}
    if raw.startswith(b"\xff\xd8"):
        pos = 2
        sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
        while pos + 3 < len(raw):
            if raw[pos] != 0xFF:
                pos += 1
                continue
            while pos < len(raw) and raw[pos] == 0xFF:
                pos += 1
            if pos >= len(raw):
                break
            marker = raw[pos]
            pos += 1
            if marker in {0xD9, 0xDA}:
                break
            if marker in {0x00, 0x01, 0xD8} or 0xD0 <= marker <= 0xD7:
                continue
            if pos + 2 > len(raw):
                break
            length = int.from_bytes(raw[pos:pos+2], "big")
            if length < 2 or pos + length > len(raw):
                break
            if marker in sof and length >= 7:
                height, width = struct.unpack(">HH", raw[pos+3:pos+7])
                return {"image_format": "JPEG", "dimensions": [width, height]}
            pos += length
        return {"image_format": "JPEG", "dimensions": "unavailable from header scan"}
    return {"image_format": "unknown binary image", "dimensions": "unavailable"}


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def command(root: Path, args: list[str]) -> dict:
    try:
        p = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=20)
        return {"command": args, "exit_code": p.returncode,
                "stdout": p.stdout.strip(), "stderr": p.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"command": args, "exit_code": None, "unavailable": type(error).__name__}


def md_targets(text: str) -> list[str]:
    # Includes image targets; fragments and external URLs are not local files.
    found = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
    return [x.strip().strip("<>") for x in found
            if not re.match(r"^(?:[a-z]+://|mailto:|#)", x, re.I)]


def role(name: str) -> tuple[str, str, str, list[str], str]:
    """Purpose, document status, recommended action, known deps, audit caveat."""
    if name in DOC_PURPOSE:
        historical = name.startswith(("docs/08", "docs/09", "scripts/figma/05"))
        return DOC_PURPOSE[name], "historical" if historical else "draft", "retain; merge by topic after approval", [], "Owner accepted direction for prototype; no blanket document/baseline approval inferred."
    fixed = {
        "design/prototype-app.js": ("Interactive sample reader/search/bookmarks/settings/feedback behavior.", ["design/prototype-data.js", "design/prototype-fragment.html"], "Browser prototype only; feedback never submitted; optional host state integration."),
        "design/prototype-fragment.html": ("Editable mobile mockup markup and scoped CSS with data/app insertion slots.", ["design/prototype-app.js", "design/prototype-data.js"], "Design revision does not certify native implementation or PO approval."),
        "design/prototype-shell.html": ("Standalone review wrapper, responsive viewport rules and local icon script.", ["design/prototype-fragment.html", "design/assets/lucide.min.js"], "Requires assembled prototype; this wrapper alone is not an app."),
        "design/prototype.html": ("Generated standalone interactive web prototype, current review surface.", ["scripts/build_prototype.py", "design/prototype-fragment.html", "design/prototype-shell.html", "design/prototype-app.js", "design/prototype-data.js"], "Derived file; native Android/offline lifecycle claims unavailable."),
        "design/prototype-data.json": ("Readable fixture metadata and 113 source-linked sample verses.", ["output/bible/bb.pages.jsonl", "output/bible/bb.structured.json"], "No fixture generator or content approval; equivalent JS copy checked separately."),
        "design/prototype-data.js": ("Runtime assignment of the JSON sample fixture for prototype and build.", ["design/prototype-data.json"], "Parallel data copy; no regeneration command found; not release content."),
        "design/tokens.json": ("Current design decisions for color, type, spacing and components.", ["docs/07-thiet-ke-ux-va-handoff.md"], "Figma generated foundation script embeds older token version."),
        "scripts/build_prototype.py": ("Assemble editable sources into standalone and inline review copies; copy icons.", ["design/prototype-fragment.html", "design/prototype-shell.html", "design/prototype-data.js", "design/prototype-app.js"], "Hardcoded external visualization/runtime paths; no dependency lockfile."),
        "scripts/extract_pdf_text.py": ("One-time pypdf text-layer extraction to JSONL/TXT and checksum manifest.", ["external:source-pdf"], "Requires Python/pypdf and supplied password at runtime; no proofread approval."),
        "scripts/structure_bible_text.py": ("Source-specific chapter draft parser and exact line reconstruction verifier.", ["output/bible/bb.pages.jsonl", "output/bible/bb.manifest.json"], "Candidate markers are not verified verse boundaries."),
        "scripts/verify_prototype.cjs": ("Browser regression checks and ten screenshot states.", ["design/prototype.html"], "Absolute Playwright/Chrome paths; no stable requirement IDs; execution not rerun in audit."),
        "scripts/verify_prototype_failures.cjs": ("Four isolated browser storage-write failure/retry checks.", ["design/prototype.html"], "Not native durability testing; absolute runtime paths; not rerun in audit."),
        "scripts/export_prototype_screens.cjs": ("Export eight representative screenshot states using isolated fixture setup.", ["design/prototype.html"], "Overwrites screenshots; not executed by this audit; absolute runtime paths."),
        "scripts/export_mockup_overview.py": ("Assemble eight exported screenshots into review board.", [f"design/screens/{n}" for n in ["01-reader.png", "02-picker.png", "03-search.png", "04-saved.png", "05-appearance.png", "06-reader-dark.png", "07-search-empty.png", "08-settings.png"]], "Pillow and Windows font paths; overview excludes additional feedback states."),
        "design/assets/lucide.min.js": ("Bundled Lucide browser icon library.", ["design/assets/lucide-LICENSE"], "Read as bundled vendor JS; license is not a license for Bible text."),
        "design/assets/lucide-LICENSE": ("Bundled Lucide ISC and inherited Feather MIT notices.", ["design/assets/lucide.min.js"], "Project/application and Bible-content licenses remain separate."),
        "tmp/prototype-inline-preview.html": ("Earlier temporary wrapped preview copy.", ["design/prototype-fragment.html"], "Stale: no current revision/feedback; generation provenance incomplete."),
    }
    if name in fixed:
        purpose, deps, caveat = fixed[name]
        return purpose, "historical" if name.startswith("tmp/") else "draft", "retain; investigate" if name.endswith((".js", ".cjs", ".py")) else "retain", deps, caveat
    if name.startswith("output/bible/"):
        roles = {
            "bb.manifest.json": ("Extraction provenance, source/tool metadata, per-page counts and raw output checksums.", ["scripts/extract_pdf_text.py", "external:source-pdf", "output/bible/bb.pages.jsonl", "output/bible/bb.raw.txt"]),
            "bb.pages.jsonl": ("2,422 page records with text, dimensions, page IDs and character counts.", ["scripts/extract_pdf_text.py", "external:source-pdf"]),
            "bb.raw.txt": ("Unproofread full extracted text with PDF-page markers.", ["scripts/extract_pdf_text.py", "external:source-pdf"]),
            "bb.structured.json": ("Draft 66-book/1,189-chapter schema with source blocks and candidate marker positions.", ["scripts/structure_bible_text.py", "output/bible/bb.pages.jsonl"]),
            "bb.reading.txt": ("Readable source-preserving chapter draft with source-page markers.", ["scripts/structure_bible_text.py", "output/bible/bb.pages.jsonl"]),
            "bb.structure-report.json": ("Parser verification, output hashes, 20 heading variants and 40 candidate-issue chapters.", ["scripts/structure_bible_text.py", "output/bible/bb.structured.json", "output/bible/bb.reading.txt"]),
            "bb.raw-qa.json": ("Historical extraction checks and recorded sample comparison/visual review.", ["output/bible/bb.pages.jsonl", "output/bible/bb.raw.txt", "output/bible/bb.manifest.json", "tmp/pdfs/source-review"]),
            "bb.delivery-check.json": ("Historical handoff line-accounting/checksum/link checks.", ["output/bible/bb.structured.json", "output/bible/bb.structure-report.json", "scripts/structure_bible_text.py"]),
        }
        purpose, deps = roles.get(Path(name).name, ("Data pipeline artifact.", ["scripts/structure_bible_text.py"]))
        historical = name.endswith(("manifest.json", "qa.json", "report.json", "check.json"))
        return purpose, "historical" if historical else "draft", "retain; investigate content approval", deps, "Preservation/checksum evidence does not prove edition identity, licensing or proofreading; some QA producer commands unavailable."
    if name in ["design/prototype-qa.json", "design/prototype-failure-qa.json"]:
        script = "scripts/verify_prototype_failures.cjs" if "failure" in name else "scripts/verify_prototype.cjs"
        return "Recorded browser test results bound to assembled HTML SHA-256.", "historical", "retain; add requirement mapping after approval", [script, "design/prototype.html"], "Report and code inspected/hash checked; tests not rerun; no native acceptance inferred."
    if name.startswith("design/figma-"):
        generator = "scripts/figma/01-foundations.js" if "foundation" in name or "icon" in name else "scripts/figma/02-screens.js" if "screens" in name else "scripts/figma/03-polish-and-prototype.js"
        return "Historical Figma execution ledger, identifiers or handoff/blocker evidence.", "historical", "retain; reconcile with latest handoff", [generator, "external:figma-file"], "Local ledger inspected; current remote canvas unavailable/uninspected; earlier completion claims conflict with later QA blocker."
    if name.startswith("scripts/figma/"):
        deps = ["design/tokens.json", "design/prototype-data.json", "design/figma-foundations.json", "design/figma-screens.json", "external:figma-file"]
        return "Figma Plugin API construction/repair source or captured generated execution script.", "historical" if ".generated." in name else "draft", "retain; investigate source/generated divergence", deps, "External write script not run; generated snapshots embed old data/tokens and some code differs from base."
    if name.endswith(".png"):
        if name.startswith("tmp/pdfs/"):
            return "PDF source-page review image or contact sheet.", "historical", "retain as source-review evidence", ["external:source-pdf", "output/bible/bb.raw-qa.json"], "Stored image dimensions/header/hash inspected; not a new visual proofread."
        if "figma-" in name:
            return "Native Figma screenshot evidence, known defect or guest-session blocker.", "historical", "retain", ["external:figma-file", "design/figma-handoff.json"], "Stored image metadata/hash inspected; not a current live-canvas evaluation."
        deps = ["design/prototype.html", "scripts/verify_prototype.cjs"]
        if "overview" in name: deps = ["scripts/export_mockup_overview.py", "design/screens"]
        return "Prototype screenshot/review board or UI audit evidence.", "historical", "retain; reference current revision explicitly", deps, "Stored image dimensions/header/hash inspected; screenshots can be overwritten by export scripts and are not executable acceptance tests."
    return "Artifact requiring owner classification.", "unknown", "investigate", [], "Content inspected as available; authority unknown."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--source-pdf", type=Path)
    parser.add_argument("--inline-path", type=Path)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    audit = Path(__file__).resolve().parent
    # Do not execute this script from a copied location that could write elsewhere.
    if not audit.is_relative_to(root / "docs" / "audits"):
        raise SystemExit("Keep capture_audit.py under <root>/docs/audits/<audit-date>/.")
    originals = sorted([p for p in root.rglob("*") if p.is_file()
                        and not p.is_relative_to(audit) and ".git" not in p.relative_to(root).parts],
                       key=lambda p: p.relative_to(root).as_posix().casefold())
    evidence = {"captured_at_utc": datetime.now(timezone.utc).isoformat(),
                "scope": "Stage 1/2 audit only; no consolidation, approval, build or test execution.",
                "root": str(root), "audit_directory": str(audit), "original_file_count": len(originals),
                "original_files": {}, "content_observations": {}, "markdown_local_targets": [],
                "limitations": ["Git history and branch unavailable when git commands fail.",
                    "All stored images inspected structurally; four explicitly listed images also visually reviewed by the peer UX audit agent, not a live-canvas/native acceptance test.",
                    "PDF hashed without decryption; no source proofreading or rights determination.",
                    "Remote Figma is a reference; no authenticated canvas read or external change.",
                    "Conversation evidence is partial and has no export/message IDs or per-message timestamps.",
                    "Existing test reports inspected and hashes verified; tests not rerun."]}
    texts, parsed, rows = {}, {}, []
    for index, p in enumerate(originals, 1):
        name = p.relative_to(root).as_posix()
        purpose, status, action, deps, caveat = role(name)
        raw = p.read_bytes()
        info = {"size_bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                "modified_at_utc": datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat()}
        evidence["original_files"][name] = info
        version = "not declared"
        kind = p.suffix.lstrip(".") or "license/text"
        if p.suffix.lower() in {".png", ".jpg", ".jpeg"} or raw.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8")):
            info.update(image_metadata(raw))
            kind = "image/" + info["image_format"].lower()
            info["inspection"] = "Stored binary image signature/header dimensions and full byte hash; no UTF-8 interpretation"
            info["visually_reviewed_during_audit"] = name in MANUALLY_VIEWED_IMAGES
            if name in MANUALLY_VIEWED_IMAGES:
                note = " Visually viewed as a stored image by peer UX audit agent; not rerendered, not a live Figma canvas or native acceptance test."
                info["inspection"] += note
                caveat += note
            if p.suffix.lower() == ".png" and info["image_format"] == "JPEG":
                info["filename_format_mismatch"] = True
                caveat += " Filename .png contains JPEG bytes; format detected by signature."
        else:
            try:
                t = raw.decode("utf-8")
                # Match Path.read_text universal-newline behavior used by builder;
                # original byte hashes and decoded character counts remain intact.
                texts[name] = t.replace("\r\n", "\n").replace("\r", "\n")
                info.update({"utf8_valid": True, "character_count": len(t), "line_count": len(t.splitlines()),
                             "inspection": "Entire UTF-8 content read; text/code inspected; structured content parsed when applicable"})
                if p.suffix == ".json":
                    obj = json.loads(t); parsed[name] = obj
                    evidence["content_observations"][name] = {"top_level_keys": list(obj) if isinstance(obj, dict) else "array", "declared_status": obj.get("status") if isinstance(obj, dict) else None}
                    if isinstance(obj, dict):
                        version = str(obj.get("version", obj.get("schema_version", obj.get("parser_version", "not declared"))))
                elif p.suffix == ".jsonl":
                    obj = [json.loads(line) for line in t.splitlines() if line.strip()]; parsed[name] = obj
                    evidence["content_observations"][name] = {"record_count": len(obj), "record_keys": list(obj[0]) if obj else []}
                else:
                    m = re.search(r'(?:data-revision=["\']|PARSER_VERSION\s*=\s*["\'])([0-9.]+)', t)
                    if m: version = m[1]
                    if p.suffix == ".md":
                        first = t.splitlines()[:8]
                        version_line = next((line for line in first if re.search(r"phiên bản|version|Ngày|Recorded", line, re.I)), None)
                        if version_line: version = version_line[:220]
                        for target in md_targets(t):
                            destination = unquote(target.split("#", 1)[0])
                            resolved = (p.parent / destination).resolve()
                            exists = resolved.exists()
                            evidence["markdown_local_targets"].append({"source": name, "target": target, "exists": exists})
                            try: deps.append(resolved.relative_to(root).as_posix())
                            except ValueError: deps.append("external:" + target)
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                info["inspection_error"] = type(error).__name__
                caveat += " Content decoding/parsing unavailable."
        rows.append({"artifact_id": f"ART-{index:03d}", "name": p.name, "current_location": name,
            "artifact_type": kind, "purpose_scope": purpose, "version_or_declared_revision": version,
            "last_modified_utc": info["modified_at_utc"], "status": status,
            "status_basis": "Audit classification only; no blanket owner approval inferred.",
            "dependencies_references": " | ".join(dict.fromkeys(deps)) or "No explicit dependency found; investigate before moving.",
            "conflicts_duplicates_gaps": caveat, "recommended_action": action,
            "inspection_limits": info.get("inspection", "Binary metadata/hash only"),
            "size_bytes": len(raw), "sha256": info["sha256"]})

    manifest = parsed.get("output/bible/bb.manifest.json", {})
    source_pdf = args.source_pdf or Path(manifest.get("source", "D:/BB.pdf"))
    build_text = texts.get("scripts/build_prototype.py", "")
    inline_match = re.search(r'VIZ\s*=\s*Path\(r"([^"]+)"\)', build_text)
    inline_path = args.inline_path or (Path(inline_match[1]) / "ngoi-loi-prototype.html" if inline_match else None)
    externals = [
        ("external:source-pdf", str(source_pdf), "pdf", "Original encrypted source PDF; source of content artifacts.", "unknown", ["output/bible/bb.manifest.json"], source_pdf),
        ("external:inline-preview", str(inline_path) if inline_path else "not exposed", "html", "Conversation-inline derived review copy outside repository.", "draft", ["scripts/build_prototype.py", "design/prototype-fragment.html", "design/prototype-data.js", "design/prototype-app.js"], inline_path),
        ("external:figma-file", "https://www.figma.com/design/HEP1h675BGTd6rVhVtn4H4", "remote-design-reference", "Original editable native Ngôi lời mockup, referenced by local handoff/ledgers.", "unknown", ["design/figma-handoff.json", "scripts/figma/05-ux-revision-pending.md"], None),
        ("external:accessible-chat", "Accessible conversation context; no repository export or message IDs", "conversation-evidence", "Owner statements and instructions; scoped approval evidence, not a frozen baseline.", "unknown", ["docs/01-yeu-cau-san-pham.md", "docs/10-cai-dat-gop-y-va-cau-kinh.md"], None),
    ]
    evidence["external_artifacts"] = {}
    for external_id, location, kind, purpose, status, deps, p in externals:
        entry = {"location": location, "available_as_local_file": bool(p and p.is_file())}
        digest, size, modified = "unavailable", "unavailable", "unavailable"
        if p and p.is_file():
            digest, size = sha(p), p.stat().st_size
            modified = datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat()
            entry.update({"sha256": digest, "size_bytes": size})
            if external_id == "external:inline-preview":
                texts[external_id] = p.read_text(encoding="utf-8")
                entry["inspection"] = "Entire UTF-8 fragment read and compared against in-memory assembly"
        evidence["external_artifacts"][external_id] = entry
        rows.append({"artifact_id": f"ART-{len(rows)+1:03d}", "name": external_id,
            "current_location": location, "artifact_type": kind, "purpose_scope": purpose,
            "version_or_declared_revision": "not independently established", "last_modified_utc": modified,
            "status": status, "status_basis": "Reference/availability verified only; remote or transcript authority not assumed.",
            "dependencies_references": " | ".join(deps),
            "conflicts_duplicates_gaps": "Local PDF availability does not establish rights; external design/inline surface is not repository SSOT; chat export unavailable.",
            "recommended_action": "retain reference; investigate portable evidence capture",
            "inspection_limits": "PDF metadata/hash only; inline full text when available; remote canvas not accessed; accessible chat manually reviewed without copying credentials.",
            "size_bytes": size, "sha256": digest})

    evidence["git_checks"] = [command(root, args) for args in [
        ["git", "rev-parse", "--show-toplevel"], ["git", "branch", "--show-current"], ["git", "status", "--short", "--branch"]]]
    evidence["git_metadata_present_at_root"] = (root / ".git").exists()
    evidence["markdown_local_target_count"] = len(evidence["markdown_local_targets"])
    evidence["markdown_broken_targets"] = [x for x in evidence["markdown_local_targets"] if not x["exists"]]
    html_sha = evidence["original_files"].get("design/prototype.html", {}).get("sha256")
    evidence["prototype_test_evidence"] = {}
    for name in ["design/prototype-qa.json", "design/prototype-failure-qa.json"]:
        obj = parsed.get(name, {})
        evidence["prototype_test_evidence"][name] = {
            "recorded_status": obj.get("status"), "recorded_at": obj.get("generatedAt"),
            "recorded_checks": obj.get("checks"), "recorded_runtime_errors": obj.get("runtimeErrors"),
            "prototype_sha256": obj.get("prototypeSha256"), "matches_current_html": obj.get("prototypeSha256") == html_sha,
            "tests_rerun_by_audit": False}
    fragment = texts.get("design/prototype-fragment.html", "")
    for slot, name in [("DATA", "prototype-data.js"), ("APP", "prototype-app.js")]:
        content = texts.get("design/" + name, "").replace("</script", "<\\/script")
        fragment = fragment.replace("<!-- NGOI_LOI_" + slot + "_SLOT -->", "<script>\n" + content + "\n</script>")
    expected_html = texts.get("design/prototype-shell.html", "").replace("<!-- NGOI_LOI_FRAGMENT_SLOT -->", fragment)
    fixture_js = texts.get("design/prototype-data.js", "").removeprefix("window.NGOI_LOI_DATA = ").rstrip().removesuffix(";")
    evidence["prototype_assembly"] = {"html_matches_sources": texts.get("design/prototype.html") == expected_html,
        "inline_matches_sources": texts.get("external:inline-preview") == fragment if "external:inline-preview" in texts else "unavailable",
        "fixture_json_js_equal": json.loads(fixture_js) == parsed.get("design/prototype-data.json"),
        "generated_fragment_bytes": len(fragment.encode("utf-8"))}
    pages = parsed.get("output/bible/bb.pages.jsonl", [])
    structure = parsed.get("output/bible/bb.structured.json", {})
    chapters = [chapter for book in structure.get("books", []) for chapter in book.get("chapters", [])]
    fixture = parsed.get("design/prototype-data.json", {})
    evidence["data_counts"] = {
        "pages": len(pages), "sequential_page_ids": [p["page"] for p in pages] == list(range(1, len(pages)+1)),
        "text_characters": sum(len(p["text"]) for p in pages),
        "char_counts_match": all(len(p["text"]) == p["char_count"] for p in pages),
        "books": len(structure.get("books", [])), "chapters": len(chapters),
        "candidate_markers": sum(len(c.get("verse_candidates", [])) for c in chapters),
        "candidate_issue_chapters": sum(not c.get("candidate_numbers_contiguous_from_one") for c in chapters),
        "chapter_statuses": sorted({c.get("status", "unknown") for c in chapters}),
        "fixture_books": len(fixture.get("books", [])), "fixture_chapters": len(fixture.get("chapters", [])),
        "fixture_verses": sum(len(c.get("verses", [])) for c in fixture.get("chapters", [])),
        "limitations": "Counts and checksums do not establish proofread text, edition identity, permission or source completeness."}
    report = parsed.get("output/bible/bb.structure-report.json", {})
    checks = []
    for source, declarations in [("bb.manifest.json", manifest.get("files", {})), ("bb.structure-report.json", report.get("files", {}))]:
        for key, item in declarations.items():
            name = item.get("name", key)
            actual = evidence["original_files"].get("output/bible/" + name, {}).get("sha256")
            checks.append({"manifest": source, "file": name, "sha256_matches": actual == item.get("sha256")})
    source_evidence = evidence["external_artifacts"]["external:source-pdf"]
    checks.append({"file": "external:source-pdf", "sha256_matches": source_evidence.get("sha256") == manifest.get("source_sha256") if source_evidence["available_as_local_file"] else "unavailable"})
    checks.append({"file": "scripts/structure_bible_text.py", "sha256_matches": evidence["original_files"].get("scripts/structure_bible_text.py", {}).get("sha256") == report.get("script_sha256")})
    evidence["data_provenance_hash_checks"] = checks
    config_names = {"package.json", "package-lock.json", "requirements.txt", "pyproject.toml", "build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts", "AndroidManifest.xml", "pubspec.yaml", "gradlew", "gradlew.bat"}
    evidence["android_or_dependency_configs_found"] = [p.relative_to(root).as_posix() for p in originals if p.name in config_names or p.suffix in {".kt", ".java", ".dart", ".apk", ".aab"}]
    by_hash = {}
    for name, info in evidence["original_files"].items(): by_hash.setdefault(info["sha256"], []).append(name)
    evidence["exact_duplicate_groups"] = [names for names in by_hash.values() if len(names) > 1]
    evidence["generated_figma_source_comparison"] = []
    for name, text in texts.items():
        if name.startswith("scripts/figma/") and name.endswith(".generated.js"):
            base = name.replace(".generated.js", ".js")
            evidence["generated_figma_source_comparison"].append({"generated": name, "base": base,
                "base_body_suffix_equal_ignoring_edge_whitespace": text.strip().endswith(texts.get(base, "").strip()),
                "embedded_versions": re.findall(r'"version"\s*:\s*"([^"]+)"', text)})
    # Preservation recheck covers all original workspace files, not newly authored audit outputs.
    changed = [name for name, info in evidence["original_files"].items() if not (root/name).is_file() or sha(root/name) != info["sha256"]]
    evidence["preservation_check"] = {"original_files_rehashed": len(originals), "changed_or_missing": changed,
                                      "no_original_content_changed_during_capture": not changed}
    evidence["inventory_row_count"] = len(rows)
    audit.mkdir(parents=True, exist_ok=True)
    with (audit / "artifact-inventory.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    (audit / "observations.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"original_files": len(originals), "inventory_rows": len(rows),
        "local_markdown_targets": evidence["markdown_local_target_count"], "broken_targets": len(evidence["markdown_broken_targets"]),
        "html_sha256": html_sha, "preserved": not changed, "audit_outputs": ["artifact-inventory.csv", "observations.json"]}))


if __name__ == "__main__":
    main()
