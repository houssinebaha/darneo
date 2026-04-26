#!/usr/bin/env python3
"""
Script pour forcer le centrage des icônes dans les conteneurs bg-orange
"""

import re
import os

# Style CSS supplémentaire pour les conteneurs bg-orange
ADDITIONAL_ICON_STYLE = """        
        /* Force le centrage dans les conteneurs flex avec bg-orange */
        div.flex.items-center.justify-center.bg-orange-100 .material-symbols-outlined,
        div.flex.items-center.justify-center.bg-orange-900 .material-symbols-outlined,
        div.flex.items-center.justify-center[class*="bg-orange"] .material-symbols-outlined {
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 100% !important;
            height: 100% !important;
            margin: 0 auto !important;
            padding: 0 !important;
            line-height: 1 !important;
            text-align: center !important;
            position: relative !important;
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

def add_icon_style_for_containers(content):
    """Ajoute le style spécifique pour les conteneurs bg-orange"""
    # Vérifier si le style existe déjà
    if 'div.flex.items-center.justify-center.bg-orange-100' in content:
        return content, False
    
    # Trouver où insérer (après le style des conteneurs carrés)
    pattern = r'(\.w-\d+\.h-\d+ \.material-symbols-outlined[^}]*\})'
    if re.search(pattern, content, re.DOTALL):
        content = re.sub(
            pattern,
            r'\1' + ADDITIONAL_ICON_STYLE,
            content,
            flags=re.DOTALL
        )
        return content, True
    
    # Sinon, chercher après le dernier style d'icônes
    pattern2 = r'(/\* Centrage spécifique pour les icônes[^}]*\})'
    if re.search(pattern2, content, re.DOTALL):
        content = re.sub(
            pattern2,
            r'\1' + ADDITIONAL_ICON_STYLE,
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
    
    # Ajouter le style spécifique
    content, updated = add_icon_style_for_containers(content)
    
    if content != original_content or updated:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎯 Ajout du style spécifique pour les conteneurs bg-orange...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Style ajouté')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Centrage forcé dans les conteneurs bg-orange:')
print('   ✅ Style spécifique pour div.flex.items-center.justify-center.bg-orange-100')
print('   ✅ Margin auto pour centrage horizontal')
print('   ✅ Position relative pour meilleur contrôle')
print('   ✅ Width et height 100% pour remplir le conteneur')







