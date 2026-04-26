#!/usr/bin/env python3
"""Supprime les blocs `ar: { ... }` dans js/i18n-darneo.js (FR uniquement)."""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "js", "i18n-darneo.js")

NEEDLE = "\n            },\n            ar: {"


def main() -> None:
    with open(PATH, encoding="utf-8") as f:
        content = f.read()
    orig = content
    pos = 0
    while True:
        i = content.find(NEEDLE, pos)
        if i == -1:
            break
        comma_pos = i + len("\n            }")
        assert content[comma_pos] == ",", content[comma_pos : comma_pos + 20]
        brace_start = i + len(NEEDLE) - 1
        assert content[brace_start] == "{", content[brace_start : brace_start + 5]
        depth = 0
        end = None
        for k in range(brace_start, len(content)):
            if content[k] == "{":
                depth += 1
            elif content[k] == "}":
                depth -= 1
                if depth == 0:
                    end = k + 1
                    break
        if end is None:
            raise RuntimeError("Accolades déséquilibrées dans i18n-darneo.js")
        content = content[:comma_pos] + content[end:]
        pos = i
    if content == orig:
        print("Aucun bloc ar trouvé (déjà supprimé ?)")
    else:
        with open(PATH, "w", encoding="utf-8") as f:
            f.write(content)
        print("OK js/i18n-darneo.js — blocs ar supprimés.")


if __name__ == "__main__":
    main()
