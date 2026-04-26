#!/usr/bin/env python3
"""Script pour créer les pages HTML manquantes"""
import re

# Lire le template a-propos.html
with open('a-propos.html', 'r', encoding='utf-8') as f:
    template = f.read()

# Pages à créer avec leur contenu
pages = {
    'services.html': {
        'title': 'Services de Rénovation DARNÉO | Intérieur, Extérieur, Clé en Main au Maroc',
        'description': 'Découvrez tous nos services de rénovation au Maroc : rénovation intérieure, extérieure, design d\'intérieur et rénovation clé en main. Devis gratuit.',
        'h1': 'Nos Services de Rénovation au Maroc',
        'canonical': 'https://www.darneo.ma/services.html',
    },
    'realisations.html': {
        'title': 'Nos Réalisations | Portfolio Rénovation DARNÉO - Villas, Riads, Commerces au Maroc',
        'description': 'Découvrez nos réalisations de rénovation au Maroc : villas, riads, appartements et espaces commerciaux transformés par DARNÉO. Avant/après.',
        'h1': 'Nos Réalisations',
        'canonical': 'https://www.darneo.ma/realisations.html',
    },
    'blog.html': {
        'title': 'Conseils Rénovation & Design | Blog DARNÉO',
        'description': 'Conseils, astuces et tendances en rénovation et design d\'intérieur au Maroc. Guides pratiques par les experts DARNÉO.',
        'h1': 'Conseils & Astuces Rénovation',
        'canonical': 'https://www.darneo.ma/blog.html',
    },
    'mentions-legales.html': {
        'title': 'Mentions Légales | DARNÉO',
        'description': 'Mentions légales et informations légales de DARNÉO - Entreprise de rénovation au Maroc.',
        'h1': 'Mentions Légales',
        'canonical': 'https://www.darneo.ma/mentions-legales.html',
    },
    'politique-confidentialite.html': {
        'title': 'Politique de Confidentialité | DARNÉO',
        'description': 'Politique de confidentialité et protection des données personnelles de DARNÉO.',
        'h1': 'Politique de Confidentialité',
        'canonical': 'https://www.darneo.ma/politique-confidentialite.html',
    }
}

for filename, content in pages.items():
    # Créer une copie du template
    page_content = template
    
    # Remplacer le title
    page_content = re.sub(
        r'<title>.*?</title>',
        f'<title>{content["title"]}</title>',
        page_content
    )
    
    # Remplacer la meta description
    page_content = re.sub(
        r'<meta name="description" content=".*?"/>',
        f'<meta name="description" content="{content["description"]}"/>',
        page_content
    )
    
    # Remplacer le canonical
    page_content = re.sub(
        r'<link rel="canonical" href=".*?"/>',
        f'<link rel="canonical" href="{content["canonical"]}"/>',
        page_content
    )
    
    # Remplacer l'URL dans les hreflang
    page_content = re.sub(
        r'href="https://www\.darneo\.ma/a-propos\.html"',
        f'href="{content["canonical"]}"',
        page_content
    )
    
    # Trouver et remplacer le H1 principal
    # Chercher le premier h1 dans le main
    page_content = re.sub(
        r'(<main[^>]*>.*?<h1[^>]*>)(.*?)(</h1>)',
        lambda m: m.group(1) + content['h1'] + m.group(3),
        page_content,
        count=1,
        flags=re.DOTALL
    )
    
    # Écrire le fichier
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(page_content)
    
    print(f'✅ {filename} créé')

print('\n✅ Toutes les pages ont été créées !')







