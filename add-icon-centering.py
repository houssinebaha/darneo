#!/usr/bin/env python3
"""
Script pour ajouter le style de centrage des icônes à tous les fichiers HTML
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

icon_style = """        /* Centrer toutes les icônes Material Symbols */
        .material-symbols-outlined {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            vertical-align: middle;
        }
"""

for file_path in html_files:
    if not os.path.exists(file_path):
        continue
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Vérifier si le style existe déjà
    if 'Centrer toutes les icônes Material Symbols' in content:
        print(f'⚠️  {file_path} : Style déjà présent')
        continue
    
    # Trouver la section </style> ou pattern-overlay pour insérer après
    pattern1 = r'(\.pattern-overlay\s*\{[^}]+\})'
    pattern2 = r'(</style>)'
    
    inserted = False
    
    # Essayer d'insérer après pattern-overlay
    if re.search(pattern1, content):
        content = re.sub(
            pattern1,
            r'\1\n\n' + icon_style,
            content
        )
        inserted = True
    # Sinon, insérer avant </style>
    elif re.search(pattern2, content):
        matches = list(re.finditer(pattern2, content))
        if matches:
            # Prendre le dernier </style> (celui de la section style principale)
            last_match = matches[-1]
            insert_pos = last_match.start()
            content = content[:insert_pos] + icon_style + '\n\n    ' + content[insert_pos:]
            inserted = True
    
    if inserted:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'✅ {file_path} : Style ajouté')
    else:
        print(f'⚠️  {file_path} : Impossible de trouver l\'emplacement')

print('\n✅ Centrage des icônes ajouté à tous les fichiers HTML')







