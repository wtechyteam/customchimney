import os
import re

# The new navbar HTML template (Bootstrap 3 based)
# Note: No 'active' class set initially. We will set it dynamically.
NAVBAR_TEMPLATE = """    <!-- Navbar -->
    <nav class="navbar navbar-custom navbar-fixed-top">
        <div class="container">
            <div class="navbar-header">
                <button type="button" class="navbar-toggle collapsed" data-toggle="collapse" data-target="#navbar-collapse">
                    <span class="sr-only">Toggle navigation</span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                </button>
                <a class="navbar-brand" href="index.html">
                    <img src="assets/images/ra-logo.png" alt="Custom Chimney Caps">
                </a>
            </div>
            <div class="collapse navbar-collapse" id="navbar-collapse">
                <ul class="nav navbar-nav navbar-right">
                    <li{home_active}><a href="index.html">Home</a></li>
                    <li{about_active}><a href="about.html">About</a></li>
                    <li class="dropdown{services_active}">
                        <a href="#" class="dropdown-toggle" data-toggle="dropdown">Services <b class="caret"></b></a>
                        <ul class="dropdown-menu">
                            <li><a href="architectural-roofing-service.html">Architectural Roofing</a></li>
                            <li><a href="slate-roofing-service.html">Slate Roofing</a></li>
                            <li><a href="chimney-cap-service.html">Chimney Caps</a></li>
                            <li><a href="wood-roofing-service.html">Wood Roofing</a></li>
                            <li><a href="tile-roofing-service.html">Tile Roofing</a></li>
                            <li><a href="metal-roofing-service.html">Metal Roofing</a></li>
                        </ul>
                    </li>
                    <li{gallery_active}><a href="gallery.html">Gallery</a></li>
                    <li{contact_active}><a href="contact.html">Contact</a></li>
                </ul>
            </div>
        </div>
    </nav>"""

# CSS to inject/replace
BS3_LINK = '<link rel="stylesheet" href="assets/css/bootstrap.min.css">'
REDESIGN_LINK = '<link rel="stylesheet" href="assets/css/redesign.css">'
FONT_AWESOME_LINK = '<link rel="stylesheet" href="assets/css/font-awesome.min.css">'
FONT_AWESOME_CDN = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.6.3/css/font-awesome.min.css">'

# List of files to update (excluding index.html since it's the source of truth)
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

def update_file(filepath):
    print(f"Processing {filepath}...")
    with open(filepath, 'r') as f:
        content = f.read()

    # Determine active page
    filename = os.path.basename(filepath)
    home_active = ' class="active"' if filename == 'index.html' else ''
    about_active = ' class="active"' if filename == 'about.html' else ''
    contact_active = ' class="active"' if filename == 'contact.html' else ''
    gallery_active = ' class="active"' if 'gallery' in filename else ''
    
    services_pages = [
        "architectural-roofing-service.html",
        "slate-roofing-service.html",
        "chimney-cap-service.html",
        "wood-roofing-service.html",
        "tile-roofing-service.html",
        "metal-roofing-service.html"
    ]
    services_active = ' active' if filename in services_pages else ''

    # Generate navbar for this page
    new_navbar = NAVBAR_TEMPLATE.format(
        home_active=home_active,
        about_active=about_active,
        contact_active=contact_active,
        gallery_active=gallery_active,
        services_active=services_active
    )

    # Replace Navbar
    # Regex to find the main navbar. It usually has 'navbar' class.
    # Be careful not to match breadcrumb navs.
    # We look for <nav ... class="...navbar..." ...> ... </nav>
    # Note: re.DOTALL is needed to match across lines.
    # We use a non-greedy match .*?
    
    pattern = r'<nav[^>]*class=["\'][^"\']*navbar[^"\']*["\'][^>]*>.*?</nav>'
    match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
    
    if match:
        content = content[:match.start()] + new_navbar + content[match.end():]
        print("  Navbar updated.")
    else:
        print("  WARNING: No navbar found to replace!")

    # Update CSS in HEAD
    # 1. Remove BS5 CDN links
    content = re.sub(r'<link[^>]*href=["\'][^"\']*bootstrap[^"\']*5\.3\.3[^"\']*["\'][^>]*>', '', content)
    
    # 2. Remove FontAwesome 6 links (if we want to revert to 4 for consistency, or just keep them? 
    #    Let's remove them and inject standard ones to be safe, or just leave them if they don't conflict.
    #    The navbar uses 'fa fa-home' etc which work in both usually, but 'fa-facebook-square' might differ.
    #    Let's standardize to the ones in index.html.
    content = re.sub(r'<link[^>]*href=["\'][^"\']*font-awesome[^"\']*6\.5\.1[^"\']*["\'][^>]*>', '', content)

    # 3. Inject standard CSS links before </head>
    #    Check if they exist first.
    
    head_end_idx = content.lower().find('</head>')
    if head_end_idx != -1:
        # Construct the CSS block
        css_block = ""
        if 'assets/css/bootstrap.min.css' not in content:
            css_block += f'\n    {BS3_LINK}'
        if 'font-awesome.min.css' not in content:
            css_block += f'\n    {FONT_AWESOME_LINK}'
            css_block += f'\n    {FONT_AWESOME_CDN}'
        if 'assets/css/redesign.css' not in content:
            css_block += f'\n    {REDESIGN_LINK}'
            
        content = content[:head_end_idx] + css_block + "\n" + content[head_end_idx:]
        print("  CSS links injected.")
    
    # Update Body content classes for compatibility (BS5 -> BS3)
    # img-fluid -> img-responsive
    content = content.replace('img-fluid', 'img-responsive')
    # rounded -> img-rounded
    content = content.replace('class="img-fluid rounded"', 'class="img-responsive img-rounded"') # Specific case
    content = content.replace('class="rounded"', 'class="img-rounded"')
    
    # Breadcrumbs: BS5 <nav aria-label="breadcrumb"><ol class="breadcrumb"> -> BS3 <ol class="breadcrumb">
    # Actually BS3 breadcrumb is just <ol class="breadcrumb"> usually inside a container.
    # The existing code has <nav aria-label="breadcrumb"><ol ...
    # We can just remove the wrapping <nav aria-label="breadcrumb"> and </nav> around it?
    # Or just leave it, browsers might ignore the outer nav.
    # But let's try to clean it up.
    content = re.sub(r'<nav aria-label="breadcrumb">\s*<ol class="breadcrumb">', '<ol class="breadcrumb">', content)
    content = content.replace('</ol></nav>', '</ol>')

    # Update Footer
    # Since we want uniformity, we should probably update the footer too.
    # But let's stick to the user's request "navbar is inconsistent".
    # However, replacing BS5 with BS3 might break the footer if it uses BS5 classes.
    # The footer in about.html seems to use simple classes, but let's check.
    # "col-md-3 widget" -> standard.
    # It seems fine.
    
    with open(filepath, 'w') as f:
        f.write(content)

if __name__ == "__main__":
    for f in FILES:
        if os.path.exists(f):
            update_file(f)
        else:
            print(f"File {f} not found.")
