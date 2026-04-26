#!/usr/bin/env python3
"""
Remplace le footer (<!-- Footer --> … </footer>) par le partiel
partials/darneo-footer.html sur toutes les pages HTML.

Usage :
  python3 scripts/apply-darneo-footer.py
  python3 scripts/apply-darneo-footer.py --dry-run
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTIAL = ROOT / "partials" / "darneo-footer.html"

# Groupe 1 = footer (jusqu'à </footer> inclus), groupe 2 = espacement après (inchangé)
FOOTER_SPLIT = re.compile(
    r"(<!-- Footer -->\s*<footer[\s\S]*?</footer>)(\s*)",
    re.MULTILINE,
)

# Fallback : footer sans marqueur mais avec style standard (bg-primary)
FOOTER_BG_PRIMARY = re.compile(
    r"(<footer[^>]*class=\"[^\"]*bg-primary[^\"]*\"[\s\S]*?</footer>)(\s*)",
    re.MULTILINE,
)

# Autres pages (ex. téléchargement) : footer #main-footer sans classes
FOOTER_MAIN_FOOTER_ID = re.compile(
    r"(<footer[^>]*id=\"main-footer\"[\s\S]*?</footer>)(\s*)",
    re.MULTILINE,
)

def load_reference_core() -> str:
    raw = PARTIAL.read_text(encoding="utf-8")
    if "<footer" not in raw or "</footer>" not in raw:
        print("Partiel invalide (footer attendu)", file=sys.stderr)
        raise SystemExit(1)
    if "<!-- Footer -->" not in raw:
        print("Le partiel doit contenir <!-- Footer -->", file=sys.stderr)
        raise SystemExit(1)
    return raw


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true", help="Ne pas écrire les fichiers")
    args = p.parse_args()

    if not PARTIAL.is_file():
        print("Fichier manquant:", PARTIAL, file=sys.stderr)
        return 1

    ref = load_reference_core()
    changed = 0
    skipped = 0

    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts or "stitch" in str(path).lower():
            continue
        if "partials" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        m = FOOTER_SPLIT.search(text) or FOOTER_BG_PRIMARY.search(text) or FOOTER_MAIN_FOOTER_ID.search(text)
        if not m:
            skipped += 1
            continue
        if m.group(1) == ref:
            continue
        if "<!-- Footer -->" in m.group(1):
            ntext = FOOTER_SPLIT.sub(lambda _m: ref + _m.group(2), text, count=1)
        elif "bg-primary" in m.group(1):
            ntext = FOOTER_BG_PRIMARY.sub(lambda _m: ref + _m.group(2), text, count=1)
        else:
            ntext = FOOTER_MAIN_FOOTER_ID.sub(lambda _m: ref + _m.group(2), text, count=1)
        if ntext == text:
            continue
        if not args.dry_run:
            path.write_text(ntext, encoding="utf-8")
        print(("OK" if not args.dry_run else "DRY"), path.relative_to(ROOT))
        changed += 1

    print(
        ("Fichiers mis à jour:" if not args.dry_run else "Serait mis à jour:"),
        changed,
        "| sans marqueur footer:",
        skipped,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

