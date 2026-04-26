#!/usr/bin/env python3
"""
Dynamic Sitemap Generator for DARNÉO Website
Extracts all articles from articles-data.js and generates sitemap.xml
Run this script whenever new articles are added.
"""

import re
import os
from datetime import datetime

def extract_article_slugs():
    """Extract all article slugs from articles-data.js"""
    if not os.path.exists('articles-data.js'):
        print("⚠️  articles-data.js not found")
        return []
    
    with open('articles-data.js', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract article slugs
    slugs = re.findall(r"'([^']+)':\s*{", content)
    return slugs

def generate_sitemap():
    """Generate sitemap.xml with all pages and articles"""
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # Static pages configuration
    static_pages = [
        {'url': 'https://www.darneo.ma/', 'priority': '1.0', 'changefreq': 'weekly'},
        {'url': 'https://www.darneo.ma/a-propos.html', 'priority': '0.8', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/services.html', 'priority': '0.9', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/domotique/', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/estimation.ia/', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-appartement-agadir/', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/riad-renovation-agadir/', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/estimation-travaux-agadir/', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/devis.html', 'priority': '0.9', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/guide-complet-renover-appartement', 'priority': '0.85', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/mre.html', 'priority': '0.8', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/realisations.html', 'priority': '0.9', 'changefreq': 'weekly'},
        {'url': 'https://www.darneo.ma/blog.html', 'priority': '0.8', 'changefreq': 'weekly'},
        {'url': 'https://www.darneo.ma/faq.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/contact.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/mentions-legales.html', 'priority': '0.3', 'changefreq': 'yearly'},
        {'url': 'https://www.darneo.ma/politique-confidentialite.html', 'priority': '0.3', 'changefreq': 'yearly'},
        # Pages quartiers Agadir
        {'url': 'https://www.darneo.ma/renovation-founty-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-tildi-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-talborjt-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-hay-mohammadi-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-cite-suisse-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-hay-riad-salam-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-hay-adrar-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-ait-melloul-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
        {'url': 'https://www.darneo.ma/renovation-dakhla-agadir.html', 'priority': '0.7', 'changefreq': 'monthly'},
    ]
    
    # Get article slugs
    article_slugs = extract_article_slugs()
    
    # Generate XML
    sitemap = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9
        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">
    
'''
    
    # Add static pages
    for page in static_pages:
        sitemap += f'''    <url>
        <loc>{page['url']}</loc>
        <lastmod>{current_date}</lastmod>
        <changefreq>{page['changefreq']}</changefreq>
        <priority>{page['priority']}</priority>
    </url>
    
'''
    
    # Add blog articles (clean URLs: /blog/slug/)
    for slug in article_slugs:
        sitemap += f'''    <url>
        <loc>https://www.darneo.ma/blog/{slug}/</loc>
        <lastmod>{current_date}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    
'''
    
    sitemap += '</urlset>\n'
    
    # Write to file
    with open('sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(sitemap)
    
    print(f'✅ Sitemap generated successfully!')
    print(f'   - {len(static_pages)} static pages')
    print(f'   - {len(article_slugs)} blog articles')
    print(f'   - Last modified: {current_date}')
    print(f'   - Total URLs: {len(static_pages) + len(article_slugs)}')

if __name__ == '__main__':
    generate_sitemap()









