import os
import re

# List of files to standardize to Bootstrap 3
files_to_process = [
    "about.html",
    "contact.html",
    "architectural-roofing-service.html",
    "chimney-cap-service.html",
    "metal-roofing-service.html",
    "slate-roofing-service.html",
    "tile-roofing-service.html",
    "wood-roofing-service.html"
]

# The standard BS3 script block (from index.html)
bs3_scripts = """    <!-- Core Scripts (Standardized) -->
    <script src="js/jquery-1.11.3.min.js"></script>
    <script src="js/bootstrap.js"></script>
    <script src="assets/js/headroom.min.js"></script>
    <script src="assets/js/jQuery.headroom.min.js"></script>
    <script src="assets/js/template.js"></script>
</body>"""

# Regex to find existing script blocks at the end of body
# We look for the block starting with jQuery/Bootstrap CDNs or locals and ending with </body>
# This is a bit risky with regex, so we'll look for specific script tags to replace.

def process_file(file_path):
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} (not found)")
        return

    with open(file_path, 'r') as f:
        content = f.read()

    # Check if file has BS5 or other CDNs
    has_bs5 = "bootstrap.bundle.min.js" in content or "bootstrap@5" in content
    has_jquery_cdn = "code.jquery.com" in content
    
    if not (has_bs5 or has_jquery_cdn):
        print(f"Skipping {file_path} (already seems standardized or different structure)")
        # We might still want to enforce local scripts if they are using different versions
        # But let's be careful.
        # Check if it uses local js/bootstrap.js
        if "js/bootstrap.js" in content and "js/jquery-1.11.3.min.js" in content:
             return 

    print(f"Updating {file_path}...")

    # Remove existing script tags for jQuery and Bootstrap (various patterns)
    # Pattern 1: CDN jQuery
    content = re.sub(r'<script src="https://code\.jquery\.com/jquery-[^"]+"></script>\s*', '', content)
    # Pattern 2: CDN Bootstrap 5
    content = re.sub(r'<script src="https://cdn\.jsdelivr\.net/npm/bootstrap@5[^"]+"></script>\s*', '', content)
    # Pattern 3: CDN Bootstrap 3/4
    content = re.sub(r'<script src="https://netdna\.bootstrapcdn\.com/bootstrap/[^"]+"></script>\s*', '', content)
    # Pattern 4: Local mismatched scripts if any (e.g. assets/bootstrap/js/bootstrap.min.js if we want to replace it)
    # content = re.sub(r'<script src="assets/bootstrap/js/bootstrap\.min\.js"></script>\s*', '', content)

    # Remove the old template/headroom scripts if they are scattered, so we can inject them cleanly as a block
    content = re.sub(r'<script src="assets/js/headroom\.min\.js"></script>\s*', '', content)
    content = re.sub(r'<script src="assets/js/jQuery\.headroom\.min\.js"></script>\s*', '', content)
    content = re.sub(r'<script src="assets/js/template\.js"></script>\s*', '', content)
    
    # Remove local jquery/bootstrap if they exist (to avoid duplicates when we append the block)
    content = re.sub(r'<script src="js/jquery-1\.11\.3\.min\.js"></script>\s*', '', content)
    content = re.sub(r'<script src="js/bootstrap\.js"></script>\s*', '', content)

    # Now append the standard block before </body>
    if "</body>" in content:
        content = content.replace("</body>", bs3_scripts)
    else:
        content += bs3_scripts

    with open(file_path, 'w') as f:
        f.write(content)

if __name__ == "__main__":
    for file_name in files_to_process:
        process_file(os.path.abspath(file_name))
