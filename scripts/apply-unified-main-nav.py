#!/usr/bin/env python3
"""
Remplace le premier bloc de navigation principal par le menu de l'accueil (#mainNav).
Les liens sont en chemins absolus site (/a-propos.html, /domotique/, etc.) pour fonctionner
depuis n'importe quelle profondeur (blog/, domotique/, …).
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_BLOCK = r"""<!-- Navigation -->
<nav id="mainNav" class="sticky top-0 z-50 border-b border-[#D9CFC3]/70 dark:border-white/10 transition-shadow duration-300 shadow-sm shadow-black/[0.03] max-md:shadow-none max-md:border-[#e8e8e8] dark:max-md:border-white/10">
    <div class="max-w-8xl mx-auto px-3 sm:px-6 lg:px-8 min-w-0">
        <div class="nav-main-grid h-11 md:h-20 lg:h-24 w-full min-w-0 relative isolate md:min-h-0">
            <a href="/" class="logo flex min-w-0 shrink items-center self-center pr-1.5 md:pr-3" aria-label="DARNÉO · Accueil">
                <img src="/logo.png" alt="DARNÉO · Architecture &amp; rénovation à Agadir" data-i18n-alt="logoAlt" width="192" height="72" class="block w-auto max-w-full object-contain object-left nav-logo-darneo" />
            </a>
            <div class="nav-desktop-center hidden md:flex min-w-0 flex-1 items-center justify-center px-1 overflow-visible">
                <div class="nav-desktop-links flex items-center justify-center gap-x-2.5 md:gap-x-3 lg:gap-x-4 xl:gap-x-6 py-1">
                    <a class="transition-colors whitespace-nowrap shrink-0" href="/" data-i18n="navAccueil">Accueil</a>
                    <a class="transition-colors whitespace-nowrap shrink-0" href="/a-propos.html" data-i18n="navAbout">À Propos</a>
                    <a class="transition-colors whitespace-nowrap shrink-0" href="/domotique/" data-i18n="navDomotique">Domotique</a>
                    <a class="transition-colors whitespace-nowrap shrink-0" href="/mre.html" data-i18n="navMre">MRE</a>
                    <a class="transition-colors whitespace-nowrap shrink-0" href="/realisations.html" data-i18n="navRealisations">Réalisations</a>
                </div>
            </div>
            <div class="nav-right-cluster flex shrink-0 items-center justify-end gap-1.5 sm:gap-2 md:gap-2 lg:gap-2.5 xl:gap-3 overflow-visible relative z-10">
                <a href="/devis.html" class="hidden md:inline-flex items-center justify-center px-3 py-2 md:px-3.5 md:py-2 lg:px-4 lg:py-2.5 xl:px-5 xl:py-2.5 rounded-xl btn-accent-cta font-semibold text-xs md:text-xs lg:text-sm font-sans tracking-tight shadow-md hover:shadow-lg hover:-translate-y-px transition-all duration-200 whitespace-nowrap shrink-0">
                    <span data-i18n="navDevis">Étude personnalisée</span>
                </a>
                <div class="nav-mobile-actions md:hidden flex items-center shrink-0 min-w-min">
                    <button type="button" id="mobileMenuBtn" class="inline-flex items-center justify-center min-h-[44px] min-w-[44px] rounded-full text-secondary dark:text-white hover:bg-black/[0.04] dark:hover:bg-white/10 active:bg-black/[0.07] dark:active:bg-white/[0.12]" onclick="toggleMobileMenu()" aria-expanded="false" aria-controls="mobileMenu" data-i18n-aria="ariaMenuOpen" aria-label="Ouvrir le menu">
                        <svg class="darneo-icon-svg shrink-0 text-[26px] pointer-events-none" viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M3 18h18v-2H3v2zm0-5h18v-2H3v2zm0-7v2h18V6H3z"/></svg>
                    </button>
                </div>
            </div>
        </div>
    </div>

    <div id="mobileMenu" class="hidden md:hidden border-t border-primary/10 bg-background-light/98 dark:bg-background-dark/98 backdrop-blur-md max-h-[min(75vh,100dvh)] overflow-y-auto overscroll-y-contain">
        <div class="px-3 sm:px-4 py-2 pb-[max(1rem,env(safe-area-inset-bottom))] flex flex-col" role="navigation" aria-label="Navigation mobile">
            <a class="mobile-nav-link flex items-center min-h-[48px] px-2 -mx-2 rounded-lg text-base font-medium text-text-main-light dark:text-white hover:bg-primary/10 active:bg-primary/15 border-b border-primary/5" href="/" data-i18n="navAccueil">Accueil</a>
            <a class="mobile-nav-link flex items-center min-h-[48px] px-2 -mx-2 rounded-lg text-base font-medium text-text-main-light dark:text-white hover:bg-primary/10 active:bg-primary/15 border-b border-primary/5" href="/a-propos.html" data-i18n="navAbout">À Propos</a>
            <a class="mobile-nav-link flex items-center min-h-[48px] px-2 -mx-2 rounded-lg text-base font-medium text-text-main-light dark:text-white hover:bg-primary/10 active:bg-primary/15 border-b border-primary/5" href="/domotique/" data-i18n="navDomotique">Domotique</a>
            <a class="mobile-nav-link flex items-center min-h-[48px] px-2 -mx-2 rounded-lg text-base font-medium text-text-main-light dark:text-white hover:bg-primary/10 active:bg-primary/15 border-b border-primary/5" href="/mre.html" data-i18n="navMre">MRE</a>
            <a class="mobile-nav-link flex items-center min-h-[48px] px-2 -mx-2 rounded-lg text-base font-medium text-text-main-light dark:text-white hover:bg-primary/10 active:bg-primary/15 border-b border-primary/5" href="/realisations.html" data-i18n="navRealisations">Réalisations</a>
            <a class="mt-3 mb-1 flex items-center justify-center min-h-[52px] px-4 rounded-xl btn-accent-cta text-base font-semibold text-center shadow-md active:opacity-95" href="/devis.html" data-i18n="navDevis">Étude personnalisée</a>
        </div>
    </div>
