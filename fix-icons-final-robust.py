#!/usr/bin/env python3
"""
Script final et robuste pour centrer les icônes Material Symbols
"""

import re
import os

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

def add_robust_icon_centering(content):
    """Ajoute un style CSS très robuste pour centrer les icônes"""
    
    # Style CSS robuste à ajouter
    robust_style = """
        /* Style très spécifique pour forcer le centrage parfait des icônes Material Symbols */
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
            text-align: center !important;
            font-size: inherit !important;
        }
        
        /* Forcer le centrage du conteneur lui-même */
        .w-16.h-16.flex.items-center.justify-center,
        .w-10.h-10.flex.items-center.justify-center,
        .w-12.h-12.flex.items-center.justify-center,
        .w-14.h-14.flex.items-center.justify-center {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            text-align: center !important;
        }"""
    
    # Vérifier si le style existe déjà
    if 'Forcer le centrage du conteneur lui-même' in content:
        return content, False
    
    # Trouver où insérer (après le dernier style d'icônes)
    pattern = r'(/\* Force le centrage dans les conteneurs flex avec bg-orange \*/[^}]*\})'
    if re.search(pattern, content, re.DOTALL):
        content = re.sub(
            pattern,
            r'\1' + robust_style,
            content,
            flags=re.DOTALL
        )
        return content, True
    
    # Sinon, chercher après pattern-overlay
    pattern2 = r'(\.pattern-overlay\s*\{[^}]+\})'
    if re.search(pattern2, content):
        content = re.sub(
            pattern2,
            r'\1' + robust_style,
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
    
    # Ajouter le style robuste
    content, updated = add_robust_icon_centering(content)
    
    if content != original_content or updated:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎯 Ajout de styles CSS robustes pour centrer les icônes...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Style robuste ajouté')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Styles CSS robustes ajoutés:')
print('   ✅ Styles très spécifiques pour conteneurs carrés')
print('   ✅ Centrage forcé du conteneur lui-même')
print('   ✅ font-size: inherit pour éviter les décalages')
print('   ✅ Tous les !important pour priorité maximale')







