#!/usr/bin/env python3
"""
Advanced Internal Linking System for DARNÉO Blog
SEO Engineer & Content Architect Tool

This script automatically applies internal links to blog articles based on:
- Content clustering (SEO silos)
- Semantic relevance
- Anchor text optimization
- Natural placement within content

Usage: python3 apply-interlinking.py
"""

import json
import re
import random
from typing import Dict, List, Tuple, Set
from collections import defaultdict

# Configuration
ARTICLES_FILE = 'articles-data.js'
CONFIG_FILE = 'interlinking-config.json'
OUTPUT_FILE = 'articles-data.js'

class InterlinkingEngine:
    """Advanced interlinking engine with SEO optimization"""
    
    def __init__(self):
        self.config = self._load_config()
        self.articles = {}
        self.article_clusters = {}
        self.used_anchors = defaultdict(set)  # Track used anchors per article
        self.link_counts = defaultdict(int)  # Track link counts per article
        
    def _load_config(self) -> Dict:
        """Load interlinking configuration"""
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _load_articles(self) -> Dict:
        """Load articles from JavaScript file"""
        with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract articles object using regex
        # Find the articles object definition
        articles_match = re.search(r'const articles = \{([\s\S]*)\};', content)
        if not articles_match:
            raise ValueError("Could not find articles object in file")
        
        # Parse each article
        articles_content = articles_match.group(1)
        
        # Find all article definitions
        article_pattern = r"'([^']+)':\s*\{([\s\S]*?)(?=\s*'[^']+':\s*\{|\s*\})"
        articles = {}
        
        for match in re.finditer(article_pattern, articles_content):
            slug = match.group(1)
            article_content = match.group(2)
            
            # Extract category, title, date, and content
            category_match = re.search(r"category:\s*'([^']+)'", article_content)
            title_match = re.search(r"title:\s*'([^']+)'", article_content)
            date_match = re.search(r"date:\s*'([^']+)'", article_content)
            content_match = re.search(r"content:\s*`([\s\S]*?)`", article_content)
            
            if category_match and title_match and date_match and content_match:
                articles[slug] = {
                    'category': category_match.group(1),
                    'title': title_match.group(1),
                    'date': date_match.group(1),
                    'content': content_match.group(1)
                }
        
        return articles
    
    def _assign_clusters(self):
        """Assign articles to clusters based on configuration"""
        for cluster_name, cluster_data in self.config['clusters'].items():
            for article_slug in cluster_data['articles']:
                if article_slug in self.articles:
                    self.article_clusters[article_slug] = cluster_name
    
    def _find_link_opportunities(self, article_slug: str, content: str) -> List[Tuple[int, str, str]]:
        """
        Find natural link placement opportunities in content
        Returns: List of (position, target_article, anchor_text)
        """
        opportunities = []
        content_lower = content.lower()
        
        # Get cluster for this article
        article_cluster = self.article_clusters.get(article_slug)
        if not article_cluster:
            return opportunities
        
        # Get same cluster articles
        same_cluster_articles = self.config['clusters'][article_cluster]['articles']
        same_cluster_articles = [a for a in same_cluster_articles if a != article_slug]
        
        # Get cross-cluster articles
        cross_clusters = self.config['cross_cluster_links'].get(article_cluster, [])
        cross_cluster_articles = []
        for cluster in cross_clusters:
            cross_cluster_articles.extend(self.config['clusters'][cluster]['articles'])
        
        # Get pillar article
        pillar_article = self.config['clusters'][article_cluster]['pillar_article']
        
        # Find keywords in content and suggest links
        all_targets = []
        
        # Same cluster links (priority)
        for target in same_cluster_articles[:3]:
            if target in self.articles:
                all_targets.append((target, 'same_cluster'))
        
        # Cross cluster links
        for target in cross_cluster_articles[:2]:
            if target in self.articles and target not in [t[0] for t in all_targets]:
                all_targets.append((target, 'cross_cluster'))
        
        # Pillar link
        if pillar_article != article_slug and pillar_article in self.articles:
            all_targets.append((pillar_article, 'pillar'))
        
        # Find natural insertion points
        for target_slug, link_type in all_targets:
            target_article = self.articles[target_slug]
            anchor_variations = self.config['anchor_text_variations'].get(target_slug, [target_article['title']])
            
            # Try to find keyword matches in content
            for anchor in anchor_variations:
                anchor_lower = anchor.lower()
                if anchor_lower in content_lower:
                    # Find all occurrences
                    pattern = re.escape(anchor)
                    for match in re.finditer(pattern, content, re.IGNORECASE):
                        # Check if already linked
                        start = match.start()
                        end = match.end()
                        
                        # Check if within existing link
                        before_text = content[:start]
                        if '<a href=' not in before_text[-200:] or '</a>' in before_text[-200:]:
                            # Check if not already a link
                            if not re.search(r'<a[^>]*>.*?' + re.escape(anchor) + r'.*?</a>', content, re.IGNORECASE):
                                opportunities.append((start, target_slug, anchor))
                                break
        
        return opportunities
    
    def _insert_link(self, content: str, position: int, target_slug: str, anchor_text: str) -> str:
        """Insert a link at the specified position"""
        # Find the word boundaries for the anchor text
        before = content[:position]
        after = content[position:]
        
        # Find the exact match (case-insensitive)
        pattern = re.escape(anchor_text)
        match = re.search(pattern, after, re.IGNORECASE)
        if not match:
            return content
        
        start_offset = match.start()
        end_offset = match.end()
        
        # Extract the matched text (preserve original case)
        matched_text = after[start_offset:end_offset]
        
        # Create link
        link = f'<a href="/blog/{target_slug}/" class="text-primary hover:underline font-semibold">{matched_text}</a>'
        
        # Insert link
        new_content = before + after[:start_offset] + link + after[end_offset:]
        
        return new_content
    
    def _insert_contextual_links(self, article_slug: str, content: str) -> str:
        """
        Insert contextual links naturally in content
        Strategy:
        1. Introduction: 1 link if relevant
        2. Body sections: 2-3 links in H2/H3 sections
        3. Conclusion: 1 link
        """
        rules = self.config['linking_rules']
        min_links = rules['min_links_per_article']
        max_links = rules['max_links_per_article']
        
        # Reset tracking for this article
        self.used_anchors[article_slug] = set()
        self.link_counts[article_slug] = 0
        
        # Find all opportunities
        opportunities = self._find_link_opportunities(article_slug, content)
        
        # Filter opportunities based on rules
        filtered_opportunities = []
        same_cluster_count = 0
        cross_cluster_count = 0
        pillar_linked = False
        
        article_cluster = self.article_clusters.get(article_slug)
        
        for pos, target_slug, anchor in opportunities:
            if self.link_counts[article_slug] >= max_links:
                break
            
            # Check if anchor already used
            if anchor.lower() in self.used_anchors[article_slug]:
                continue
            
            # Check cluster rules
            target_cluster = self.article_clusters.get(target_slug)
            if target_cluster == article_cluster:
                if same_cluster_count >= rules['max_same_cluster']:
                    continue
                same_cluster_count += 1
            else:
                if cross_cluster_count >= rules['max_cross_cluster']:
                    continue
                cross_cluster_count += 1
            
            # Check pillar requirement
            if target_slug == self.config['clusters'][article_cluster]['pillar_article']:
                pillar_linked = True
            
            filtered_opportunities.append((pos, target_slug, anchor))
            self.used_anchors[article_slug].add(anchor.lower())
            self.link_counts[article_slug] += 1
        
        # Ensure minimum links
        if self.link_counts[article_slug] < min_links:
            # Add more links from same cluster
            same_cluster_articles = self.config['clusters'][article_cluster]['articles']
            for target_slug in same_cluster_articles:
                if target_slug == article_slug or self.link_counts[article_slug] >= max_links:
                    continue
                
                if target_slug not in [t[1] for t in filtered_opportunities]:
                    target_article = self.articles[target_slug]
                    anchor_variations = self.config['anchor_text_variations'].get(
                        target_slug, 
                        [target_article['title']]
                    )
                    
                    # Find a good insertion point (in introduction or first H2)
                    intro_match = re.search(r'<p[^>]*class="text-lg[^"]*"[^>]*>([^<]+)', content)
                    if intro_match:
                        intro_text = intro_match.group(1)
                        for anchor in anchor_variations:
                            if anchor.lower() in intro_text.lower():
                                # Insert in introduction
                                pos = intro_match.start(1) + intro_text.lower().find(anchor.lower())
                                if anchor.lower() not in self.used_anchors[article_slug]:
                                    filtered_opportunities.append((pos, target_slug, anchor))
                                    self.used_anchors[article_slug].add(anchor.lower())
                                    self.link_counts[article_slug] += 1
                                    break
        
        # Ensure pillar link
        if rules['pillar_link_required'] and not pillar_linked:
            pillar_article = self.config['clusters'][article_cluster]['pillar_article']
            if pillar_article != article_slug and pillar_article in self.articles:
                pillar_title = self.articles[pillar_article]['title']
                # Try to insert in conclusion or summary
                summary_match = re.search(r'<h2[^>]*>Résumé[^<]*</h2>', content, re.IGNORECASE)
                if summary_match:
                    # Insert after summary heading
                    pos = summary_match.end()
                    filtered_opportunities.append((pos, pillar_article, pillar_title))
                    self.used_anchors[article_slug].add(pillar_title.lower())
                    self.link_counts[article_slug] += 1
        
        # Sort by position (reverse to insert from end to start)
        filtered_opportunities.sort(key=lambda x: x[0], reverse=True)
        
        # Apply links
        new_content = content
        for pos, target_slug, anchor in filtered_opportunities:
            new_content = self._insert_link(new_content, pos, target_slug, anchor)
        
        return new_content
    
    def process_all_articles(self):
        """Process all articles and apply interlinking"""
        print("📚 Loading articles...")
        self.articles = self._load_articles()
        print(f"✅ Loaded {len(self.articles)} articles")
        
        print("🔗 Assigning clusters...")
        self._assign_clusters()
        print(f"✅ Assigned {len(self.article_clusters)} articles to clusters")
        
        print("🔍 Applying internal links...")
        updated_articles = {}
        
        for slug, article_data in self.articles.items():
            print(f"  Processing: {slug}")
            original_content = article_data['content']
            updated_content = self._insert_contextual_links(slug, original_content)
            article_data['content'] = updated_content
            updated_articles[slug] = article_data
            
            links_added = self.link_counts[slug]
            print(f"    ✅ Added {links_added} internal links")
        
        # Write updated articles back to file
        self._write_articles(updated_articles)
        print("\n✅ Interlinking complete!")
        print(f"📊 Total links added: {sum(self.link_counts.values())}")
    
    def _write_articles(self, articles: Dict):
        """Write articles back to JavaScript file"""
        with open(ARTICLES_FILE, 'r', encoding='utf-8') as f:
            original_content = f.read()
        
        # Replace each article's content
        for slug, article_data in articles.items():
            # Find the article in the file
            pattern = rf"'{re.escape(slug)}':\s*\{{([\s\S]*?)content:\s*`([\s\S]*?)`"
            
            def replace_content(match):
                before_content = match.group(1)
                old_content = match.group(2)
                new_content = article_data['content']
                return f"'{slug}': {{{before_content}content: `{new_content}`"
            
            original_content = re.sub(pattern, replace_content, original_content)
        
        # Write back
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            f.write(original_content)

if __name__ == '__main__':
    engine = InterlinkingEngine()
    engine.process_all_articles()