</nav>
"""

# Mini script toggle souvent en doublon
TOGGLE_STRIP = re.compile(
    r"<script>\s*function toggleMobileMenu\(\)\s*\{[^}]*getElementById\('mobileMenu'\)[^}]*\}\s*</script>\s*",
    re.DOTALL,
)
TOGGLE_STRIP2 = re.compile(
    r"<script>\s*function toggleMobileMenu\(\)\s*\{[^}]*\}\s*</script>\s*",
    re.DOTALL,
)

NAV_COMMENTS = (
    r"<!--\s*Navigation[^>]*-->\s*",
    r"<!--\s*Navigation\s*\(identique[^)]*\)\s*-->\s*",
)


def rel_to_root(fpath: str, *parts: str) -> str:
    d = os.path.dirname(os.path.abspath(fpath))
    target = os.path.join(ROOT, *parts)
    r = os.path.relpath(target, d)
    return r.replace(os.sep, "/")


def ensure_link_css(content: str, fpath: str) -> str:
    marker = "darneo-main-nav-unified.css"
    if marker in content:
        return content
    href = rel_to_root(fpath, "css", "darneo-main-nav-unified.css")
    tag = f'    <link rel="stylesheet" href="{href}"/>\n'
    return re.sub(r"(</head>)", tag + r"\1", content, count=1, flags=re.IGNORECASE)


def ensure_script_nav_js(content: str, fpath: str) -> str:
    marker = "darneo-nav-mobile.js"
    if marker in content:
        return content
    href = rel_to_root(fpath, "js", "darneo-nav-mobile.js")
    tag = f'    <script src="{href}" defer></script>\n'
    return re.sub(r"(</body>)", tag + r"\1", content, count=1, flags=re.IGNORECASE)


def replace_first_nav(content: str) -> tuple[str, int]:
    for pat in NAV_COMMENTS:
        rgx = re.compile(pat + r"<nav[\s\S]*?</nav>", re.IGNORECASE)
        m = rgx.search(content)
        if m:
            return rgx.sub(NAV_BLOCK, content, count=1), 1
    # premier <nav> après <body
    rgx2 = re.compile(r"<body[^>]*>", re.IGNORECASE)
    m0 = rgx2.search(content)
    if not m0:
        return content, 0
    start = m0.end()
    nav_start = content.find("<nav", start)
    if nav_start == -1:
        return content, 0
    depth = 0
    i = nav_start
    while i < len(content):
        if content[i : i + 4] == "<nav" and (i + 4 >= len(content) or content[i + 4] in " \t\n\r/"):
            depth += 1
        elif content[i : i + 6] == "</nav>":
            depth -= 1
            if depth == 0:
                end = i + 6
                return content[:nav_start] + NAV_BLOCK + content[end:], 1
        i += 1
    return content, 0


EXCLUDE_DIR_PARTS = (
    "stitch",
    "darneo-stitch",
    "node_modules",
    ".git",
    "stitch_darneo_services",
)


def should_process(path: str) -> bool:
    if not path.endswith(".html"):
        return False
    name = os.path.basename(path)
    if name.startswith(".") or "backup" in name.lower() or "git-version" in name:
        return False
    rel = path[len(ROOT) + 1 :] if path.startswith(ROOT) else path
    parts = rel.split(os.sep)
    for p in parts:
        for ex in EXCLUDE_DIR_PARTS:
            if ex in p:
                return False
    return True


def main() -> int:
    changed = 0
    skipped = 0
    for root, _dirs, files in os.walk(ROOT):
        for f in files:
            fpath = os.path.join(root, f)
            if not should_process(fpath):
                continue
            try:
                with open(fpath, "r", encoding="utf-8", errors="replace") as fp:
                    raw = fp.read()
            except OSError:
                continue
            if "mainNav" not in raw and "<nav" not in raw:
                continue
            if "<nav" not in raw and "mainNav" in raw:
                # rare
                pass
            new = raw
            new, n = replace_first_nav(new)
            if n == 0 and "<nav" in raw and "id=\"mainNav\"" in raw:
                # déjà cible mais même markup — tenter remplacement #mainNav complet
                r_main = re.compile(
                    r'<nav\s+id="mainNav"[^>]*>[\s\S]*?</nav>', re.IGNORECASE
                )
                if r_main.search(new):
                    new, n = r_main.sub(NAV_BLOCK, new, 1), 1
            if n == 0:
                skipped += 1
                continue
            new = TOGGLE_STRIP.sub("", new)
            new = TOGGLE_STRIP2.sub("", new)
            new = ensure_link_css(new, fpath)
            new = ensure_script_nav_js(new, fpath)
            if new != raw:
                with open(fpath, "w", encoding="utf-8", newline="\n") as fp:
                    fp.write(new)
                print("OK", os.path.relpath(fpath, ROOT))
                changed += 1
    print(f"Done. Updated {changed} file(s), skipped (no first nav) {skipped}.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
