#!/usr/bin/env python3
"""Restore premium DARNÉO homepage (maquette crème / or) — merge backup body + current <head>."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CUR = ROOT / "index.html"
BAK = ROOT / "index.html.backup-20260106-134016.html"

MAIN_NAV = r"""<!-- Navigation -->
<nav id="mainNav" class="darneo-react-header sticky top-0 z-50 bg-brand-cream/85 dark:bg-brand-dark/90 backdrop-blur-md border-b border-brand-muted/80 dark:border-white/10 transition-shadow duration-300 shadow-sm shadow-black/[0.03] max-md:shadow-none max-md:border-[#e8e8e8] dark:max-md:border-white/10" aria-label="Navigation principale">
    <div class="max-w-8xl mx-auto px-3 sm:px-6 lg:px-8 min-w-0">
        <div class="nav-main-grid h-11 md:h-20 lg:h-24 w-full min-w-0 relative isolate md:min-h-0">
            <a href="index.html" class="logo darneo-stitch-logo flex min-w-0 shrink items-center gap-2 sm:gap-3 max-md:max-h-11 md:max-h-20 lg:max-h-24 pr-1.5 md:pr-3" aria-label="DARNÉO · Accueil">
                <span class="w-9 h-9 sm:w-10 sm:h-10 shrink-0 rounded-full border-2 border-brand-gold dark:border-brand-gold flex items-center justify-center font-playfair font-bold text-lg sm:text-xl text-brand-dark dark:text-white bg-white/80 dark:bg-transparent" aria-hidden="true">D</span>
                <span class="font-playfair font-bold tracking-[0.2em] text-base sm:text-lg md:text-xl text-brand-dark dark:text-white leading-none">DARNÉO</span>
            </a>
            <div class="nav-desktop-center hidden md:flex min-w-0 flex-1 items-center justify-center px-1 overflow-visible">
                <div class="nav-desktop-links flex items-center justify-center gap-x-6 lg:gap-x-8 py-1 text-xs font-medium uppercase tracking-wider text-brand-dark dark:text-gray-200">
                    <a class="transition-colors whitespace-nowrap shrink-0 hover:text-brand-gold" href="index.html#hero-visual-intro" data-i18n="navAccueil">Accueil</a>
                    <a class="transition-colors whitespace-nowrap shrink-0 hover:text-brand-gold" href="a-propos.html" data-i18n="navAbout">À Propos</a>
                    <a class="transition-colors whitespace-nowrap shrink-0 hover:text-brand-gold" href="domotique/">Domotique</a>
                    <a class="transition-colors whitespace-nowrap shrink-0 hover:text-brand-gold" href="mre.html" data-i18n="navMre">MRE</a>
                    <a class="transition-colors whitespace-nowrap shrink-0 hover:text-brand-gold" href="realisations.html" data-i18n="navRealisations">Réalisations</a>
                </div>
            </div>
            <div class="nav-right-cluster flex shrink-0 items-center justify-end gap-1.5 sm:gap-2 md:gap-2 lg:gap-2.5 xl:gap-3 overflow-visible relative z-10">
                <div class="hidden md:flex items-center gap-2 text-xs font-medium text-brand-dark/80 dark:text-gray-300 uppercase tracking-wide">
                    <a href="index.html" class="hover:text-brand-gold" hreflang="fr">FR</a>
                    <span class="opacity-40" aria-hidden="true">|</span>
                    <a href="ar/index.html" class="hover:text-brand-gold" hreflang="ar">AR</a>
                </div>
                <div class="nav-desktop-lang hidden md:flex items-center gap-1.5 md:gap-2 lg:gap-2.5 shrink-0">
                    <a href="devis.html" class="darneo-react-nav-devis inline-flex items-center justify-center px-4 py-2 md:px-5 md:py-2.5 rounded-sm border-2 border-brand-gold bg-transparent text-brand-dark dark:text-white font-bold text-xs font-sans uppercase tracking-wide shadow-sm hover:bg-brand-gold/10 transition-all duration-200 whitespace-nowrap shrink-0">
                        <span data-i18n="navDevis">Demander un devis</span>
                    </a>
                </div>
                <div class="nav-mobile-actions md:hidden flex items-center gap-2 shrink-0 min-w-min">
                    <a href="devis.html" class="inline-flex items-center justify-center px-3 py-1.5 rounded-sm border-2 border-brand-gold text-brand-dark dark:text-white text-[10px] font-bold uppercase tracking-wide shrink-0">Devis</a>
                    <button type="button" id="mobileMenuBtn" class="inline-flex items-center justify-center min-h-[44px] min-w-[44px] rounded-full text-[#262626] dark:text-white hover:bg-black/[0.04] dark:hover:bg-white/10 active:bg-black/[0.07] dark:active:bg-white/[0.12]" onclick="toggleMobileMenu()" aria-expanded="false" aria-controls="mobileMenu" data-i18n-aria="ariaMenuOpen" aria-label="Ouvrir le menu">
                        <svg class="darneo-icon-svg shrink-0 text-[26px] pointer-events-none" viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M3 18h18v-2H3v2zm0-5h18v-2H3v2zm0-7v2h18V6H3z"/></svg>
                    </button>
                </div>
            </div>
        </div>
        <div id="mobileMenu" class="hidden md:hidden border-t border-brand-muted/60 dark:border-white/10 pb-4" role="dialog" aria-label="Menu mobile">
            <div class="flex flex-col gap-1 pt-3 px-2">
                <a class="py-2.5 px-2 text-sm font-medium hover:bg-black/[0.04] dark:hover:bg-white/5 rounded-sm" href="index.html#hero-visual-intro">Accueil</a>
                <a class="py-2.5 px-2 text-sm font-medium hover:bg-black/[0.04] dark:hover:bg-white/5 rounded-sm" href="a-propos.html">À Propos</a>
                <a class="py-2.5 px-2 text-sm font-medium hover:bg-black/[0.04] dark:hover:bg-white/5 rounded-sm" href="domotique/">Domotique</a>
                <a class="py-2.5 px-2 text-sm font-medium hover:bg-black/[0.04] dark:hover:bg-white/5 rounded-sm" href="mre.html">MRE</a>
                <a class="py-2.5 px-2 text-sm font-medium hover:bg-black/[0.04] dark:hover:bg-white/5 rounded-sm" href="realisations.html">Réalisations</a>
                <a class="py-2.5 px-2 text-sm font-medium border-t border-brand-muted/40 mt-2 pt-3" href="ar/index.html">العربية (AR)</a>
                <a class="mt-2 text-center bg-brand-gold text-white py-3 rounded-sm font-semibold text-sm" href="devis.html">Demander un devis</a>
            </div>
        </div>
    </div>
