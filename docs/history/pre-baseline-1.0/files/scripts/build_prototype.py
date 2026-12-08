"""Assemble the local mobile prototype and the inline review copy."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "design"
VIZ = Path(r"C:\Users\kimcu\.codex\visualizations\2026\10\24\01a16e74-f101-7651-ab35-e672b5367624")
fragment = (DESIGN / "prototype-fragment.html").read_text(encoding="utf-8")
data = (DESIGN / "prototype-data.js").read_text(encoding="utf-8")
fragment = fragment.replace("<!-- NGOI_LOI_DATA_SLOT -->", "<script>\n" + data.replace("</script", "<\\/script") + "\n</script>")
app = (DESIGN / "prototype-app.js").read_text(encoding="utf-8")
fragment = fragment.replace("<!-- NGOI_LOI_APP_SLOT -->", "<script>\n" + app.replace("</script", "<\\/script") + "\n</script>")
assert len(fragment.encode("utf-8")) < 1_000_000
assert "<!-- NGOI_LOI_DATA_SLOT -->" not in fragment
assert "<!-- NGOI_LOI_APP_SLOT -->" not in fragment
VIZ.mkdir(parents=True, exist_ok=True)
(VIZ / "ngoi-loi-prototype.html").write_text(fragment, encoding="utf-8")
shell = (DESIGN / "prototype-shell.html").read_text(encoding="utf-8")
(DESIGN / "prototype.html").write_text(shell.replace("<!-- NGOI_LOI_FRAGMENT_SLOT -->", fragment), encoding="utf-8")
assets = DESIGN / "assets"
assets.mkdir(exist_ok=True)
runtime = Path(r"C:\Users\kimcu\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\node_modules\lucide")
shutil.copyfile(runtime / "dist/umd/lucide.min.js", assets / "lucide.min.js")
shutil.copyfile(runtime / "LICENSE", assets / "lucide-LICENSE")
print("Built design/prototype.html and inline mobile prototype.")
