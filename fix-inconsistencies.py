#!/usr/bin/env python3
"""
Script pour corriger les incohérences d'informations sur le site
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

def fix_founding_date(content):
    """Corrige la date de fondation - utilise 2015 partout"""
    # Remplacer "Depuis 2000" par "Depuis 2015"
    content = re.sub(r'Depuis 2000', 'Depuis 2015', content)
    # Remplacer "depuis 2010" par "depuis 2015"
    content = re.sub(r'depuis 2010', 'depuis 2015', content)
    content = re.sub(r'Depuis 2010', 'Depuis 2015', content)
    # Remplacer "depuis plus de 10 ans" par "depuis plus de 9 ans" (2015 à 2024)
    content = re.sub(r'depuis plus de 10 ans', 'depuis plus de 9 ans', content)
    return content

def standardize_phone(content):
    """Standardise le format du téléphone"""
    # Standardiser tous les formats vers +212664341918 (sans tirets, avec +)
    # Remplacer +212-664-341-918 par +212664341918
    content = re.sub(r'\+212-664-341-918', '+212664341918', content)
    # Remplacer +212 664 341 918 par +212664341918
    content = re.sub(r'\+212\s+664\s+341\s+918', '+212664341918', content)
    # S'assurer que tous les numéros ont le + au début
    content = re.sub(r'(?<!\+)212664341918', '+212664341918', content)
    return content

def standardize_whatsapp(content):
    """Standardise les liens WhatsApp"""
    # S'assurer que tous les liens WhatsApp utilisent le format correct (sans +)
    content = re.sub(r'https://wa\.me/\+212664341918', 'https://wa.me/212664341918', content)
    content = re.sub(r'https://wa\.me/212-664-341-918', 'https://wa.me/212664341918', content)
    return content

def fix_phone_display(content):
    """Corrige l'affichage du téléphone pour l'affichage (avec espaces)"""
    # Pour l'affichage visuel, on peut garder +212 664 341 918 mais s'assurer que les liens utilisent le bon format
    # Les liens tel: doivent utiliser +212664341918
    content = re.sub(r'tel:\+212\s+664\s+341\s+918', 'tel:+212664341918', content)
    content = re.sub(r'tel:\+212-664-341-918', 'tel:+212664341918', content)
    return content

def standardize_file(file_path):
    """Standardise un fichier HTML"""
    if not os.path.exists(file_path):
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Corriger la date de fondation
    content = fix_founding_date(content)
    
    # Standardiser le téléphone
    content = standardize_phone(content)
    
    # Standardiser WhatsApp
    content = standardize_whatsapp(content)
    
    # Corriger les liens tel:
    content = fix_phone_display(content)
    
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

print('🔍 Vérification et correction des incohérences...')
print('')

updated = 0
for file_path in html_files:
    if standardize_file(file_path):
        print(f'✅ {file_path} : Incohérences corrigées')
        updated += 1
    else:
        print(f'✓  {file_path} : Déjà conforme')

print('')
print(f'✅ {updated} fichier(s) mis à jour')
print('')
print('💡 Corrections appliquées:')
print('   ✅ Date de fondation : 2015 (unifié partout)')
print('   ✅ Téléphone : +212664341918 (format standardisé)')
print('   ✅ WhatsApp : https://wa.me/212664341918 (format correct)')
print('   ✅ Liens tel: : tel:+212664341918 (format standardisé)')







