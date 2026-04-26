import re
import shutil
from pathlib import Path

# Paths
root_dir = Path("/Users/apple/Desktop/DAR NEO")
index_file = root_dir / "index.html"
backup_file = root_dir / "index.html.backup.premium"

design_dir = Path("/Users/apple/Downloads/stitch_remix_of_darneo_premium_landing_page_redesign/darneo_premium_landing_page_redesign_1")
design_file = design_dir / "code.html"

# 1. We already have the backup. We will read from it to avoid double-merging.
# If backup exists, use it as the source of truth for the old content.
print("Using existing index.html.backup.premium")

# 2. Read contents
index_content = backup_file.read_text(encoding="utf-8")
design_content = design_file.read_text(encoding="utf-8")

# Extract new parts
new_style_match = re.search(r'(<style data-purpose="custom-styling">.*?</style>)', design_content, re.DOTALL)
new_style = new_style_match.group(1) if new_style_match else ""

# Extract new tailwind config colors and fonts
new_colors_match = re.search(r'colors:\s*\{([^}]*)\}', design_content, re.DOTALL)
new_colors = new_colors_match.group(1).strip() if new_colors_match else ""

new_fonts_match = re.search(r'fontFamily:\s*\{([^}]*)\}', design_content, re.DOTALL)
new_fonts = new_fonts_match.group(1).strip() if new_fonts_match else ""

# Extract new body tag and content
new_body_match = re.search(r'(<body[^>]*>)(.*?)(</body>)', design_content, re.DOTALL)
new_body_tag = new_body_match.group(1)
new_body_content = new_body_match.group(2)

# Update links in new_body_content
replacements = [
    (r'<a[^>]*href="#"[^>]*>Accueil</a>', lambda m: m.group(0).replace('href="#"', 'href="index.html"')),
    (r'<a[^>]*href="#"[^>]*>À Propos</a>', lambda m: m.group(0).replace('href="#"', 'href="a-propos.html"')),
    (r'<a[^>]*href="#"[^>]*>Domotique</a>', lambda m: m.group(0).replace('href="#"', 'href="domotique.html"')),
    (r'<a[^>]*href="#"[^>]*>Réalisations</a>', lambda m: m.group(0).replace('href="#"', 'href="realisations.html"')),
    (r'href="#contact"', 'href="devis.html"'),
    (r'href="#"', 'href="javascript:void(0)"') # fallback for other # links
]
for pat, rep in replacements:
    new_body_content = re.sub(pat, rep, new_body_content)

# Extract old parts from index
# Find end-of-body scripts
old_scripts_match = re.search(r'(<script[^>]*>.*?</script>\s*)+</body>', index_content, re.DOTALL)
if old_scripts_match:
    old_scripts = old_scripts_match.group(0).replace("</body>", "").strip()
else:
    old_scripts = ""

# Split head and tail
head_content_match = re.search(r'(.*?)(<body[^>]*>)', index_content, re.DOTALL)
if not head_content_match:
    raise ValueError("Could not find <body in old index.html")
head_content = head_content_match.group(1)

tail_content_match = re.search(r'</body>(.*)', index_content, re.DOTALL)
tail_content = tail_content_match.group(1)

# Inject Tailwind config into head
def inject_tailwind(match):
    original_theme = match.group(0)
    
    # inject colors
    if new_colors:
        original_theme = re.sub(
            r'colors:\s*\{',
            f'colors: {{\n{new_colors},',
            original_theme,
            count=1
        )
    # inject fonts
    if new_fonts:
        original_theme = re.sub(
            r'fontFamily:\s*\{',
            f'fontFamily: {{\n{new_fonts},',
            original_theme,
            count=1
        )
    return original_theme

head_content = re.sub(r'theme:\s*\{.*?extend:\s*\{', inject_tailwind, head_content, flags=re.DOTALL)

# Inject style into head
head_content = head_content.replace('</head>', f'{new_style}\n</head>')

# Reassemble
final_content = (
    head_content +
    new_body_tag + "\n" +
    new_body_content + "\n\n" +
    "<!-- Preserved End Scripts -->\n" +
    old_scripts + "\n" +
    "</body>" +
    tail_content
)

# Write out
index_file.write_text(final_content, encoding="utf-8")
print("Successfully merged new design into index.html")
