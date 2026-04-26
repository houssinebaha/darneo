#!/usr/bin/env python3
"""
Retire hreflang ar, polices arabe, toggles FR/AR et attributs liés à l’AR sur les HTML.
"""
from __future__ import annotations

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", "stitch_darneo_services", "ar"}

AR_HREFLANG = re.compile(r"\s*<link[^>]+hreflang=[\"']ar[\"'][^>]*>\s*", re.I)
AR_FONTS = re.compile(
    r"\s*<link[^>]+fonts\.googleapis\.com/css2\?[^>]*(?:Cairo|Noto\+Sans\+Arabic)[^>]*>\s*",
    re.I,
)
LANG_TOGGLE = re.compile(
    r"\s*<div class=\"lang-toggle[^\"]*\"[^>]*>[\s\S]*?</div>\s*",
    re.I,
)
I18N_RTL_STYLESHEET = re.compile(
    r'\s*<link rel="stylesheet" href="[^"]*i18n-rtl\.css"[^>]*>\s*\n?',
    re.I,
)
SEO_AR_COMMENT = re.compile(
    r"\s*<!--[^\n]*(?:hreflang[^\n]*ar|AR sur /ar/|pas de /ar/)[^\n]*-->\s*\n?",
    re.I,
)


def walk_html(base: str) -> list[str]:
    out: list[str] = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".html"):
                continue
            if ".backup" in name or "git-version" in name:
                continue
            out.append(os.path.join(dirpath, name))
    return out


def process(path: str) -> bool:
    with open(path, encoding="utf-8") as f:
        t = f.read()
    orig = t
    t = AR_HREFLANG.sub("", t)
    t = AR_FONTS.sub("", t)
    t = LANG_TOGGLE.sub("\n", t)
    t = I18N_RTL_STYLESHEET.sub("", t)
    t = SEO_AR_COMMENT.sub("", t)
    t = re.sub(r"\sdata-darneo-lang-lock=\"(?:fr|ar)\"", "", t)
    t = re.sub(
        r"\s*<button[^>]*onclick=\"location\.href=[\'\"]/?ar/[\'\"][^\"]*\"[^>]*>\s*AR\s*</button>\s*",
        "",
        t,
        flags=re.I,
    )
    if t == orig:
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    return True


def main() -> None:
    os.chdir(ROOT)
    n = 0
    for p in walk_html(ROOT):
        if process(p):
            print("OK", os.path.relpath(p, ROOT))
            n += 1
    print(f"\n{n} fichier(s) HTML mis à jour.")


if __name__ == "__main__":
    main()
