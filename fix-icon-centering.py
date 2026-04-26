#!/usr/bin/env python3
"""
Script pour améliorer le centrage des icônes Material Symbols
"""

import re
import os

# Style CSS amélioré pour les icônes
IMPROVED_ICON_STYLE = """        /* Centrer toutes les icônes Material Symbols */
        .material-symbols-outlined {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            vertical-align: middle !important;
            line-height: 1 !important;
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24 !important;
        }
        
        /* Assurer le centrage parfait dans les conteneurs flex */
        .flex.items-center.justify-center .material-symbols-outlined {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 100% !important;
            height: 100% !important;
        }"""

html_files = [
    'index.html',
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

def replace_icon_style(content):
    """Remplace le style des icônes par la version améliorée"""
    # Pattern pour trouver le style actuel des icônes
    pattern = r'(/\* Centrer toutes les icônes Material Symbols \*/\s*\.material-symbols-outlined\s*\{[^}]+\})'
    
    if re.search(pattern, content, re.DOTALL):
        content = re.sub(pattern, IMPROVED_ICON_STYLE, content, flags=re.DOTALL)
        return content, True
    
    # Si le pattern n'est pas trouvé, chercher juste la classe
    pattern2 = r'(\.material-symbols-outlined\s*\{[^}]+\})'
    if re.search(pattern2, content, re.DOTALL):
        content = re.sub(pattern2, IMPROVED_ICON_STYLE.split('\n')[1], content, flags=re.DOTALL)
        # Ajouter le style complet après pattern-overlay
        pattern3 = r'(\.pattern-overlay\s*\{[^}]+\})'
        if re.search(pattern3, content):
            content = re.sub(
                pattern3,
                r'\1\n\n' + IMPROVED_ICON_STYLE,
                content
            )
            return content, True
    
    return content, False

def standardize_file(file_path):
    """Standardise un fichier HTML"""
    if not os.path.exists(file_path):
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Remplacer le style des icônes
    content, updated = replace_icon_style(content)
    
    if content != original_content or updated:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎯 Amélioration du centrage des icônes...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Style des icônes amélioré')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Centrage des icônes amélioré:')
print('   ✅ Line-height: 1 pour un alignement parfait')
print('   ✅ Font-variation-settings configuré')
print('   ✅ Centrage 100% dans les conteneurs flex')
print('   ✅ Width et height 100% dans les conteneurs flex')







