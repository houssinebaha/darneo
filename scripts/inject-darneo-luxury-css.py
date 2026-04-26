#!/usr/bin/env python3
"""
Insert darneo-design-system.css + darneo-luxury.css immediately after the
first mobile-base.css link, using the same directory prefix as mobile-base.
Skips files that already reference darneo-design-system.css.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MOBILE_BASE = re.compile(
    r'<link\s+rel="stylesheet"\s+href="([^"]*)mobile-base\.css"\s*/>',
    re.IGNORECASE,
)

SKIP_DIR_NAMES = frozenset({"node_modules", ".git"})


def should_skip(path: Path) -> bool:
    return any(p in SKIP_DIR_NAMES for p in path.parts)


def inject(path: Path) -> bool:
    text = path.read_text(encoding="utf-8", errors="replace")
    if "darneo-design-system.css" in text:
        return False
    m = MOBILE_BASE.search(text)
    if not m:
        return False
    base = m.group(1)
    original = m.group(0)
    block = (
        f'{original}\n'
        f'    <link rel="stylesheet" href="{base}darneo-design-system.css"/>\n'
        f'    <link rel="stylesheet" href="{base}darneo-luxury.css"/>'
    )
    new_text = text[: m.start()] + block + text[m.end() :]
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    changed: list[str] = []
    for html in ROOT.rglob("*.html"):
        if should_skip(html):
            continue
        try:
            if inject(html):
                changed.append(str(html.relative_to(ROOT)))
        except OSError as e:
            print(html, e, file=sys.stderr)
            return 1
    print(f"Injected luxury CSS into {len(changed)} file(s).")
    for rel in sorted(changed)[:50]:
        print(f"  {rel}")
    if len(changed) > 50:
        print(f"  ... and {len(changed) - 50} more")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
