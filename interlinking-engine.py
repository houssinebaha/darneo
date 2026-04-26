#!/usr/bin/env python3
"""
Advanced Internal Linking Engine for DARNÉO Blog
SEO-optimized interlinking system with content clustering
"""

import json
import re
from typing import Dict, List, Set

CONFIG_FILE = 'interlinking-config.json'
ARTICLES_FILE = 'articles-data.js'

class InterlinkingEngine:
    def __init__(self):
        self.config = json.load(open(CONFIG_FILE, 'r', encoding='utf-8'))
        self.article_clusters = self._build_cluster_map()
        
    def _build_cluster_map(self) -> Dict[str, str]:
        """Map article slugs to their clusters"""
        cluster_map = {}
        for cluster_name, cluster_data in self.config['clusters'].items():
            for article_slug in cluster_data['articles']:
                cluster_map[article_slug] = cluster_name
        return cluster_map
    
    def get_link_targets(self, article_slug: str) -> List[Dict]:
        """Get target articles for linking based on SEO rules"""
        if article_slug not in self.article_clusters:
            return []
        
        cluster = self.article_clusters[article_slug]
        rules = self.config['linking_rules']
        targets = []
        
        # Same cluster articles
        same_cluster = [a for a in self.config['clusters'][cluster]['articles'] 
                       if a != article_slug]
        for target in same_cluster[:rules['max_same_cluster']]:
            anchors = self.config['anchor_text_variations'].get(target, [])
            if anchors:
                targets.append({
                    'slug': target,
                    'anchors': anchors,
                    'type': 'same_cluster'
                })
        
        # Cross cluster articles
        cross_clusters = self.config['cross_cluster_links'].get(cluster, [])
        cross_count = 0
        for cross_cluster in cross_clusters:
            if cross_count >= rules['max_cross_cluster']:
                break
            for target in self.config['clusters'][cross_cluster]['articles']:
                if target != article_slug and target not in [t['slug'] for t in targets]:
                    anchors = self.config['anchor_text_variations'].get(target, [])
                    if anchors:
                        targets.append({
                            'slug': target,
                            'anchors': anchors,
                            'type': 'cross_cluster'
                        })
                        cross_count += 1
                        break
        
        # Pillar article
        pillar = self.config['clusters'][cluster]['pillar_article']
        if pillar != article_slug and pillar not in [t['slug'] for t in targets]:
            anchors = self.config['anchor_text_variations'].get(pillar, [])
            if anchors:
                targets.append({
                    'slug': pillar,
                    'anchors': anchors,
                    'type': 'pillar'
                })
        
        return targets[:rules['max_links_per_article']]
    
    def find_and_link(self, content: str, targets: List[Dict], used_anchors: Set[str]) -> tuple:
        """Find anchor text occurrences and create links"""
        links_added = 0
        new_content = content
        
        for target in targets:
            if links_added >= self.config['linking_rules']['max_links_per_article']:
                break
            
            for anchor in target['anchors']:
                if anchor.lower() in used_anchors:
                    continue
                
                # Check if already linked
                if f'/blog/{target["slug"]}/' in new_content:
                    # Check if this specific anchor is linked
                    pattern = rf'<a[^>]*>{re.escape(anchor)}</a>'
                    if re.search(pattern, new_content, re.IGNORECASE):
                        continue
                
                # Find anchor text (whole word, case-insensitive)
                pattern = r'\b' + re.escape(anchor) + r'\b'
                match = re.search(pattern, new_content, re.IGNORECASE)
                
                if match:
                    # Check if not already in a link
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
        
        return new_content, links_added
    
    def process_file(self):
        """Process the entire articles file"""
        print("🔗 Advanced Internal Linking System")
        print("=" * 60)
        
        # Read file
        with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find all articles
        article_pattern = r"'([^']+)':\s*\{[^}]*?content:\s*`([\s\S]*?)`"
        articles = {}
        
        for match in re.finditer(article_pattern, content):
            slug = match.group(1)
            article_content = match.group(2)
            articles[slug] = {
                'content': article_content,
                'start': match.start(2),
                'end': match.end(2)
            }
        
        print(f"\n📚 Found {len(articles)} articles")
        
        # Process each article
        total_links = 0
        updates = []
        
        for slug, article_data in articles.items():
            print(f"\n  Processing: {slug}")
            
            targets = self.get_link_targets(slug)
            if not targets:
                print(f"    ⚠️  No targets found")
                continue
            
            used_anchors = set()
            new_content, links_added = self.find_and_link(
                article_data['content'], 
                targets, 
                used_anchors
            )
            
            if links_added > 0:
                updates.append({
                    'slug': slug,
                    'old_content': article_data['content'],
                    'new_content': new_content,
                    'start': article_data['start'],
                    'end': article_data['end']
                })
                total_links += links_added
                print(f"    ✅ Added {links_added} links")
            else:
                print(f"    ⚠️  No links added")
        
        # Apply updates (in reverse to maintain positions)
        for update in reversed(updates):
            content = content[:update['start']] + update['new_content'] + content[update['end']:]
        
        # Write file
        with open(ARTICLES_FILE, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n✅ Complete! Total links added: {total_links}")
        print("=" * 60)

if __name__ == '__main__':
    engine = InterlinkingEngine()
    engine.process_file()







