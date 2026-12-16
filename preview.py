"""Live preview that also refreshes when a section file changes.

Run with: uv run preview.py

"quarto preview" only follows each chapter's index.qmd, not the section files
that it includes. When a section file is saved, this script deletes Quarto's
saved copy of that chapter, and updates the modified time of _quarto.yml (not
its content), which makes the preview build the chapter again.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

root = Path(__file__).parent
quarto = shutil.which("quarto")
if quarto is None:
    sys.exit("Quarto isn't installed. See https://quarto.org/docs/get-started/")


def last_saved():
    return {f: f.stat().st_mtime for f in root.glob("chapters/*/_*.qmd")}


preview = subprocess.Popen([quarto, "preview", *sys.argv[1:]], cwd=root)
try:
    before = last_saved()
    while preview.poll() is None:
        time.sleep(0.5)
        now = last_saved()
        changed = {f.parent.name for f, _ in before.items() ^ now.items()}
        if changed:
            for chapter in changed:
                # the preface is part of the home page
                saved = "index" if chapter == "preface" else f"chapters/{chapter}"
                shutil.rmtree(root / ".quarto/_freeze" / saved, ignore_errors=True)
            os.utime(root / "_quarto.yml")
            before = now
except KeyboardInterrupt:
    preview.wait()
