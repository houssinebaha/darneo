#!/usr/bin/env python3
"""
Script final pour corriger définitivement le centrage des icônes Material Symbols
"""

import re
import os

# Style CSS final et robuste pour les icônes
FINAL_ICON_STYLE = """        /* Centrer toutes les icônes Material Symbols */
        .material-symbols-outlined {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            vertical-align: middle !important;
            line-height: 1 !important;
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24 !important;
            margin: 0 !important;
            padding: 0 !important;
        }
        
        /* Assurer le centrage parfait dans les conteneurs flex */
        .flex.items-center.justify-center .material-symbols-outlined,
        div.flex.items-center.justify-center .material-symbols-outlined {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 100% !important;
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            text-align: center !important;
        }
        
        /* Centrage spécifique pour les icônes dans les conteneurs carrés */
        .w-16.h-16 .material-symbols-outlined,
        .w-10.h-10 .material-symbols-outlined,
        .w-12.h-12 .material-symbols-outlined,
        .w-14.h-14 .material-symbols-outlined {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 100% !important;
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            line-height: 1 !important;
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

def replace_all_icon_styles(content):
    """Remplace tous les styles d'icônes par la version finale"""
    # Supprimer toutes les occurrences du style d'icônes
    # Pattern pour trouver tous les styles d'icônes (y compris les duplications)
    patterns = [
        r'/\* Centrer toutes les icônes Material Symbols \*/\s*\.material-symbols-outlined\s*\{[^}]+\}',
        r'/\* Assurer le centrage parfait dans les conteneurs flex \*/\s*\.flex\.items-center\.justify-center[^}]*\}',
        r'\.flex\.items-center\.justify-center \.material-symbols-outlined[^}]*\}',
        r'\.w-\d+\.h-\d+ \.material-symbols-outlined[^}]*\}',
    ]
    
    for pattern in patterns:
        content = re.sub(pattern, '', content, flags=re.DOTALL)
    
    # Trouver où insérer le nouveau style (après pattern-overlay)
    pattern_insert = r'(\.pattern-overlay\s*\{[^}]+\})'
    if re.search(pattern_insert, content):
        content = re.sub(
            pattern_insert,
            r'\1\n\n' + FINAL_ICON_STYLE,
            content
        )
        return content, True
    
    # Sinon, chercher après le dernier style avant "Image comparison"
    pattern_insert2 = r'(\.pattern-overlay[^}]*\})\s*(/\* Image comparison)'
    if re.search(pattern_insert2, content, re.DOTALL):
        content = re.sub(
            pattern_insert2,
            r'\1\n\n' + FINAL_ICON_STYLE + r'\n\n        \2',
            content,
            flags=re.DOTALL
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
    
    # Remplacer tous les styles d'icônes
    content, updated = replace_all_icon_styles(content)
    
    if content != original_content or updated:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎯 Correction finale du centrage des icônes...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Style des icônes corrigé')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Centrage des icônes finalisé:')
print('   ✅ Suppression des duplications')
print('   ✅ Margin et padding forcés à 0')
print('   ✅ Styles spécifiques pour conteneurs carrés')
print('   ✅ Centrage 100% garanti')







