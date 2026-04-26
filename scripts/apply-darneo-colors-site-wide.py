#!/usr/bin/env python3
"""Applique la palette DARNÉO 2026 sur tous les HTML du site (hors archives / stitch)."""
from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIR_NAMES = {"stitch_darneo_services", "node_modules", ".git"}
SKIP_FILE_SUBSTR = (
    ".backup-",
    ".git-version",
    "index.html.latest",
)

# (old, new) — ordre : remplacements les plus longs / spécifiques d’abord
REPLACEMENTS: list[tuple[str, str]] = [
    # Footer & barres fixes (marine = primary Tailwind)
    ('bg-[#2F2F2F]/95', "bg-primary/95"),
    ('bg-[#2F2F2F]', "bg-primary"),
    # Scrollbar critique inline
    ("::-webkit-scrollbar-track { background: #F4ECE1; }", "::-webkit-scrollbar-track { background: #F5F2ED; }"),
    ("::-webkit-scrollbar-track {background: #F4ECE1;}", "::-webkit-scrollbar-track {background: #F5F2ED;}"),
    # Theme extend tailwind (fichiers HTML embarqués)
    ('"surface-dark": "#2F2F2F"', '"surface-dark": "#1C2B3A"'),
    # Domotique & pages avec hex arbitraires
    ("from-[#2F2F2F] to-[#1a1a1a]", "from-[#1C2B3A] to-[#0F172A]"),
    ("from-[#2f2f2f] to-[#1a1a1a]", "from-[#1C2B3A] to-[#0F172A]"),
    # Fonds / textes génériques (hors URL — traitées après)
    ("#FAF8F5", "#F0EBE3"),
    ("#faf8f5", "#f0ebe3"),
    ("#F4ECE1", "#F5F2ED"),
    ("#f4ece1", "#f5f2ed"),
    ("#2F2F2F", "#1C2B3A"),
    ("#2f2f2f", "#1c2b3a"),
    # Ancien gris-bleu surface
    ("#E8DED2", "#F0EBE3"),
    ("#e8ded2", "#f0ebe3"),
    # Data-URL SVG (stroke / fill encodés)
    ("%232F2F2F", "%231C2B3A"),
    ("%232f2f2f", "%231c2b3a"),
    ("%23F4ECE1", "%23F5F2ED"),
    ("%23f4ece1", "%23f5f2ed"),
    ("%23FAF8F5", "%23F0EBE3"),
    ("%23faf8f5", "%23f0ebe3"),
]


def should_skip(path: pathlib.Path) -> bool:
    parts = set(path.parts)
    if parts & SKIP_DIR_NAMES:
        return True
    name = path.name
    for s in SKIP_FILE_SUBSTR:
        if s in str(path):
            return True
    return False


def patch_text(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    return text


def main() -> None:
    n_files = 0
    for p in ROOT.rglob("*.html"):
        if should_skip(p):
            continue
        orig = p.read_text(encoding="utf-8")
        new = patch_text(orig)
        if new != orig:
            p.write_text(new, encoding="utf-8")
            n_files += 1
            print("patched", p.relative_to(ROOT))
    print("done,", n_files, "files")


if __name__ == "__main__":
    main()
