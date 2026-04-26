#!/usr/bin/env python3
"""Met à jour tailwind.config colors dans les HTML (palette DARNÉO 2026)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {"stitch_darneo_services", "node_modules", ".git"}

REPLACEMENTS = [
    ('primary: "#E86C2F"', 'primary: "#1C2B3A"'),
    ('secondary: "#E86C2F"', 'secondary: "#C69B2F"'),
    ('"secondary-hover": "#C95A23"', '"secondary-hover": "#A8831F"'),
    ('"accent-gold": "#E86C2F"', '"accent-gold": "#C69B2F"'),
    ('"background-light": "#F4ECE1"', '"background-light": "#F5F2ED"'),
    ('"surface-light": "#FAF8F5"', '"surface-light": "#FFFFFF"'),
    ('"surface-elevated": "#E8DED2"', '"surface-elevated": "#F0EBE3"'),
    ('"text-main-light": "#2F2F2F"', '"text-main-light": "#1C2B3A"'),
    ('"accent": "#E86C2F"', '"accent": "#C69B2F"'),
    ('accent: "#E86C2F"', 'accent: "#C69B2F"'),
]

EXTRA_AFTER_ACCENT = (
    '\n                        "accent-light": "#F0E6C8",\n'
    '                        terracotta: "#B05A3A",\n'
    '                        success: "#1D9E75",\n'
    '                        error: "#C0392B",\n'
    '                        "text-muted": "#5A6270",'
)


def should_skip(path: pathlib.Path) -> bool:
    parts = set(path.parts)
    return bool(parts & SKIP_DIRS)


def patch_file(path: pathlib.Path) -> bool:
    text = path.read_text(encoding="utf-8")
    if 'primary: "#E86C2F"' not in text and "#E86C2F" not in text and "#e86c2f" not in text:
        return False
    orig = text
    for a, b in REPLACEMENTS:
        text = text.replace(a, b)
    if '"accent": "#C69B2F"' in text and "terracotta:" not in text:
        text = text.replace(
            '"accent": "#C69B2F",',
            '"accent": "#C69B2F",' + EXTRA_AFTER_ACCENT,
            1,
        )
    elif 'accent: "#C69B2F"' in text and "terracotta:" not in text:
        text = text.replace(
            'accent: "#C69B2F",',
            'accent: "#C69B2F",' + EXTRA_AFTER_ACCENT,
            1,
        )
    for old, new in (
        ("#E86C2F", "#C69B2F"),
        ("#e86c2f", "#c69b2f"),
        ("#C95A23", "#A8831F"),
        ("#c95a23", "#a8831f"),
    ):
        text = text.replace(old, new)
    if text != orig:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main():
    n = 0
    for p in ROOT.rglob("*.html"):
        if should_skip(p):
            continue
        if patch_file(p):
            n += 1
            print("patched", p.relative_to(ROOT))
    print("done,", n, "files")


if __name__ == "__main__":
    main()