</nav>
"""

ESTIMATION_BLOCK = r"""
<!-- Bloc estimation en ligne (bordure or — maquette premium) -->
<section id="estimation-ia-promo" class="py-12 md:py-16 px-4 sm:px-6 bg-background-light dark:bg-background-dark">
    <div class="max-w-4xl mx-auto darneo-gold-outline rounded-2xl bg-[#faf8f5] dark:bg-white/[0.06] p-8 md:p-12 shadow-lg">
        <h2 class="font-display text-2xl md:text-3xl text-center text-primary dark:text-white mb-8 leading-tight">
            Une première idée du budget de votre rénovation, avant même d'appeler.
        </h2>
        <div class="grid md:grid-cols-2 gap-10 items-center">
            <ul class="space-y-4 text-sm md:text-base text-text-main-light/85 dark:text-gray-300">
                <li class="flex gap-3"><span class="material-symbols-outlined text-secondary shrink-0">check_circle</span> Indiquez la surface et le type de travaux en quelques clics.</li>
                <li class="flex gap-3"><span class="material-symbols-outlined text-secondary shrink-0">check_circle</span> Obtenez une fourchette indicative pour cadrer votre projet.</li>
                <li class="flex gap-3"><span class="material-symbols-outlined text-secondary shrink-0">check_circle</span> Puis affinez avec un devis détaillé sous 48h si vous le souhaitez.</li>
            </ul>
            <div class="flex flex-col gap-4">
                <a href="estimation.ia/" class="inline-flex items-center justify-center px-8 py-4 rounded-sm bg-secondary hover:bg-secondary-hover text-text-main-light font-bold text-sm md:text-base text-center transition-all shadow-md hover:shadow-lg">
                    Lancer mon estimation en ligne
                </a>
                <a href="devis.html" class="inline-flex items-center justify-center px-8 py-4 rounded-sm border-2 border-primary dark:border-secondary text-primary dark:text-secondary font-semibold text-sm md:text-base hover:bg-primary/5 dark:hover:bg-white/5 transition-all text-center">
                    Passer directement au formulaire devis
                </a>
            </div>
        </div>
    </div>
