#!/usr/bin/env python3
"""
Advanced Internal Linking System for DARNÉO Blog - Version 2
Simplified and robust implementation

This script applies internal links to blog articles based on SEO clustering.
"""

import json
import re
from typing import Dict, List, Tuple

# Configuration
ARTICLES_FILE = 'articles-data.js'
CONFIG_FILE = 'interlinking-config.json'

def load_config():
    """Load interlinking configuration"""
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def find_article_content_blocks(content: str) -> List[Tuple[int, int, str]]:
    """
    Find all article content blocks in the JavaScript file
    Returns: List of (start_pos, end_pos, article_slug)
    """
    blocks = []
    # Pattern to find article definitions
    pattern = r"'([^']+)':\s*\{[^}]*?content:\s*`"
    
    for match in re.finditer(pattern, content):
        slug = match.group(1)
        start = match.end()  # Start of content
        
        # Find the closing backtick (end of content)
        # Need to handle nested backticks and escaped characters
        pos = start
        backtick_count = 0
        while pos < len(content):
            if content[pos] == '`' and (pos == 0 or content[pos-1] != '\\'):
                # Found closing backtick
                end = pos
                blocks.append((start, end, slug))
                break
            pos += 1
    
    return blocks

def get_target_articles(current_slug: str, config: Dict) -> List[Tuple[str, List[str]]]:
    """
    Get target articles for linking based on clustering rules
    Returns: List of (target_slug, anchor_texts)
    """
    targets = []
    
    # Find current article's cluster
    current_cluster = None
    for cluster_name, cluster_data in config['clusters'].items():
        if current_slug in cluster_data['articles']:
            current_cluster = cluster_name
            break
    
    if not current_cluster:
        return targets
    
    rules = config['linking_rules']
    same_cluster_count = 0
    cross_cluster_count = 0
    
    # Same cluster articles (priority)
    same_cluster_articles = config['clusters'][current_cluster]['articles']
    for target_slug in same_cluster_articles:
        if target_slug == current_slug:
            continue
        if same_cluster_count >= rules['max_same_cluster']:
            break
        
        anchor_texts = config['anchor_text_variations'].get(target_slug, [])
        if anchor_texts:
            targets.append((target_slug, anchor_texts))
            same_cluster_count += 1
    
    # Cross cluster articles
    cross_clusters = config['cross_cluster_links'].get(current_cluster, [])
    for cluster_name in cross_clusters:
        if cross_cluster_count >= rules['max_cross_cluster']:
            break
        
        cluster_articles = config['clusters'][cluster_name]['articles']
        for target_slug in cluster_articles:
            if target_slug == current_slug or target_slug in [t[0] for t in targets]:
                continue
            
            anchor_texts = config['anchor_text_variations'].get(target_slug, [])
            if anchor_texts:
                targets.append((target_slug, anchor_texts))
                cross_cluster_count += 1
                break
    
    # Pillar article (if not already included)
    pillar_article = config['clusters'][current_cluster]['pillar_article']
    if pillar_article != current_slug and pillar_article not in [t[0] for t in targets]:
        anchor_texts = config['anchor_text_variations'].get(pillar_article, [])
        if anchor_texts:
            targets.append((pillar_article, anchor_texts))
    
    return targets[:rules['max_links_per_article']]

