#!/usr/bin/env python3
"""
Remplace le bloc menu principal (<!-- Navigation --> … </nav>) par la référence
partials/darneo-main-nav.html sur toutes les pages HTML qui contiennent id="mainNav".
Les sauts de ligne immédiatement après </nav> sont conservés (mise en page locale).

Prérequis par page : css/darneo-design-system.css, css/darneo-main-nav-unified.css,
js/darneo-nav-mobile.js (chemins relatifs selon la profondeur du fichier).

Usage :
  python3 scripts/apply-darneo-main-nav.py
  python3 scripts/apply-darneo-main-nav.py --dry-run
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTIAL = ROOT / "partials" / "darneo-main-nav.html"

# Groupe 1 = menu (jusqu'à </nav> inclus), groupe 2 = espacement après (inchangé)
NAV_SPLIT = re.compile(
    r"(<!-- Navigation -->\s*<nav id=\"mainNav\"[\s\S]*?</nav>)(\s*)",
    re.MULTILINE,
)


def load_reference_core() -> str:
    """Le partiel est une copie exacte du groupe 1 (index.html) — pas de reformatage."""
    raw = PARTIAL.read_text(encoding="utf-8")
    if "id=\"mainNav\"" not in raw or "</nav>" not in raw:
        print("Partiel invalide (menu #mainNav attendu)", file=sys.stderr)
        raise SystemExit(1)
    if not raw.lstrip().startswith("<!--"):
        print("Le partiel doit commencer par <!--", file=sys.stderr)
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
        if 'id="mainNav"' not in text:
            continue
        m = NAV_SPLIT.search(text)
        if not m:
            print("Pas de marqueur <!-- Navigation --> :", path.relative_to(ROOT))
            skipped += 1
            continue
        if m.group(1) == ref:
            continue
        ntext = NAV_SPLIT.sub(lambda _m: ref + _m.group(2), text, count=1)
        if ntext == text:
            continue
        if not args.dry_run:
            path.write_text(ntext, encoding="utf-8")
        rel = path.relative_to(ROOT)
        print("OK" if not args.dry_run else "DRY", rel)
        changed += 1
    print("Fichiers mis à jour:" if not args.dry_run else "Serait mis à jour:", changed, "| sans marqueur:", skipped)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
