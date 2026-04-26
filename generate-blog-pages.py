#!/usr/bin/env python3
"""
Copie article.html vers blog/<slug>/index.html (coquille).
Pour le SEO (contenu indexable par Google), exécuter plutôt :
  npm run generate-articles
  (voir generate-articles.js)
"""

import re
import os

def extract_article_slugs():
    """Extract all article slugs from articles-data.js"""
    if not os.path.exists('articles-data.js'):
        print("⚠️  articles-data.js not found")
        return []
    with open('articles-data.js', 'r', encoding='utf-8') as f:
        content = f.read()
    slugs = re.findall(r"'([^']+)':\s*{", content)
    return slugs

def main():
    if not os.path.exists('article.html'):
        print("⚠️  article.html not found")
        return
    with open('article.html', 'r', encoding='utf-8') as f:
        article_html = f.read()
    slugs = extract_article_slugs()
    os.makedirs('blog', exist_ok=True)
    created = 0
    for slug in slugs:
        dir_path = os.path.join('blog', slug)
        os.makedirs(dir_path, exist_ok=True)
        index_path = os.path.join(dir_path, 'index.html')
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(article_html)
        created += 1
    print(f"✅ {created} pages générées dans blog/<slug>/index.html")
    print("   Vous pouvez ouvrir http://127.0.0.1:8080/blog/renovation-eco-responsable-maroc-materiaux-techniques/")

if __name__ == '__main__':
    main()
