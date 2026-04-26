#!/usr/bin/env python3
"""
Script pour standardiser la charte graphique sur tout le site
Applique la même configuration Tailwind et styles CSS à tous les fichiers HTML
"""

import re
import os

# Configuration Tailwind de référence (depuis index.html)
TAILWIND_CONFIG = """        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        primary: "#C46A3A", // Terracotta / Clay
                        secondary: "#D6B98C", // Soft Brass / Sand
                        "secondary-hover": "#C5A87B",
                        "background-light": "#F6F1EA", // Warm Off-White / Plaster
                        "background-dark": "#1C1C1C", // Dark Charcoal
                        "surface-light": "#FFFFFF",
                        "surface-dark": "#2A2A2A",
                        "surface-elevated": "#EFE8DE",
                        "text-main-light": "#2E2E2C", // Charcoal
                        "text-main-dark": "#F6F1EA",
                        "accent": "#D6B98C",
                    },
                    fontFamily: {
                        display: ["'Playfair Display'", "serif"],
                        body: ["'Inter'", "system-ui", "sans-serif"],
                        sans: ["'Inter'", "system-ui", "sans-serif"],
                    },
                    borderRadius: {
                        DEFAULT: "0.25rem",
                        'lg': '0.5rem',
                        'xl': '1rem',
                    },
                },
            },
        };"""

# Style CSS pour centrer les icônes
ICON_CENTERING_STYLE = """        /* Centrer toutes les icônes Material Symbols */
        .material-symbols-outlined {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            vertical-align: middle;
        }"""

html_files = [
    'article.html',
    'services.html',
    'a-propos.html',
    'devis.html',
    'contact.html',
    'blog.html',
    'faq.html',
    'realisations.html',
    'mentions-legales.html',
    'politique-confidentialite.html'
]

def standardize_tailwind_config(content):
    """Remplace la configuration Tailwind par la version standardisée"""
    # Pattern pour trouver tailwind.config
    pattern = r'(\s*)tailwind\.config\s*=\s*\{[^}]*?theme:\s*\{[^}]*?extend:\s*\{[^}]*?colors:\s*\{[^}]*?\}[^}]*?\}[^}]*?\}[^}]*?\};'
    
    def replace_config(match):
        indent = match.group(1)
        return indent + TAILWIND_CONFIG
    
    new_content = re.sub(pattern, replace_config, content, flags=re.DOTALL)
    return new_content

def ensure_icon_centering(content):
    """S'assure que le style de centrage des icônes est présent"""
    if 'Centrer toutes les icônes Material Symbols' in content:
        return content
    
    # Insérer après pattern-overlay
    pattern = r'(\.pattern-overlay\s*\{[^}]+\})'
    if re.search(pattern, content):
        content = re.sub(
            pattern,
            r'\1\n\n' + ICON_CENTERING_STYLE,
            content
        )
    return content

def standardize_file(file_path):
    """Standardise un fichier HTML"""
    if not os.path.exists(file_path):
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Standardiser Tailwind config
    content = standardize_tailwind_config(content)
    
    # Ajouter centrage des icônes
    content = ensure_icon_centering(content)
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎨 Standardisation de la charte graphique...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Charte graphique standardisée')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Charte graphique standardisée:')
print('   ✅ Couleurs: Primary (#C46A3A), Secondary (#D6B98C)')
print('   ✅ Typographie: Playfair Display (titres) + Inter (corps)')
print('   ✅ Border radius: 0.25rem, 0.5rem, 1rem')
print('   ✅ Icônes centrées partout')







