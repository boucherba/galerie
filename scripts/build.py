"""Build the Pages site and index all supported public images in the repository."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / "_site"
if out == root or out in root.parents:
    raise SystemExit("Unsafe output directory")
out.mkdir(parents=True, exist_ok=True)
extensions = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".bmp", ".ico", ".apng"}
for name in ("index.html", "style.css", "script.js"):
    shutil.copy2(root / name, out / name)

# Use tracked files on GitHub Actions; local preview can include new files.
if os.environ.get("GITHUB_ACTIONS") == "true":
    tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).split(b"\0")
    candidates = (root / os.fsdecode(p) for p in tracked if p)
else:
    candidates = root.rglob("*")
images = []
for path in candidates:
    rel = path.relative_to(root)
    if any(part.startswith(".") or part == "node_modules" for part in rel.parts):
        continue
    if path == out or out in path.parents or path.is_symlink() or not path.is_file():
        continue
    if path.suffix.lower() not in extensions:
        continue
    if not path.resolve().is_relative_to(root):
        continue
    target = out / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, target)
    images.append({"name": path.name, "path": rel.as_posix(), "size": path.stat().st_size})
images.sort(key=lambda i: i["path"].casefold())
(out / "images.json").write_text(json.dumps({"repository": os.getenv("GITHUB_REPOSITORY", ""), "images": images}, ensure_ascii=False, indent=2), encoding="utf-8")
(out / ".nojekyll").touch()
print(f"{len(images)} images indexed in {out}")
