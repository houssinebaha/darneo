#!/usr/bin/env python3
"""
Replace legacy arbitrary hex Tailwind utilities with theme token classes
(primary, secondary, background-light, text-main-light, brand-muted, etc.).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Order: longest / most specific first.
CLASS_AND_TEXT_REPLACEMENTS: list[tuple[str, str]] = [
    ("placeholder:text-[#1C2B3A]/50", "placeholder:text-text-main-light/50"),
    ("focus:ring-[#C69B2F]/30", "focus:ring-secondary/30"),
    ("text-[#1C2B3A]/70", "text-text-main-light/70"),
    ("text-[#1C2B3A]/80", "text-text-main-light/80"),
    ("text-[#1C2B3A]/75", "text-text-main-light/75"),
    ("text-[#1C2B3A]", "text-text-main-light"),
    ("bg-[#F5F2ED]/95", "bg-background-light/95"),
    ("bg-[#F5F2ED]", "bg-background-light"),
    ("dark:bg-[#0F172A]/95", "dark:bg-background-dark/95"),
    ("dark:bg-[#0F172A]", "dark:bg-background-dark"),
    ("dark:bg-[#1C2B3A]", "dark:bg-surface-dark"),
    ("from-[#1C2B3A] to-[#0F172A]", "from-primary to-background-dark"),
    ("hover:bg-[#C69B2F]/90", "hover:bg-secondary-hover"),
    ("hover:bg-[#b88a26]", "hover:bg-secondary-hover"),
    ("bg-[#C69B2F]/20", "bg-secondary/20"),
    ("bg-[#C69B2F]/10", "bg-secondary/10"),
    ("border-[#C69B2F]/30", "border-secondary/30"),
    ("border-[#C69B2F]/10", "border-secondary/10"),
    ("border-l-4 border-[#C69B2F]", "border-l-4 border-secondary"),
    ("text-[#C69B2F]/80", "text-secondary/80"),
    ("hover:text-[#C69B2F]", "hover:text-secondary"),
    ("text-[#C69B2F]", "text-secondary"),
    ("bg-[#C69B2F]", "bg-secondary"),
    ("border-[#D9CFC3]/80", "border-brand-muted/80"),
    ("border-[#D9CFC3]/70", "border-brand-muted/70"),
    ("border-[#D9CFC3]/60", "border-brand-muted/60"),
    ("border-[#D9CFC3]/50", "border-brand-muted/50"),
    ("border-[#D9CFC3]", "border-brand-muted"),
    ("bg-[#F0EBE3]", "bg-surface-elevated"),
]


def patch_text(t: str) -> str:
    for old, new in CLASS_AND_TEXT_REPLACEMENTS:
        t = t.replace(old, new)
    # theme-color meta
    t = t.replace('name="theme-color" content="#C69B2F"', 'name="theme-color" content="#B8966A"')
    t = t.replace('content="#C69B2F"', 'content="#B8966A"')
    # Scoped CSS (domotique.html)
    t = t.replace(
        "background: #F5F2ED; color: #1C2B3A",
        "background: var(--color-bg-warm); color: var(--color-text)",
    )
    t = t.replace("color: #C69B2F", "color: var(--color-accent)")
    # Inline hero grid
    t = t.replace(
        "radial-gradient(#C69B2F 1px, transparent 1px)",
        "radial-gradient(var(--color-accent) 1px, transparent 1px)",
    )
    # Raw CSS (e.g. blog article scrollbars)
    t = t.replace(
        "::-webkit-scrollbar-track { background: #F5F2ED; }",
        "::-webkit-scrollbar-track { background: var(--color-bg-warm); }",
    )
    t = t.replace("background: #C69B2F;", "background: var(--color-accent);")
    # Gold CTA: dark text on gold (design system)
    t = t.replace(
        "bg-secondary hover:bg-secondary-hover text-white",
        "bg-secondary hover:bg-secondary-hover text-primary",
    )
    t = t.replace("bg-secondary text-white", "bg-secondary text-primary")
    # Mobile sticky bar (domotique): old hover hex already mapped; fix combined class
    t = t.replace(
        "bg-secondary text-primary hover:bg-secondary-hover",
        "bg-secondary text-primary hover:bg-secondary-hover",
    )
    return t


def main(paths: list[str]) -> int:
    for rel in paths:
        p = ROOT / rel
        if not p.is_file():
            print("Missing:", rel, file=sys.stderr)
            return 1
        raw = p.read_text(encoding="utf-8")
        new = patch_text(raw)
        if new != raw:
            p.write_text(new, encoding="utf-8")
            print("Updated", rel)
        else:
            print("No change", rel)
    return 0


if __name__ == "__main__":
    files = [
        "domotique.html",
        "domotique/index.html",
        "riad-renovation-agadir/index.html",
        "estimation-travaux-agadir/index.html",
        "estimation.ia/index.html",
        "blog/renovation-riad-maroc-authenticite-modernite/index.html",
        "_live-darneo/domotique/index.html",
        "_live-darneo/riad-renovation-agadir/index.html",
        "_live-darneo/estimation-travaux-agadir/index.html",
        "_live-darneo/estimation.ia/index.html",
        "_live-darneo/blog/renovation-riad-maroc-authenticite-modernite/index.html",
    ]
    raise SystemExit(main(files))
