#!/usr/bin/env python3
"""Turn a page downloaded from a Claude artifact into a standalone page.

Usage: clean_artifact.py SRC DEST
The artifact host sometimes prepends its own <!doctype html>...<body> wrapper in
front of a page that already has its own doctype; drop that wrapper and the
extra closing tags so the page is valid on its own.
"""
import re, sys, pathlib
src, dest = sys.argv[1], sys.argv[2]
html = pathlib.Path(src).read_text(encoding="utf-8")
docs = [m.start() for m in re.finditer(r"<!doctype html", html, re.I)]
if len(docs) > 1 and html.lstrip().lower().startswith("<!doctype html><html><head><meta charset=utf8>"):
    html = html[docs[1]:]
    html = re.sub(r"(</html>\s*)\s*</body>\s*</html>\s*$", r"\1", html, flags=re.I)
out = pathlib.Path(dest); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html.rstrip() + "\n", encoding="utf-8")
print(f"{dest}: {len(html)} bytes")
