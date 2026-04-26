#!/usr/bin/env python3
"""One-off assembler: Stitch exports → unified index.html"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STITCH = ROOT.parent / "stitch_darneo_services"

HEAD = r"""<!DOCTYPE html>
<html lang="fr" class="scroll-smooth">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<meta name="description" content="DARNÉO — Rénovation et architecture d'intérieur à Agadir. Export Stitch assemblé : hero, expertise, services, projets, newsletter."/>
<title>DARNEO — Rénovation sur mesure au Maroc</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries,typography"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/icon?family=Material+Icons+Outlined" rel="stylesheet"/>
<link rel="stylesheet" href="css/app.css"/>
<script>
tailwind.config = {
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        primary: "#1C2B3A",
        secondary: "#C69B2F",
        "secondary-hover": "#A8831F",
        "background-light": "#F5F2ED",
        "background-dark": "#1C1C1C",
        "surface-light": "#FFFFFF",
        "surface-dark": "#1C2B3A",
        "text-main-light": "#1C2B3A",
        "text-main-dark": "#FFFFFF",
        charcoal: "#2E2E2C",
        "charcoal-light": "#4A4A48",
        "text-dark": "#2E2E2C",
        accent: "#C69B2F",
        "accent-brass": "#D4A84B",
      },
      fontFamily: {
        display: ["'Playfair Display'", "serif"],
        body: ["'Inter'", "system-ui", "sans-serif"],
        sans: ["'Inter'", "system-ui", "sans-serif"],
      },
      maxWidth: { "8xl": "90rem" },
      borderRadius: {
        DEFAULT: "0.25rem",
        lg: "0.5rem",
        xl: "1rem",
      },
    },
  },
};
</script>
<script type="application/ld+json" id="darneo-global-business">
{
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "@id": "https://www.darneo.ma/#business",
  "name": "DARNÉO",
  "alternateName": "Darneo Rénovation Agadir",
  "url": "https://www.darneo.ma",
  "logo": "https://www.darneo.ma/logo.png",
  "image": "https://www.darneo.ma/assets/hero-visual-new.png",
  "description": "Entreprise de rénovation clé en main à Agadir depuis 2015. Appartements, villas, cuisines, salles de bain. Zellige, tadelakt, finitions haut de gamme.",
  "foundingDate": "2015",
  "telephone": "+212642599470",
  "email": "contact@darneo.ma",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "I603 Avenue El Aaz, Tilila",
    "addressLocality": "Agadir",
    "addressRegion": "Souss-Massa",
    "postalCode": "80000",
    "addressCountry": "MA"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": 30.4278, "longitude": -9.5981 },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
    "opens": "09:00",
    "closes": "18:00"
  }],
  "areaServed": [
    { "@type": "City", "name": "Agadir" },
    { "@type": "City", "name": "Inzegane" },
    { "@type": "City", "name": "Ait Melloul" },
    { "@type": "City", "name": "Dcheira" },
    { "@type": "City", "name": "Taroudant" },
    { "@type": "City", "name": "Tiznit" }
  ],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Services de rénovation",
    "itemListElement": [
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Rénovation intérieure appartement" } },
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Rénovation villa clé en main" } },
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Rénovation cuisine sur mesure" } },
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Rénovation salle de bain" } },
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Pose zellige et tadelakt" } },
      { "@type": "Offer", "itemOffered": { "@type": "Service", "name": "Coordination chantier clé en main" } }
    ]
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.9",
    "reviewCount": "63",
    "bestRating": "5"
  },
  "sameAs": ["https://share.google/UPbd75kRyFejwV4AM"]
}
</script>
</head>
"""

NAV = r"""<body class="bg-background-light dark:bg-background-dark text-text-main-light dark:text-text-main-dark font-body transition-colors duration-300">
<nav class="sticky top-0 z-50 bg-background-light/95 dark:bg-background-dark/95 backdrop-blur-sm border-b border-primary/10 dark:border-surface-light/10" aria-label="Navigation principale">
<div class="max-w-8xl mx-auto px-4 sm:px-6 lg:px-8">
<div class="flex justify-between items-center h-20">
<div class="flex-shrink-0 flex items-center gap-2">
<a href="#accueil" class="flex items-center gap-2">
<div class="w-10 h-10 bg-primary flex items-center justify-center rounded-sm text-white" aria-hidden="true">
<span class="material-symbols-outlined text-2xl">architecture</span>
</div>
<span class="font-display font-bold text-2xl tracking-wide text-primary dark:text-secondary">DARNEO</span>
</a>
</div>
<div class="hidden md:flex items-center space-x-8">
<a class="text-sm font-medium hover:text-primary transition-colors" href="#accueil">Accueil</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#services">Nos Services</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#projets">Réalisations</a>
<a class="text-sm font-medium hover:text-primary transition-colors" href="#expertise">Expertise</a>
</div>
<div class="hidden md:flex items-center space-x-6">
<a class="flex items-center text-sm font-semibold opacity-80 hover:opacity-100 transition-opacity" href="tel:+212642599470">
<span class="material-symbols-outlined text-lg mr-2" aria-hidden="true">call</span>
+212 642 599 470
</a>
<a class="bg-primary hover:bg-primary/90 text-white px-6 py-2.5 rounded-sm text-sm font-medium transition-all shadow-lg hover:shadow-primary/30 flex items-center" href="#devis">Demander un devis</a>
</div>
<div class="md:hidden flex items-center">
<button type="button" id="nav-toggle" class="text-primary dark:text-white p-2 rounded-sm" aria-expanded="false" aria-controls="mobile-menu">
<span class="material-symbols-outlined text-3xl" aria-hidden="true">menu</span>
</button>
</div>
</div>
<div id="mobile-menu" class="hidden md:hidden border-t border-primary/10 dark:border-surface-light/10 pb-4" role="dialog" aria-label="Menu">
<div class="flex flex-col gap-1 pt-4">
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#accueil">Accueil</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#services">Nos Services</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#projets">Réalisations</a>
<a class="text-base font-medium py-2 px-2 rounded-sm hover:bg-primary/5 dark:hover:bg-white/5" href="#expertise">Expertise</a>
<a class="text-base font-semibold py-3 px-2 mt-2 text-primary dark:text-secondary" href="tel:+212642599470">+212 642 599 470</a>
<a class="text-center bg-primary text-white py-3 rounded-sm font-medium" href="#devis">Demander un devis</a>
</div>
</div>
</div>
</nav>
"""

GRADIENT = r"""<div class="w-full h-1.5 bg-gradient-to-r from-primary via-secondary to-primary" role="presentation"></div>
"""

FOOTER_NEWSLETTER_AND_REST = r"""<section class="bg-[#CCFBF1] dark:bg-[#1E293B] py-16 md:py-20 px-6 sm:px-10 lg:px-20 border-b border-primary/10" aria-labelledby="newsletter-heading">
<div class="max-w-7xl mx-auto flex flex-col lg:flex-row items-center justify-between gap-10">
<div class="max-w-xl text-center lg:text-left">
<h2 id="newsletter-heading" class="font-display text-3xl md:text-4xl font-bold text-[#1E293B] dark:text-[#F0FDFA] mb-3 tracking-tight">Restez inspiré</h2>
<p class="text-[#595048] dark:text-[#a89f99] text-base leading-relaxed">Abonnez-vous à notre newsletter pour découvrir nos derniers projets et nos inspirations architecturales.</p>
</div>
<div class="w-full max-w-md">
<form class="relative flex items-center" action="#" method="post">
<label class="sr-only" for="newsletter-email">Votre adresse email</label>
<input id="newsletter-email" name="email" class="w-full bg-white dark:bg-[#3e3430] border-none text-[#2E2E2C] dark:text-white placeholder-[#827168] py-4 pl-6 pr-32 rounded-lg shadow-sm focus:ring-2 focus:ring-primary focus:outline-none transition-all" placeholder="Votre adresse email" type="email" autocomplete="email"/>
<button class="absolute right-2 top-2 bottom-2 bg-primary hover:bg-[#a9572b] text-white font-bold py-2 px-6 rounded-md transition-colors duration-300" type="button">S'inscrire</button>
</form>
</div>
</div>
</section>
<footer class="bg-primary text-white pt-16 md:pt-20 pb-10 px-6 sm:px-10 lg:px-20 relative overflow-hidden">
<div class="absolute inset-0 opacity-5 pointer-events-none" style="background-image: url('https://lh3.googleusercontent.com/aida-public/AB6AXuBkUkGiQ432zuEYfk-KBJwjenhV5vZY2O34T8AA1u_UXYyZokYX1bko_P7exsjlpYHAjs5OTXl4HFcm1kZ2EKSsqeUKNPcD3fmSlkc24Wyde9IbFHpFjsJV-pdKC2hCgWkEpdcGJXrXIQQdPf_JNYepPzI6ZOwYrAPNtlekSri3D0RB8NKM4Z7kQvKKQJOaBAyBV6OSnrTco79TyPoxiqtw98uuSDTt9Z-Mz6NNgI03hP0raQpudZc6MZMSQVFClAkpNQytvY3reKw');" aria-hidden="true"></div>
<div class="max-w-7xl mx-auto relative z-10">
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 lg:gap-10 mb-16">
<div class="flex flex-col gap-6">
<a class="inline-block" href="#accueil"><h2 class="font-display text-3xl font-extrabold tracking-tight text-white uppercase">DARNEO</h2></a>
<p class="text-white/80 text-sm leading-relaxed max-w-xs font-light">Rénovation et architecture d'intérieur à Agadir.<br/>L'art de vivre marocain, l'exigence européenne.</p>
</div>
<div class="flex flex-col gap-6">
<h3 class="text-xs font-bold tracking-widest text-[#F0FDFA]/60 uppercase">Explorer</h3>
<nav class="flex flex-col gap-3" aria-label="Pied de page">
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#accueil">Accueil</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#services">Services</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#projets">Réalisations</a>
<a class="text-[#F0FDFA] hover:text-accent-brass transition-colors duration-300 text-sm font-medium" href="#expertise">Expertise</a>
</nav>
</div>
<div class="flex flex-col gap-6">
<h3 class="text-xs font-bold tracking-widest text-[#F0FDFA]/60 uppercase">Nous contacter</h3>
<div class="flex flex-col gap-4">
<div class="flex items-start gap-3 text-[#F0FDFA]">
<span class="material-symbols-outlined text-accent-brass text-[20px] mt-0.5" aria-hidden="true">location_on</span>
<div class="flex flex-col text-sm font-light leading-relaxed">
<span>I603 Avenue El Aaz, Tilila</span>
<span>80000 Agadir, Maroc</span>
</div>
</div>
<a class="flex items-center gap-3 text-[#F0FDFA] group" href="tel:+212642599470">
<span class="material-symbols-outlined text-accent-brass text-[20px] group-hover:text-white transition-colors" aria-hidden="true">call</span>
<span class="text-sm font-light group-hover:text-accent-brass transition-colors">+212 642 599 470</span>
</a>
<a class="flex items-center gap-3 text-[#F0FDFA] group" href="mailto:contact@darneo.ma">
<span class="material-symbols-outlined text-accent-brass text-[20px] group-hover:text-white transition-colors" aria-hidden="true">mail</span>
<span class="text-sm font-light group-hover:text-accent-brass transition-colors">contact@darneo.ma</span>
</a>
</div>
</div>
<div class="flex flex-col gap-6">
<h3 class="text-xs font-bold tracking-widest text-[#F0FDFA]/60 uppercase">Suivez-nous</h3>
<div class="flex gap-4">
<a aria-label="Instagram" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center text-white hover:bg-accent-brass hover:border-accent-brass hover:text-primary transition-all duration-300" href="https://www.instagram.com" rel="noopener noreferrer"><span class="font-bold text-sm">Ig</span></a>
<a aria-label="LinkedIn" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center text-white hover:bg-accent-brass hover:border-accent-brass hover:text-primary transition-all duration-300" href="https://www.linkedin.com" rel="noopener noreferrer"><span class="font-bold text-sm">Li</span></a>
</div>
<p class="text-[#F0FDFA]/60 text-xs mt-4 font-light">Inspirations et coulisses de chantier.</p>
</div>
</div>
<div class="h-px w-full bg-white/10 mb-8"></div>
<div class="flex flex-col md:flex-row justify-between items-center gap-4 text-xs font-light text-[#F0FDFA]/70">
<p>© 2026 DARNEO. Tous droits réservés.</p>
<div class="flex flex-wrap items-center justify-center gap-6">
<a class="hover:text-accent-brass transition-colors" href="https://www.darneo.ma/mentions-legales.html">Mentions légales</a>
<a class="hover:text-accent-brass transition-colors" href="https://www.darneo.ma/politique-confidentialite.html">Politique de confidentialité</a>
</div>
</div>
</div>
</footer>
<script src="js/app.js"></script>
</body>
</html>
"""


def extract(path: Path, start: str, end: str) -> str:
    text = path.read_text(encoding="utf-8")
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


def main():
    hero = STITCH / "darneo_homepage_hero" / "code.html"
    services = STITCH / "darneo_nos_services_section" / "code.html"
    projets = STITCH / "darneo_nos_projets_section" / "code.html"

    hero_main = extract(
        hero,
        '<main class="relative w-full">',
        "</main>",
    )
    hero_expertise = extract(
        hero,
        '<section class="py-16 px-4 bg-background-light dark:bg-background-dark">',
        "</section>",
    ).replace(
        '<section class="py-16 px-4 bg-background-light dark:bg-background-dark">',
        '<section id="expertise" class="py-16 md:py-24 px-4 sm:px-6 lg:px-8 bg-background-light dark:bg-background-dark section-pad-tight">',
        1,
    )

    svc_inner = extract(
        services,
        '<div class="mb-16 border-b border-secondary/40 pb-6">',
        "</main>",
    )
    services_block = (
        '<section id="services" class="bg-background-light dark:bg-background-dark section-pad border-t border-primary/5">\n'
        '<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">\n'
        + svc_inner
        + "\n</div>\n</section>"
    )

    proj_inner = extract(
        projets,
        '<div class="mb-12 flex flex-col md:flex-row md:items-end justify-between gap-4">',
        "</main>",
    )
    proj_block = (
        '<section id="projets" class="bg-background-light dark:bg-background-dark section-pad border-t border-primary/5">\n'
        '<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">\n'
        + proj_inner
        + "\n</div>\n</section>"
    )

    # Hero: add id accueil on main; CTA anchors
    hero_main = hero_main.replace(
        '<main class="relative w-full">',
        '<main id="accueil" class="relative w-full">',
        1,
    )
    hero_main = hero_main.replace(
        'href="#">\n                            Demander un devis',
        'href="#devis">\n                            Demander un devis',
        1,
    )
    hero_main = hero_main.replace(
        'href="#">\n                            Nos projets',
        'href="#projets">\n                            Nos projets',
        1,
    )

    # Before/after sliders: ensure hit area + shared handler (Stitch used inline oninput)
    def add_comparison_class(m):
        tag = m.group(0)
        if "comparison-range" in tag:
            return tag
        return re.sub(
            r'class="([^"]*)"',
            r'class="comparison-range \1"',
            tag,
            count=1,
        )

    proj_block = re.sub(r"<input\b[^>]*type=\"range\"[^>]*/>", add_comparison_class, proj_block)

    def ensure_range_aria(m):
        tag = m.group(0)
        if "aria-label=" in tag:
            return tag
        return tag.replace("<input ", '<input aria-label="Contrôle avant/après rénovation" ', 1)

    proj_block = re.sub(r"<input\b[^>]*type=\"range\"[^>]*/>", ensure_range_aria, proj_block)

    devis_anchor = (
        '<section id="devis" class="py-14 md:py-20 px-4 bg-primary text-white text-center">'
        '<div class="max-w-3xl mx-auto">'
        '<h2 class="font-display text-3xl md:text-4xl font-bold mb-4">Un projet de rénovation ?</h2>'
        '<p class="text-white/85 text-lg mb-8 font-light leading-relaxed">'
        "Décrivez-nous votre bien à Agadir ou dans la région : nous revenons vers vous avec une première orientation claire."
        "</p>"
        '<a class="inline-flex items-center justify-center px-10 py-4 bg-secondary text-text-main-light font-semibold rounded-sm hover:bg-secondary-hover transition-all shadow-lg" href="https://www.darneo.ma/devis.html">Demander un devis en ligne</a>'
        "</div></section>"
    )

    out = (
        HEAD
        + NAV
        + hero_main
        + "\n"
        + hero_expertise
        + "\n"
        + services_block
        + "\n"
        + GRADIENT
        + "\n"
        + proj_block
        + "\n"
        + devis_anchor
        + "\n"
        + FOOTER_NEWSLETTER_AND_REST
    )

    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print("Wrote", ROOT / "index.html")


if __name__ == "__main__":
    main()
