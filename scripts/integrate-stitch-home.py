#!/usr/bin/env python3
"""Replace index.html <body> with darneo-stitch-frontend assembled page; keep <head> SEO."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
STITCH = ROOT / "darneo-stitch-frontend" / "index.html"


def main() -> None:
    index_text = INDEX.read_text(encoding="utf-8")
    stitch_text = STITCH.read_text(encoding="utf-8")
    m = re.search(r"<body[^>]*>(.*)</body>\s*</html>", stitch_text, re.DOTALL | re.IGNORECASE)
    if not m:
        raise SystemExit("Could not parse body from darneo-stitch-frontend/index.html")
    body = m.group(1)

    body = body.replace('src="js/app.js"', 'src="darneo-stitch-frontend/js/app.js"')
    body = body.replace('href="https://www.instagram.com"', 'href="https://www.instagram.com/darneo.ma/"')
    body = body.replace('href="https://www.linkedin.com"', 'href="https://www.linkedin.com/company/dar-neo/"')
    body = body.replace(
        '<a href="#accueil" class="flex items-center gap-2">',
        '<a href="index.html" class="flex items-center gap-2">',
    )
    body = body.replace(
        '<a class="text-primary font-semibold text-sm flex items-center gap-1 group-hover:gap-2 transition-all" href="#">\n'
        "                        Découvrir ",
        '<a class="text-primary font-semibold text-sm flex items-center gap-1 group-hover:gap-2 transition-all" href="services.html">\n'
        "                        Découvrir ",
    )
    body = body.replace(
        '<a class="inline-flex items-center justify-center px-10 py-4 border border-primary text-base font-medium rounded-full text-white bg-primary hover:bg-secondary hover:border-secondary transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-1" href="#">\n'
        "                    Demander un devis gratuit\n",
        '<a class="inline-flex items-center justify-center px-10 py-4 border border-primary text-base font-medium rounded-full text-white bg-primary hover:bg-secondary hover:border-secondary transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-1" href="devis.html">\n'
        "                    Demander un devis gratuit\n",
    )
    body = body.replace(
        '<a class="inline-flex items-center justify-center px-8 py-4 bg-primary text-white font-medium rounded-md hover:bg-[#A95932] transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 group" href="#">\n'
        "                Devis gratuit\n",
        '<a class="inline-flex items-center justify-center px-8 py-4 bg-primary text-white font-medium rounded-md hover:bg-[#A95932] transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 group" href="devis.html">\n'
        "                Devis gratuit\n",
    )

    body = body.replace(
        """<div class="hidden md:flex items-center space-x-8">
<a class="text-sm font-medium hover:text-primary transition-colors" href="#accueil">Accueil</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#services">Nos Services</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#projets">Réalisations</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#expertise">Expertise</a>
</div>""",
        """<div class="hidden md:flex items-center space-x-5 lg:space-x-8 flex-wrap justify-end">
<a class="text-sm font-medium hover:text-primary transition-colors" href="#accueil">Accueil</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="services.html">Services</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="realisations.html">Réalisations</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#expertise">Expertise</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="blog.html">Blog</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="contact.html">Contact</a>
</div>""",
    )
    body = body.replace(
        """<div class="hidden md:flex items-center space-x-6">
<a class="flex items-center text-sm font-semibold opacity-80 hover:opacity-100 transition-opacity" href="tel:+212642599470">""",
        """<div class="hidden md:flex items-center space-x-3 lg:space-x-5">
<a href="index.html" class="text-xs font-semibold uppercase tracking-wide text-primary/80 hover:text-secondary shrink-0" hreflang="fr">FR</a>
<span class="text-primary/30 shrink-0" aria-hidden="true">|</span>
<a href="ar/index.html" class="text-xs font-semibold uppercase tracking-wide text-primary/80 hover:text-secondary shrink-0" hreflang="ar">AR</a>
<a class="flex items-center text-sm font-semibold opacity-80 hover:opacity-100 transition-opacity" href="tel:+212642599470">""",
    )
    body = body.replace(
        """<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#services">Nos Services</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#projets">Réalisations</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#expertise">Expertise</a>
<a class="text-base font-semibold py-3 px-2 mt-2 text-primary dark:text-secondary" href="tel:+212642599470">""",
        """<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="services.html">Services</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="realisations.html">Réalisations</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#expertise">Expertise</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="blog.html">Blog</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="contact.html">Contact</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="ar/index.html" hreflang="ar">العربية</a>
<a class="text-base font-semibold py-3 px-2 mt-2 text-primary dark:text-secondary" href="tel:+212642599470">""",
    )
    body = body.replace(
        """<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#accueil">Accueil</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#services">Services</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#projets">Réalisations</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#expertise">Expertise</a>""",
        """<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="index.html">Accueil</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="services.html">Services</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="realisations.html">Réalisations</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="index.html#expertise">Expertise</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="blog.html">Blog</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="contact.html">Contact</a>""",
    )
    body = body.replace(
        '<a class="inline-block" href="#accueil"><h2 class="font-display text-3xl font-extrabold tracking-tight text-white uppercase">DARNEO</h2></a>',
        '<a class="inline-block" href="index.html"><h2 class="font-display text-3xl font-extrabold tracking-tight text-white uppercase">DARNEO</h2></a>',
    )
    body = body.replace(
        'href="https://www.darneo.ma/devis.html"',
        'href="devis.html"',
    )

    extra = """
<script src="js/overflow-debug.js" defer></script>
<script src="js/i18n-darneo.js" defer></script>
<script src="js/mobile-cta-reveal.js" defer></script>
"""
    body_open = (
        '<body class="bg-background-light dark:bg-background-dark text-text-main-light '
        'dark:text-text-main-dark font-body transition-colors duration-300 scroll-smooth" '
        'data-i18n-page="index">\n'
    )
    new_body = body_open + body.rstrip() + "\n" + extra + "\n</body>"

    new_index, n = re.subn(
        r"<body[^>]*>.*</body>",
        new_body,
        index_text,
        count=1,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if n != 1:
        raise SystemExit(f"Expected 1 body replace, got {n}")

    new_index = new_index.replace(
        '<link rel="stylesheet" href="css/darneo-premium-landing.css"/>',
        '<link rel="stylesheet" href="darneo-stitch-frontend/css/app.css"/>',
    )
    app_css = '<link rel="stylesheet" href="darneo-stitch-frontend/css/app.css"/>'
    over_css = '\n    <link rel="stylesheet" href="css/stitch-home-overrides.css"/>'
    if app_css in new_index and "stitch-home-overrides.css" not in new_index:
        new_index = new_index.replace(app_css, app_css + over_css, 1)
    if "darneo-stitch-homepage" not in new_index.split("<head", 1)[0]:
        new_index = new_index.replace(
            '<html lang="fr" class="scroll-smooth">',
            '<html lang="fr" class="scroll-smooth darneo-stitch-homepage">',
            1,
        )

    INDEX.write_text(new_index, encoding="utf-8")
    print("Updated", INDEX)


if __name__ == "__main__":
    main()
