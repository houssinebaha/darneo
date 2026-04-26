#!/usr/bin/env python3
"""
Script to add comprehensive SEO elements to all HTML pages:
- Canonical URLs
- Hreflang tags
- Breadcrumb schema
- Enhanced meta tags
"""

import os
import re
from datetime import datetime

# Pages configuration
pages_config = {
    'index.html': {
        'canonical': 'https://www.darneo.ma/',
        'breadcrumb': [{'name': 'Accueil', 'url': 'https://www.darneo.ma/'}]
    },
    'a-propos.html': {
        'canonical': 'https://www.darneo.ma/a-propos.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'À propos', 'url': 'https://www.darneo.ma/a-propos.html'}
        ]
    },
    'services.html': {
        'canonical': 'https://www.darneo.ma/services.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Services', 'url': 'https://www.darneo.ma/services.html'}
        ]
    },
    'realisations.html': {
        'canonical': 'https://www.darneo.ma/realisations.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Réalisations', 'url': 'https://www.darneo.ma/realisations.html'}
        ]
    },
    'blog.html': {
        'canonical': 'https://www.darneo.ma/blog.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Blog', 'url': 'https://www.darneo.ma/blog.html'}
        ]
    },
    'faq.html': {
        'canonical': 'https://www.darneo.ma/faq.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'FAQ', 'url': 'https://www.darneo.ma/faq.html'}
        ]
    },
    'contact.html': {
        'canonical': 'https://www.darneo.ma/contact.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Contact', 'url': 'https://www.darneo.ma/contact.html'}
        ]
    },
    'mentions-legales.html': {
        'canonical': 'https://www.darneo.ma/mentions-legales.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Mentions légales', 'url': 'https://www.darneo.ma/mentions-legales.html'}
        ]
    },
    'politique-confidentialite.html': {
        'canonical': 'https://www.darneo.ma/politique-confidentialite.html',
        'breadcrumb': [
            {'name': 'Accueil', 'url': 'https://www.darneo.ma/'},
            {'name': 'Politique de confidentialité', 'url': 'https://www.darneo.ma/politique-confidentialite.html'}
        ]
    },
}

def generate_breadcrumb_schema(breadcrumb_items):
    """Generate BreadcrumbList schema JSON-LD"""
    items = []
    for i, item in enumerate(breadcrumb_items, 1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": item['name'],
            "item": item['url']
        })
    
    schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items
    }
    
    import json
    return json.dumps(schema, ensure_ascii=False, indent=2)

def add_seo_to_page(filename, config):
    """Add SEO elements to a page"""
    if not os.path.exists(filename):
        print(f"⚠️  {filename} not found, skipping")
        return False
    
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes = []
    
    # 1. Add canonical URL if not present
    if 'rel="canonical"' not in content:
        # Find head tag and add canonical after meta description or before closing head
        canonical_tag = f'    <link rel="canonical" href="{config["canonical"]}"/>\n'
        
        # Try to insert after meta description
        if '<meta name="description"' in content:
            content = re.sub(
                r'(<meta name="description"[^>]*/>)',
                r'\1\n' + canonical_tag,
                content,
                count=1
            )
            changes.append("Added canonical URL")
        else:
            # Insert before closing head tag
            content = re.sub(
                r'(</head>)',
                canonical_tag + r'\1',
                content,
                count=1
            )
            changes.append("Added canonical URL")
    else:
        # Update existing canonical
        content = re.sub(
            r'<link rel="canonical" href="[^"]*"/>',
            f'<link rel="canonical" href="{config["canonical"]}"/>',
            content
        )
        changes.append("Updated canonical URL")
    
    # 2. Add hreflang tags if not present
    if 'hreflang="fr-MA"' not in content:
        hreflang_tags = f'''    <!-- Language and Region -->
    <link rel="alternate" hreflang="fr-MA" href="{config["canonical"]}"/>
    <link rel="alternate" hreflang="fr" href="{config["canonical"]}"/>
    <link rel="alternate" hreflang="x-default" href="{config["canonical"]}"/>
    <meta name="geo.region" content="MA-AGD"/>
    <meta name="geo.placename" content="Agadir"/>
    <meta name="geo.position" content="30.4278;-9.5981"/>
    <meta name="ICBM" content="30.4278, -9.5981"/>
'''
        # Insert after canonical
        if 'rel="canonical"' in content:
            content = re.sub(
                r'(<link rel="canonical"[^>]*/>)',
                r'\1\n' + hreflang_tags,
                content,
                count=1
            )
            changes.append("Added hreflang tags")
    
    # 3. Add breadcrumb schema if not present
    breadcrumb_schema = generate_breadcrumb_schema(config['breadcrumb'])
    schema_tag = f'    <!-- Breadcrumb Schema -->\n    <script type="application/ld+json">\n{breadcrumb_schema}\n    </script>\n'
    
    if 'BreadcrumbList' not in content:
        # Insert before closing head tag
        content = re.sub(
            r'(</head>)',
            schema_tag + r'\1',
            content,
            count=1
        )
        changes.append("Added breadcrumb schema")
    
    # Only write if changes were made
    if content != original_content:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ {filename}: {', '.join(changes)}")
        return True
    else:
        print(f"ℹ️  {filename}: No changes needed")
        return False

# Process all pages
print("🔍 Adding SEO elements to all pages...\n")
updated_count = 0
for filename, config in pages_config.items():
    if add_seo_to_page(filename, config):
        updated_count += 1

print(f"\n✅ SEO optimization complete: {updated_count} pages updated")









