#!/usr/bin/env python3
"""
Advanced Internal Linking System for DARNÉO Blog
Applies SEO-optimized internal links based on content clustering
"""

import json
import re
import sys
from typing import Dict, List, Set

CONFIG_FILE = 'interlinking-config.json'
ARTICLES_FILE = 'articles-data.js'

def load_config():
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def build_cluster_map(config):
    """Map article slugs to clusters"""
    cluster_map = {}
    for cluster_name, cluster_data in config['clusters'].items():
        for article_slug in cluster_data['articles']:
            cluster_map[article_slug] = cluster_name
    return cluster_map

def get_link_targets(article_slug, config, cluster_map):
    """Get target articles for linking"""
    if article_slug not in cluster_map:
        return []
    
    cluster = cluster_map[article_slug]
    rules = config['linking_rules']
    targets = []
    
    # Same cluster articles
    same_cluster = [a for a in config['clusters'][cluster]['articles'] if a != article_slug]
    for target in same_cluster[:rules['max_same_cluster']]:
        anchors = config['anchor_text_variations'].get(target, [])
        if anchors:
            targets.append({'slug': target, 'anchors': anchors})
    
    # Cross cluster
    cross_clusters = config['cross_cluster_links'].get(cluster, [])
    cross_count = 0
    for cross_cluster in cross_clusters:
        if cross_count >= rules['max_cross_cluster']:
            break
        for target in config['clusters'][cross_cluster]['articles']:
            if target != article_slug and target not in [t['slug'] for t in targets]:
                anchors = config['anchor_text_variations'].get(target, [])
                if anchors:
                    targets.append({'slug': target, 'anchors': anchors})
                    cross_count += 1
                    break
    
    # Pillar
    pillar = config['clusters'][cluster]['pillar_article']
    if pillar != article_slug and pillar not in [t['slug'] for t in targets]:
        anchors = config['anchor_text_variations'].get(pillar, [])
        if anchors:
            targets.append({'slug': pillar, 'anchors': anchors})
    
    return targets[:rules['max_links_per_article']]

def add_links_to_content(content, targets, config):
    """Add internal links to content"""
    used_anchors = set()
    links_added = 0
    new_content = content
    
    for target in targets:
        if links_added >= config['linking_rules']['max_links_per_article']:
            break
        
        for anchor in target['anchors']:
            if anchor.lower() in used_anchors:
                continue
            
            # Check if already linked
            if f'/blog/{target["slug"]}/' in new_content:
                pattern = rf'<a[^>]*>{re.escape(anchor)}</a>'
                if re.search(pattern, new_content, re.IGNORECASE):
                    continue
            
            # Find anchor text (whole word, case-insensitive)
            pattern = r'\b' + re.escape(anchor) + r'\b'
            matches = list(re.finditer(pattern, new_content, re.IGNORECASE))
            
            for match in matches:
                start = match.start()
                before = new_content[:start]
                
                # Check if inside existing link
                last_link_start = before.rfind('<a ')
                last_link_end = before.rfind('</a>')
                
                if last_link_start <= last_link_end:  # Not inside a link
                    original_text = match.group(0)
                    link = f'<a href="/blog/{target["slug"]}/" class="text-primary hover:underline font-semibold">{original_text}</a>'
                    new_content = new_content[:start] + link + new_content[match.end():]
                    used_anchors.add(anchor.lower())
                    links_added += 1
                    break
        
        if links_added >= config['linking_rules']['min_links_per_article']:
            break
    
    return new_content, links_added

def main():
    print("🔗 Advanced Internal Linking System for DARNÉO")
    print("=" * 60)
    
    # Load config
    config = load_config()
    cluster_map = build_cluster_map(config)
    
    # Read articles file
    with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
        file_content = f.read()
    
    # Find all articles
    article_pattern = r"'([^']+)':\s*\{[^}]*?content:\s*`([\s\S]*?)`"
    articles = {}
    
    for match in re.finditer(article_pattern, file_content):
        slug = match.group(1)
        content = match.group(2)
        articles[slug] = {
            'content': content,
            'full_match': match.group(0),
            'start': match.start(),
            'end': match.end()
        }
    
    print(f"\n📚 Found {len(articles)} articles")
    
    # Process articles
    total_links = 0
    updates = []
    
    for slug, article_data in articles.items():
        print(f"\n  Processing: {slug[:50]}...")
        
        targets = get_link_targets(slug, config, cluster_map)
        if not targets:
            print(f"    ⚠️  No targets")
            continue
        
        new_content, links_added = add_links_to_content(
            article_data['content'], 
            targets, 
            config
        )
        
        if links_added > 0:
            # Replace in file content
            old_full = article_data['full_match']
            new_full = old_full.replace(article_data['content'], new_content)
            file_content = file_content.replace(old_full, new_full, 1)
            
            total_links += links_added
            print(f"    ✅ Added {links_added} links")
        else:
            print(f"    ⚠️  No links added")
    
    # Write file
    print(f"\n💾 Writing file...")
    with open(ARTICLES_FILE, 'w', encoding='utf-8') as f:
        f.write(file_content)
    
    print(f"\n✅ Complete!")
    print(f"📊 Total links added: {total_links}")
    print("=" * 60)

if __name__ == '__main__':
    main()