def insert_link_in_content(content: str, anchor_text: str, target_slug: str, used_anchors: set) -> Tuple[str, bool]:
    """
    Insert a link for the anchor text in content
    Returns: (updated_content, success)
    """
    # Check if anchor already used
    if anchor_text.lower() in used_anchors:
        return content, False
    
    # Check if already linked
    if f'/blog/{target_slug}/' in content:
        # Check if this specific anchor is already linked
        pattern = rf'<a[^>]*href="/blog/{re.escape(target_slug)}/"[^>]*>{re.escape(anchor_text)}</a>'
        if re.search(pattern, content, re.IGNORECASE):
            return content, False
    
    # Find anchor text (case-insensitive, whole word)
    pattern = r'\b' + re.escape(anchor_text) + r'\b'
    matches = list(re.finditer(pattern, content, re.IGNORECASE))
    
    if not matches:
        return content, False
    
    # Use the first match that's not already inside a link
    for match in matches:
        start = match.start()
        end = match.end()
        
        # Check if already inside a link tag
        before = content[:start]
        after_link_start = before.rfind('<a ')
        after_link_end = before.rfind('</a>')
        
        if after_link_start > after_link_end:  # Inside a link
            continue
        
        # Extract original text (preserve case)
        original_text = content[start:end]
        
        # Create link
        link = f'<a href="/blog/{target_slug}/" class="text-primary hover:underline font-semibold">{original_text}</a>'
        
        # Insert link
        new_content = content[:start] + link + content[end:]
        used_anchors.add(anchor_text.lower())
        return new_content, True
    
    return content, False

def process_article_content(content: str, article_slug: str, config: Dict) -> str:
    """
    Process a single article's content and add internal links
    """
    targets = get_target_articles(article_slug, config)
    if not targets:
        return content
    
    used_anchors = set()
    links_added = 0
    rules = config['linking_rules']
    
    # Try to add links for each target
    for target_slug, anchor_texts in targets:
        if links_added >= rules['max_links_per_article']:
            break
        
        # Try each anchor text variation
        for anchor_text in anchor_texts:
            if links_added >= rules['max_links_per_article']:
                break
            
            content, success = insert_link_in_content(content, anchor_text, target_slug, used_anchors)
            if success:
                links_added += 1
                break  # Move to next target
    
    # Ensure minimum links
    if links_added < rules['min_links_per_article']:
        # Try to add more links with different anchor texts
        for target_slug, anchor_texts in targets:
            if links_added >= rules['max_links_per_article']:
                break
            
            for anchor_text in anchor_texts:
                if links_added >= rules['max_links_per_article']:
                    break
                
                if anchor_text.lower() not in used_anchors:
                    content, success = insert_link_in_content(content, anchor_text, target_slug, used_anchors)
                    if success:
                        links_added += 1
    
    return content

def main():
    """Main function to apply interlinking"""
    print("🔗 Advanced Internal Linking System for DARNÉO Blog")
    print("=" * 60)
    
    # Load configuration
    print("\n📋 Loading configuration...")
    config = load_config()
    print(f"✅ Loaded {len(config['clusters'])} clusters")
    
    # Load articles file
    print("\n📚 Loading articles file...")
    with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
        file_content = f.read()
    
    # Find all article content blocks
    print("\n🔍 Finding article content blocks...")
    blocks = find_article_content_blocks(file_content)
    print(f"✅ Found {len(blocks)} articles")
    
    # Process each article (in reverse order to maintain positions)
    print("\n🔗 Applying internal links...")
    total_links = 0
    
    for start, end, slug in reversed(blocks):
        print(f"  Processing: {slug}")
        article_content = file_content[start:end]
        
        # Process content
        updated_content = process_article_content(article_content, slug, config)
        
        # Count links added
        links_before = len(re.findall(r'<a href="/blog/[^"]+/"', article_content))
        links_after = len(re.findall(r'<a href="/blog/[^"]+/"', updated_content))
        links_added = links_after - links_before
        total_links += links_added
        
        # Replace content in file
        file_content = file_content[:start] + updated_content + file_content[end:]
        
        print(f"    ✅ Added {links_added} links")
    
    # Write updated file
    print("\n💾 Writing updated file...")
    with open(ARTICLES_FILE, 'w', encoding='utf-8') as f:
        f.write(file_content)
    
    print(f"\n✅ Interlinking complete!")
    print(f"📊 Total links added: {total_links}")
    print("\n" + "=" * 60)

if __name__ == '__main__':
    main()







