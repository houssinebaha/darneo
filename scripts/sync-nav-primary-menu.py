#!/usr/bin/env python3
"""
Aligne le premier bloc <nav> principal sur le menu court de l'accueil :
Accueil, À Propos, Domotique, MRE, Réalisations (sans Services, Guide, Conseils blog).
Ne modifie que les ancres listées dans la barre / menu mobile du premier nav sticky ou #mainNav.
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKIP_DIRS = {".git", "node_modules", "stitch_darneo_services"}
# Ne pas ignorer blog/<slug>/index.html — seul l'accueil racine est déjà aligné.
SKIP_ROOT_INDEX = True

# Première <nav> avec sticky top-0 ou id="mainNav"
NAV_RE = re.compile(
    r"<nav(?=[^>]*(?:\bsticky\b[^>]*\btop-0\b|id\s*=\s*[\"']mainNav[\"']))[^>]*>.*?</nav>",
    re.IGNORECASE | re.DOTALL,
)

# Liens à retirer uniquement (ordre : services, guide, blog conseils)
STRIP_RES = [
    re.compile(
        r"\s*<a\b[^>]*\bhref\s*=\s*[\"'][^\"']*services\.html[^\"']*[\"'][^>]*>.*?</a>",
        re.IGNORECASE | re.DOTALL,
    ),
    re.compile(
        r"\s*<a\b[^>]*\bhref\s*=\s*[\"']/guide-complet-renover-appartement[\"'][^>]*>.*?</a>",
        re.IGNORECASE | re.DOTALL,
    ),
    re.compile(
        r"\s*<a\b[^>]*\bhref\s*=\s*[\"'][^\"']*blog\.html[^\"']*[\"'][^>]*>.*?</a>",
        re.IGNORECASE | re.DOTALL,
    ),
]


def walk_html(base: str) -> list[str]:
    out: list[str] = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".html"):
                continue
            if ".backup" in name or "git-version" in name:
                continue
            rel = os.path.relpath(os.path.join(dirpath, name), base)
            if SKIP_ROOT_INDEX and rel.replace("\\", "/") == "index.html":
                continue
            out.append(os.path.join(dirpath, name))
    return out


def process_html(path: str) -> bool:
    rel = os.path.relpath(path, ROOT)
    try:
        with open(path, encoding="utf-8") as f:
            html = f.read()
    except OSError:
        return False

    m = NAV_RE.search(html)
    if not m:
        return False

    nav = m.group(0)
    new_nav = nav
    for rx in STRIP_RES:
        new_nav = rx.sub("", new_nav)

    if new_nav == nav:
        return False

    html = html[: m.start()] + new_nav + html[m.end() :]
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", rel)
    return True


def main() -> None:
    os.chdir(ROOT)
    n = 0
    for path in walk_html(ROOT):
        if process_html(path):
            n += 1
    print(f"\n{n} fichier(s) mis à jour.")
    sys.exit(0)


if __name__ == "__main__":
    main()
