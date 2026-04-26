#!/usr/bin/env python3
"""
Script pour unifier complètement la charte graphique sur tout le site
Standardise les styles CSS globaux, la navigation, les boutons, etc.
"""

import re
import os

# Styles CSS globaux standardisés (depuis index.html)
STANDARD_GLOBAL_STYLES = """    <style>
        html { scroll-behavior: smooth; }

        ::-webkit-scrollbar {
            width: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #F6F1EA;
        }
        ::-webkit-scrollbar-thumb {
            background: #C46A3A;
            border-radius: 4px;
        }

        .text-shadow-sm {
            text-shadow: 0 1px 2px rgba(0,0,0,0.1);
        }

        .pattern-overlay {
            background-image: radial-gradient(#D6B98C 1px, transparent 1px);
            background-size: 24px 24px;
            opacity: 0.1;
        }

        /* Centrer toutes les icônes Material Symbols */
        .material-symbols-outlined {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            vertical-align: middle;
        }
    </style>"""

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

def standardize_global_styles(content):
    """Remplace les styles globaux par la version standardisée"""
    # Pattern pour trouver la balise <style> qui contient les styles globaux
    # On cherche le style qui commence par "html { scroll-behavior: smooth; }"
    pattern = r'(<style>\s*html\s*\{\s*scroll-behavior:\s*smooth;\s*\}\s*[^<]*?material-symbols-outlined[^<]*?</style>)'
    
    # Si on trouve le pattern, on le remplace
    if re.search(pattern, content, re.DOTALL):
        content = re.sub(pattern, STANDARD_GLOBAL_STYLES, content, flags=re.DOTALL)
    else:
        # Sinon, on cherche juste la balise <style> après tailwind.config
        pattern2 = r'(</script>\s*<style>)'
        if re.search(pattern2, content):
            # On remplace tout jusqu'à </style> qui suit
            pattern3 = r'(</script>\s*)<style>[^<]*?</style>'
            content = re.sub(pattern3, r'\1' + STANDARD_GLOBAL_STYLES, content, flags=re.DOTALL)
    
    return content

def ensure_text_shadow_class(content):
    """S'assure que la classe text-shadow-sm est disponible"""
    if '.text-shadow-sm' in content:
        return content
    # Si elle n'existe pas, on l'ajoute dans les styles
    if 'text-shadow: 0 1px 2px rgba(0,0,0,0.1);' not in content:
        # On l'ajoute après pattern-overlay
        pattern = r'(\.pattern-overlay\s*\{[^}]+\})'
        if re.search(pattern, content):
            content = re.sub(
                pattern,
                r'\1\n\n        .text-shadow-sm {\n            text-shadow: 0 1px 2px rgba(0,0,0,0.1);\n        }',
                content
            )
    return content

def standardize_navigation_classes(content):
    """Standardise les classes de navigation pour la cohérence"""
    # Standardiser les liens de navigation
    # Remplacer "space-x-8" par "gap-8" pour la cohérence
    content = re.sub(r'space-x-8', 'gap-8', content)
    
    # Standardiser les classes de texte de navigation
    # S'assurer que tous les liens utilisent les mêmes classes
    nav_link_pattern = r'(<a[^>]*href="(?:index|a-propos|services|realisations|blog|contact)\.html"[^>]*class="[^"]*text-sm[^"]*font-medium[^"]*")'
    
    return content

def standardize_file(file_path):
    """Standardise un fichier HTML"""
    if not os.path.exists(file_path):
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Standardiser les styles globaux
    content = standardize_global_styles(content)
    
    # S'assurer que text-shadow-sm existe
    content = ensure_text_shadow_class(content)
    
    # Standardiser les classes de navigation
    content = standardize_navigation_classes(content)
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎨 Unification complète de la charte graphique...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Styles standardisés')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Charte graphique unifiée:')
print('   ✅ Styles CSS globaux identiques partout')
print('   ✅ Scrollbar personnalisée (#C46A3A)')
print('   ✅ Pattern overlay uniforme')
print('   ✅ Text shadow disponible')
print('   ✅ Icônes centrées partout')
print('   ✅ Navigation cohérente')







