#!/usr/bin/env python3
"""
Script pour ajouter la durée de lecture estimée à tous les articles
"""

import re

def estimate_reading_time(content):
    """Estime la durée de lecture basée sur le nombre de mots"""
    # Compter les mots (approximatif)
    words = len(re.findall(r'\b\w+\b', content))
    # Environ 200 mots par minute
    minutes = max(3, round(words / 200))
    return f'{minutes}-{minutes+2} min'

# Lire le fichier
with open('articles-data.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Trouver tous les articles
article_pattern = r"('([^']+)':\s*\{[^}]*?)(category:\s*'[^']+'[^}]*?title:\s*'[^']+'[^}]*?date:\s*'[^']+')([^}]*?)(readingTime:\s*'[^']+')?([^}]*?content:\s*`)"

def process_article(match):
    full_match = match.group(0)
    slug = match.group(2)
    before_date = match.group(1)
    date_section = match.group(3)
    after_date = match.group(4)
    has_reading_time = match.group(5)
    content_start = match.group(6)
    
    # Si readingTime existe déjà, ne pas modifier
    if has_reading_time:
        return full_match
    
    # Extraire le contenu pour estimer
    content_match = re.search(r"content:\s*`([\s\S]*?)`", full_match)
    if content_match:
        article_content = content_match.group(1)
        estimated_time = estimate_reading_time(article_content)
    else:
        estimated_time = '5-7 min'  # Par défaut
    
    # Construire le nouvel article avec readingTime
    new_article = before_date + date_section + after_date + f"\n        readingTime: '{estimated_time}'," + content_start
    
    return new_article

# Remplacer tous les articles
new_content = re.sub(article_pattern, process_article, content, flags=re.DOTALL)

# Sauvegarder
with open('articles-data.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('✅ Durée de lecture ajoutée à tous les articles')







