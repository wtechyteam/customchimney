import os
import re

FILES = [
    "about.html",
    "contact.html",
    "gallery.html",
    "architectural-roofing-service.html",
    "slate-roofing-service.html",
    "chimney-cap-service.html",
    "wood-roofing-service.html",
    "tile-roofing-service.html",
    "metal-roofing-service.html"
]

def fix_file(filepath):
    print(f"Processing {filepath}...")
    with open(filepath, 'r') as f:
        content = f.read()

    # 1. Remove artifacts
    # Look for the sequence: </nav> followed by optional whitespace, then </div><!--/.container-fluid -->, then optional whitespace, then </nav>
    # My previous script inserted the new navbar which ends with </nav>.
    # The artifacts are likely immediately following it.
    
    # Pattern to match:
    # </nav>
    # ... whitespace ...
    # </div><!--/.container-fluid -->
    # ... whitespace ...
    # </nav>
    
    # Actually, let's just look for the specific artifact string and remove it if it follows the new navbar.
    # The new navbar ends with:
    # </div>
    #         </div>
    #     </nav>
    
    # The artifact in chimney-cap-service.html was:
    # 237→    </nav>
    # 238→        </div><!--/.container-fluid -->
    # 239→      </nav> 
    
    artifact_pattern = r'(</nav>)\s*</div><!--/\.container-fluid -->\s*</nav>'
    
    if re.search(artifact_pattern, content):
        content = re.sub(artifact_pattern, r'\1', content)
        print("  Artifacts removed.")
    else:
        # Try looser pattern
        artifact_pattern_2 = r'</div><!--/\.container-fluid -->\s*</nav>'
        if re.search(artifact_pattern_2, content):
             content = re.sub(artifact_pattern_2, '', content)
             print("  Artifacts (type 2) removed.")

    # 2. Fix Hero Margin
    # Find <header id="head" class="secondary"> and add style="margin-top: 80px;"
    # Or if it already has style, append it.
    
    # Pattern: <header id="head" class="secondary">
    # Note: It might have other attributes.
    
    header_pattern = r'(<header[^>]*id="head"[^>]*class="[^"]*secondary[^"]*"[^>]*)>'
    
    def add_margin(match):
        tag = match.group(1)
        if 'style="' in tag:
            # Append to existing style
            return tag.replace('style="', 'style="margin-top: 80px; ') + '>'
        else:
            # Add style attribute
            return tag + ' style="margin-top: 80px;">'

    if 'id="head"' in content and 'secondary' in content:
        new_content = re.sub(header_pattern, add_margin, content)
        if new_content != content:
            content = new_content
            print("  Hero margin added.")
        else:
            print("  Hero found but not modified (regex mismatch?).")
            
    # 3. Special handling for gallery.html
    if "gallery.html" in filepath:
        # It doesn't have <header id="head">.
        # It has <section ... class="mbr-gallery ...">
        # Or <div class="mbr-table-cell">
        # Let's look for the first content element after navbar.
        # The navbar ends.
        # Then <div class="mbr-table-cell"> starts.
        # We can add padding-top to body?
        # Or add margin-top to .mbr-table-cell?
        
        # Let's add padding-top: 80px to body in gallery.html only?
        # Or find the first section and add margin.
        
        # In gallery.html:
        # <div class="mbr-table-cell">
        #    <div class="container">
        #       <h1 ...>Image Gallery</h1>
        
        # If I add margin-top: 80px to .mbr-table-cell, it might work.
        if '<div class="mbr-table-cell">' in content:
            content = content.replace('<div class="mbr-table-cell">', '<div class="mbr-table-cell" style="padding-top: 80px;">')
            print("  Gallery padding added.")
            
    with open(filepath, 'w') as f:
        f.write(content)

if __name__ == "__main__":
    for f in FILES:
        if os.path.exists(f):
            fix_file(f)
        else:
            print(f"File {f} not found.")
