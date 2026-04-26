#!/usr/bin/env python3
"""
Enhanced Internal Linking System - Second Pass
Adds more links with flexible anchor matching
"""

import json
import re
from typing import Dict, List, Set

CONFIG_FILE = 'interlinking-config.json'
ARTICLES_FILE = 'articles-data.js'

def load_config():
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def build_cluster_map(config):
    cluster_map = {}
    for cluster_name, cluster_data in config['clusters'].items():
        for article_slug in cluster_data['articles']:
            cluster_map[article_slug] = cluster_name
    return cluster_map

def get_link_targets(article_slug, config, cluster_map):
    if article_slug not in cluster_map:
        return []
    
    cluster = cluster_map[article_slug]
    rules = config['linking_rules']
    targets = []
    
    # Same cluster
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

def find_partial_match(content, keywords):
    """Find partial keyword matches in content"""
    content_lower = content.lower()
    matches = []
    
    for keyword in keywords:
        keyword_lower = keyword.lower()
        # Try exact match first
        if keyword_lower in content_lower:
            # Find all occurrences
            pattern = re.escape(keyword)
            for match in re.finditer(pattern, content, re.IGNORECASE):
                matches.append((match.start(), match.end(), keyword))
        else:
            # Try partial match (word boundaries)
            words = keyword_lower.split()
            if len(words) > 1:
                # Try first 2-3 words
                partial = ' '.join(words[:2])
                if partial in content_lower:
                    pattern = re.escape(partial)
                    for match in re.finditer(pattern, content, re.IGNORECASE):
                        matches.append((match.start(), match.end(), partial))
    
    return matches

def add_links_enhanced(content, targets, config, used_anchors):
    """Enhanced link addition with flexible matching"""
    links_added = 0
    new_content = content
    
    for target in targets:
        if links_added >= config['linking_rules']['max_links_per_article']:
            break
        
        # Try exact anchor matches first
        linked = False
        for anchor in target['anchors']:
            if anchor.lower() in used_anchors:
                continue
            
            # Check if already linked
            if f'/blog/{target["slug"]}/' in new_content:
                pattern = rf'<a[^>]*>{re.escape(anchor)}</a>'
                if re.search(pattern, new_content, re.IGNORECASE):
                    continue
            
            # Exact match
            pattern = r'\b' + re.escape(anchor) + r'\b'
            matches = list(re.finditer(pattern, new_content, re.IGNORECASE))
            
            for match in matches:
                start = match.start()
                before = new_content[:start]
                
                # Check if inside existing link
                last_link_start = before.rfind('<a ')
                last_link_end = before.rfind('</a>')
                
                if last_link_start <= last_link_end:
                    original_text = match.group(0)
                    link = f'<a href="/blog/{target["slug"]}/" class="text-primary hover:underline font-semibold">{original_text}</a>'
                    new_content = new_content[:start] + link + new_content[match.end():]
                    used_anchors.add(anchor.lower())
                    links_added += 1
                    linked = True
                    break
            
            if linked:
                break
        
        # If no exact match, try partial match
        if not linked and links_added < config['linking_rules']['min_links_per_article']:
            # Extract keywords from anchors
            all_keywords = []
            for anchor in target['anchors']:
                all_keywords.extend(anchor.split())
            
            # Find partial matches
            partial_matches = find_partial_match(new_content, all_keywords)
            
            for start, end, matched_text in partial_matches:
                if links_added >= config['linking_rules']['max_links_per_article']:
                    break
                
                before = new_content[:start]
                last_link_start = before.rfind('<a ')
                last_link_end = before.rfind('</a>')
                
                if last_link_start <= last_link_end:
                    original_text = new_content[start:end]
                    link = f'<a href="/blog/{target["slug"]}/" class="text-primary hover:underline font-semibold">{original_text}</a>'
                    new_content = new_content[:start] + link + new_content[end:]
                    used_anchors.add(matched_text.lower())
                    links_added += 1
                    break
    
    return new_content, links_added

def main():
    print("🔗 Enhanced Internal Linking System - Second Pass")
    print("=" * 60)
    
    config = load_config()
    cluster_map = build_cluster_map(config)
    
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
    
    total_links = 0
    updates = []
    
    for slug, article_data in articles.items():
        # Count existing links
        existing_links = len(re.findall(r'href="/blog/[^"]+/"', article_data['content']))
        min_required = config['linking_rules']['min_links_per_article']
        
        if existing_links >= min_required:
            continue
        
        print(f"\n  Processing: {slug[:50]}... (has {existing_links} links, needs {min_required})")
        
        targets = get_link_targets(slug, config, cluster_map)
        if not targets:
            continue
        
        # Get used anchors from existing links
        used_anchors = set()
        existing_link_pattern = r'<a[^>]*>([^<]+)</a>'
        for match in re.finditer(existing_link_pattern, article_data['content']):
            used_anchors.add(match.group(1).lower())
        
        new_content, links_added = add_links_enhanced(
            article_data['content'],
            targets,
            config,
            used_anchors
        )
        
        if links_added > 0:
            old_full = article_data['full_match']
            new_full = old_full.replace(article_data['content'], new_content)
            file_content = file_content.replace(old_full, new_full, 1)
            
            total_links += links_added
            print(f"    ✅ Added {links_added} more links (total: {existing_links + links_added})")
    
    if total_links > 0:
        print(f"\n💾 Writing file...")
        with open(ARTICLES_FILE, 'w', encoding='utf-8') as f:
            f.write(file_content)
    
    print(f"\n✅ Complete!")
    print(f"📊 Additional links added: {total_links}")
    print("=" * 60)

if __name__ == '__main__':
    main()







