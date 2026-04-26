#!/usr/bin/env python3
"""
Replace inline tailwind.config theme.extend.colors blocks with the unified
DARNEO luxury palette (warm ivory, champagne gold, espresso).
Skips files where no single flat `colors: { ... },` block is found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

NEW_COLORS = """colors: {
                        primary: "#1F1A17",
                        secondary: "#B8966A",
                        "secondary-hover": "#9D7F56",
                        "accent-gold": "#B8966A",
                        "background-light": "#F5EFE6",
                        "background-dark": "#141210",
                        "surface-light": "#FDFBF8",
                        "surface-dark": "#1F1A17",
                        "surface-elevated": "#EAE0D2",
                        "text-main-light": "#2B2622",
                        "text-main-dark": "#F4EFE8",
                        "accent": "#B8966A",
                        "accent-light": "#EDE4D6",
                        terracotta: "#7D6B5C",
                        success: "#1D9E75",
                        error: "#A94442",
                        "text-muted": "#6E6258",
                        "brand-cream": "#FDFBF8",
                        "brand-gold": "#B8966A",
                        "brand-dark": "#2B2622",
                        "brand-muted": "#D9D0C4",
                        charcoal: "#2B2622",
                        "charcoal-light": "#6E6258",
                        "text-dark": "#2B2622",
                        "accent-brass": "#C4A574",
                    },"""

# Flat object only (no nested theme() or plugins inside colors).
COLORS_BLOCK = re.compile(r"colors:\s*\{[^}]*\}\s*,", re.DOTALL)

SKIP_DIR_NAMES = frozenset({"node_modules", ".git"})


def should_skip(path: Path) -> bool:
    return any(p in SKIP_DIR_NAMES for p in path.parts)


def sync_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8", errors="replace")
    if "tailwind.config" not in text or "colors:" not in text:
        return False
    if COLORS_BLOCK.search(text) is None:
        return False
    new_text, n = COLORS_BLOCK.subn(NEW_COLORS, text, count=1)
    if n != 1 or new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    changed: list[str] = []
    for html in ROOT.rglob("*.html"):
        if should_skip(html):
            continue
        try:
            if sync_file(html):
                changed.append(str(html.relative_to(ROOT)))
        except OSError as e:
            print(html, e, file=sys.stderr)
            return 1
    print(f"Updated {len(changed)} HTML file(s).")
    for rel in sorted(changed)[:40]:
        print(f"  {rel}")
    if len(changed) > 40:
        print(f"  ... and {len(changed) - 40} more")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