</section>
"""

EXTRA_SCRIPTS = """
<script src="js/overflow-debug.js" defer></script>
<script src="js/i18n-darneo.js" defer></script>
<script src="js/mobile-cta-reveal.js" defer></script>
<script>
(function() {
    var nav = document.getElementById('mainNav');
    if (nav) {
        window.addEventListener('scroll', function() {
            nav.classList.toggle('shadow-md', window.scrollY > 20);
        });
    }
})();
</script>
"""


def main():
    cur_txt = CUR.read_text(encoding="utf-8")
    bak_txt = BAK.read_text(encoding="utf-8")

    hi = cur_txt.find("</head>")
    if hi < 0:
        raise SystemExit("current index: no </head>")
    head = cur_txt[: hi + len("</head>")]

    # Retirer bundles Stitch (conflits avec la maquette premium crème / or)
    head = head.replace(
        '\n    <link rel="stylesheet" href="css/stitch-landing.css"/>', ""
    )
    head = head.replace(
        '\n    <link rel="stylesheet" href="darneo-stitch-frontend/css/app.css"/>', ""
    )
    head = head.replace(
        '\n    <link rel="stylesheet" href="css/stitch-home-overrides.css"/>', ""
    )

    head = head.replace(
        'class="scroll-smooth darneo-stitch-homepage"',
        'class="scroll-smooth"',
        1,
    )

    # Image LCP / SEO : hero premium = visuel local (aligné backup + maquette)
    _lh3 = (
        "https://lh3.googleusercontent.com/aida-public/AB6AXuD4OjgruxYbkAkI2eTadFAi6FFl"
        "-zYnXkpuzFNn5UC_d-ZsbyxMgyPA4RrhQ7JNA48UE30Vfc3rEeyK9VLYNxcDjSLyIlBi05ukalqs9NZaqxpmfW"
        "-pl-bjqND4Y_qNuaVsmQqf8WzX_pJrXaTdjYbi6SRf0gq4jq8tbZdAJQXOCz49Qip_xtafeZ7joq2uSRsVC1ES_tx"
        "aRB9cAfEiEhIzBgYeHRw3de1zfT61UOn1f_3uPugcZAkzwQyHBqDQZYq9WtjFxQ43HKs"
    )
    _hero_ma = "https://www.darneo.ma/assets/hero-visual-new.png"
    head = head.replace(_lh3, _hero_ma)
    head, n_preload = re.subn(
        r'<link rel="preload" as="image" href="[^"]+"[^>]*/>',
        '<link rel="preload" as="image" href="assets/hero-visual-new.png" fetchpriority="high"/>',
        head,
        count=1,
    )
    if n_preload == 0 and "assets/hero-visual-new.png" not in head.split("</head>", 1)[0]:
        head = head.replace(
            "</head>",
            '    <link rel="preload" as="image" href="assets/hero-visual-new.png" fetchpriority="high"/>\n</head>',
            1,
        )

    if "darneo-premium-landing.css" not in head:
        head = head.replace(
            "</head>",
            '    <link rel="stylesheet" href="css/darneo-premium-landing.css"/>\n</head>',
            1,
        )

    bi = bak_txt.find("<body")
    bj = bak_txt.rfind("</body>")
    if bi < 0 or bj < 0:
        raise SystemExit("backup: body not found")
    bo = bak_txt.find(">", bi) + 1
    body_inner = bak_txt[bo:bj].strip()

    # Remplacer la première nav du backup
    n0 = body_inner.find("<!-- Navigation -->")
    n1 = body_inner.find("</nav>", n0)
    if n0 < 0 or n1 < 0:
        raise SystemExit("backup: nav block not found")
    n1 = body_inner.find("\n", n1 + len("</nav>"))
    body_inner = body_inner[:n0] + MAIN_NAV + body_inner[n1:]

    # Téléphone officiel
    body_inner = body_inner.replace("212664341918", "212642599470")
    body_inner = body_inner.replace("+212664341918", "+212642599470")

    # Hero : image locale + structure maquette
    body_inner = body_inner.replace(
        'src="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?q=80&w=2070&auto=format&fit=crop"',
        'src="assets/hero-visual-new.png"',
    )
    body_inner = body_inner.replace(
        'width="2070"\n            height="1380"',
        'width="1920"\n            height="1080"',
    )
    body_inner = body_inner.replace(
        '<div class="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 backdrop-blur-md border border-white/20 text-white text-xs sm:text-sm font-semibold uppercase tracking-wider mb-6 sm:mb-8">',
        '<div class="hero-badge inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 backdrop-blur-md border border-white/20 text-white text-xs sm:text-sm font-semibold uppercase tracking-wider mb-6 sm:mb-8">',
    )
    body_inner = body_inner.replace(
        """                <h1 class="font-display text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-white leading-tight mb-4 sm:mb-6 drop-shadow-lg">
                    La sérénité commence avant les travaux
                </h1>
                
                <!-- Subtitle -->
                <p class="text-base sm:text-lg md:text-xl text-white/95 font-light leading-relaxed mb-8 sm:mb-10 max-w-2xl mx-auto drop-shadow-md">
                    Rénovation, extension et coordination d'artisans — un seul interlocuteur, zéro stress.
                </p>
                
                <!-- CTA Buttons -->
                <div class="flex flex-col sm:flex-row items-center justify-center gap-4 sm:gap-5">
                    <!-- Primary CTA -->
                    <a 
                        href="devis.html" 
                        class="inline-flex items-center justify-center bg-primary hover:bg-primary/90 text-white px-8 py-3.5 rounded-[10px] font-semibold text-[15px] sm:text-base transition-all duration-200 shadow-sm hover:shadow-md group w-full sm:w-auto whitespace-nowrap"
                        style="height: 50px; min-width: fit-content; display: flex; align-items: center;"
                        aria-label="Parler de mon projet avec DARNÉO"
                    >
                        <span style="display: inline-flex; align-items: center;">Parler de mon projet</span>
                        <span class="material-symbols-outlined text-base ml-2.5" style="display: inline-flex; align-items: center;">arrow_forward</span>
                    </a>
                    
                    <!-- Secondary CTA -->
                    <a 
                        href="#services" 
                        class="inline-flex items-center justify-center bg-white/10 hover:bg-white/15 backdrop-blur-sm border border-white/60 text-white px-8 py-3.5 rounded-[10px] font-semibold text-[15px] sm:text-base transition-all duration-200 w-full sm:w-auto whitespace-nowrap"
                        style="height: 50px; min-width: fit-content; display: flex; align-items: center;"
                        aria-label="Découvrir comment fonctionne DARNÉO"
                    >
                        <span class="material-symbols-outlined text-base mr-2.5" style="display: inline-flex; align-items: center;">play_circle</span>
                        <span style="display: inline-flex; align-items: center;">Comment ça marche</span>
                    </a>
                </div>""",
        """                <h1 id="hero-visual-intro-title" class="font-display text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-white leading-tight mb-4 sm:mb-6 drop-shadow-lg">
                    La sérénité commence avant les travaux
                </h1>
                <p class="hero-react-kicker text-white/90 text-xs sm:text-sm font-sans font-semibold uppercase tracking-[0.2em] mb-6 drop-shadow-md">
                    Rénovation clé en main
                </p>
                <p class="text-base sm:text-lg md:text-xl text-white/95 font-light leading-relaxed mb-8 sm:mb-10 max-w-2xl mx-auto drop-shadow-md">
                    De la conception à la livraison, une équipe dédiée pour votre projet à Agadir et dans la région.
                </p>
                <div id="hero-visual-intro" class="flex flex-col sm:flex-row items-center justify-center gap-4 sm:gap-5 darneo-stitch-hero-ctas">
                    <a href="devis.html" class="hero-cta-primary inline-flex items-center justify-center bg-secondary hover:bg-secondary-hover text-text-main-light px-8 py-3.5 rounded-[10px] font-semibold text-[15px] sm:text-base transition-all duration-200 shadow-lg hover:shadow-xl group w-full sm:w-auto whitespace-nowrap" style="min-height: 50px;">
                        <span class="hero-cta-text">Demander un devis</span>
                        <span class="material-symbols-outlined text-base ml-2 hero-cta-icon">arrow_forward</span>
                    </a>
                    <a href="#accueil" class="inline-flex items-center justify-center bg-white/10 hover:bg-white/15 backdrop-blur-sm border-2 border-white/70 text-white px-8 py-3.5 rounded-[10px] font-semibold text-[15px] sm:text-base transition-all duration-200 w-full sm:w-auto whitespace-nowrap" style="min-height: 50px;">
                        <span class="material-symbols-outlined text-base mr-2">expand_more</span>
                        Découvrir
                    </a>
                </div>""",
    )

    # Dupliquer id hero-visual-intro sur section — le backup a section id=hero-visual-intro, les CTA ont maintenant un wrapper avec le même id par erreur. CORRECTION: section garde id, enlever id du div ctas
    body_inner = body_inner.replace(
        '<div id="hero-visual-intro" class="flex flex-col sm:flex-row',
        '<div class="flex flex-col sm:flex-row',
    )

    # Insérer bloc estimation après </section> du hero image (première section hero-visual-intro)
    marker = "</section>\n\n<!-- Hero Section -->"
    if marker not in body_inner:
        raise SystemExit("marker after hero not found")
    body_inner = body_inner.replace(marker, "</section>\n" + ESTIMATION_BLOCK + "\n<!-- Hero Section -->", 1)

    body_inner = body_inner.replace(
        '<main id="accueil" class="relative w-full bg-gradient-to-br',
        '<main id="accueil" class="darneo-main-intro relative w-full bg-gradient-to-br',
    )

    body_inner = body_inner.replace(
        '<div class="bg-white dark:bg-gray-800 rounded-2xl p-4 sm:p-6 shadow-lg flex flex-col h-full">',
        '<div class="darneo-card-feature bg-white dark:bg-gray-800 rounded-2xl p-4 sm:p-6 shadow-lg flex flex-col h-full">',
    )
    body_inner = body_inner.replace(
        '<div class="w-14 h-14 sm:w-16 sm:h-16 bg-orange-100 dark:bg-orange-900/30 rounded-lg flex items-center justify-center mb-4 mx-auto">',
        '<div class="darneo-icon-service w-14 h-14 sm:w-16 sm:h-16 bg-orange-100 dark:bg-orange-900/30 rounded-lg flex items-center justify-center mb-4 mx-auto">',
    )

    body_inner = body_inner.replace(
        "<!-- Expertise Section -->\n<section class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6 bg-surface-light dark:bg-background-dark\">",
        "<!-- Expertise Section -->\n<section id=\"expertise-atouts\" class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6 bg-surface-light dark:bg-background-dark\">",
    )

    body_inner = body_inner.replace(
        """        <!-- Trust Elements -->
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 sm:gap-6 mb-16 sm:mb-20">""",
        """        <!-- Trust Elements -->
        <div id="darneo-trust-strip" class="py-2 -mx-2 sm:mx-0 mb-10 sm:mb-12">
        <div class="darneo-trust-stats grid grid-cols-2 md:grid-cols-4 gap-4 sm:gap-6">""",
    )
    body_inner = body_inner.replace(
        """            </div>
        </div>

        <!-- Main Services Cards -->""",
        """            </div>
        </div>
        </div>

        <!-- Main Services Cards -->""",
        1,
    )

    body_inner = body_inner.replace(
        "<!-- Témoignages Section -->\n<section class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6 bg-surface-elevated dark:bg-surface-dark\">",
        "<!-- Témoignages Section -->\n<section id=\"temoignages\" class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6 bg-surface-elevated dark:bg-surface-dark\">",
    )

    body_inner = body_inner.replace(
        "<!-- Processus Section -->\n<section class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6 bg-background-light dark:bg-background-dark\">\n    <div class=\"max-w-7xl mx-auto\">",
        "<!-- Processus Section -->\n<section id=\"processus\" class=\"py-12 sm:py-16 md:py-20 lg:py-24 px-4 sm:px-6\">\n    <div class=\"max-w-7xl mx-auto processus-panel rounded-2xl px-4 sm:px-8 py-10 sm:py-14 md:py-16\">",
    )

    body_open = '<body class="darneo-home darneo-home-premium bg-background-light dark:bg-background-dark text-text-main-light dark:text-text-main-dark font-body transition-colors duration-300 scroll-smooth" data-i18n-page="index">\n'

    # Scripts fin : insérer i18n avant </body> du backup
    if "</body>" in body_inner:
        raise SystemExit("unexpected </body> inside stripped inner")
    tail_scripts = bak_txt[bj:]
    tail_scripts = tail_scripts.replace("</body>", EXTRA_SCRIPTS + "\n</body>", 1)

    out = head + "\n\n" + body_open + body_inner + "\n\n" + tail_scripts.lstrip()
    CUR.write_text(out, encoding="utf-8")
    print("Restored premium homepage →", CUR)


if __name__ == "__main__":
    main()
