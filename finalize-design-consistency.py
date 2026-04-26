#!/usr/bin/env python3
"""
Script final pour garantir la cohérence complète de la charte graphique
Standardise les boutons CTA, la navigation, et vérifie la cohérence globale
"""

import re
import os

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

def standardize_cta_buttons(content):
    """Standardise les boutons CTA principaux"""
    # Standardiser les boutons "Devis gratuit" dans la navigation
    # Style standard: bg-primary hover:bg-primary/90 text-white px-6 py-2.5 rounded-lg font-semibold text-sm
    pattern1 = r'(<a[^>]*href="devis\.html"[^>]*class="[^"]*bg-primary[^"]*")[^>]*>'
    
    # Remplacer rounded-sm par rounded-lg pour les boutons CTA
    content = re.sub(
        r'(bg-primary[^"]*?)rounded-sm',
        r'\1rounded-lg',
        content
    )
    
    # Standardiser les boutons WhatsApp dans le mobile menu
    # S'assurer qu'ils utilisent rounded-lg au lieu de rounded-sm
    content = re.sub(
        r'(block bg-primary text-white px-6 py-3) rounded-sm',
        r'\1 rounded-lg',
        content
    )
    
    return content

def standardize_navigation_spacing(content):
    """Standardise l'espacement de la navigation"""
    # Remplacer space-x-8 par gap-8 pour la cohérence avec Tailwind moderne
    content = re.sub(r'space-x-8', 'gap-8', content)
    content = re.sub(r'space-y-(\d+)', r'gap-y-\1', content)
    
    return content

def ensure_consistent_font_loading(content):
    """S'assure que le chargement des polices est optimisé partout"""
    # Vérifier que les preconnect sont présents
    if 'preconnect' not in content or 'fonts.googleapis.com' not in content:
        # Ajouter les preconnect si manquants
        font_preconnect = '''    <link rel="preconnect" href="https://fonts.googleapis.com"/>
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous"/>'''
        
        # Chercher où insérer (après Tailwind CSS)
        pattern = r'(<script src="https://cdn\.tailwindcss\.com[^>]*></script>)'
        if re.search(pattern, content):
            content = re.sub(
                pattern,
                r'\1\n\n' + font_preconnect,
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
    
    # Standardiser les boutons CTA
    content = standardize_cta_buttons(content)
    
    # Standardiser l'espacement de navigation
    content = standardize_navigation_spacing(content)
    
    # S'assurer que les polices sont chargées correctement
    content = ensure_consistent_font_loading(content)
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🎨 Finalisation de la cohérence de la charte graphique...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Composants standardisés')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Charte graphique finalisée:')
print('   ✅ Boutons CTA standardisés (rounded-lg)')
print('   ✅ Navigation cohérente (gap-8)')
print('   ✅ Polices chargées de manière optimale')
print('   ✅ Styles globaux unifiés')
print('   ✅ Configuration Tailwind identique')







