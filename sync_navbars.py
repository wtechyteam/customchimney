import os
import re

NAVBAR_TEMPLATE = """    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg navbar-custom fixed-top">
        <div class="container">
            <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbar-collapse" aria-controls="navbar-collapse" aria-expanded="false" aria-label="Toggle navigation"><span class="navbar-toggler-icon"></span></button>
            <a class="navbar-brand" href="index.html">
                <img src="https://ik.imagekit.io/b2o09strn/newest-logo.jpg" alt="Custom Chimney Caps">
            </a>
            <div class="collapse navbar-collapse" id="navbar-collapse">
                <ul class="navbar-nav ml-auto">
                    <li class="nav-item{home_active}"><a href="index.html" class="nav-link">Home</a></li>
                    <li class="nav-item{about_active}"><a href="about.html" class="nav-link">About</a></li>
                    <li class="nav-item dropdown{services_active}">
                        <a href="#" class="nav-link dropdown-toggle" data-toggle="dropdown">Services</a>
                        <div class="dropdown-menu">
                            <a href="chimney-cap-service.html" class="dropdown-item">Chimney Caps</a>
                            <a href="chimney-repair.html" class="dropdown-item">Chimney Repair</a>
                        </div>
                    </li>
                    <li class="nav-item dropdown{areas_active}">
                        <a href="#" class="nav-link dropdown-toggle" data-toggle="dropdown">Service Areas</a>
                        <div class="dropdown-menu">
                            <a href="#" class="dropdown-item">Newnan</a>
                            <a href="#" class="dropdown-item">Tyrone</a>
                            <a href="#" class="dropdown-item">Peachtree City</a>
                            <a href="#" class="dropdown-item">Carroll</a>
                            <a href="#" class="dropdown-item">Coweta</a>
                            <a href="#" class="dropdown-item">Fayette</a>
                            <a href="#" class="dropdown-item">Meriwether</a>
                            <a href="#" class="dropdown-item">Pike</a>
                            <a href="#" class="dropdown-item">Griffin</a>
                            <a href="#" class="dropdown-item">Fairburn</a>
                            <a href="#" class="dropdown-item">Atlanta</a>
                        </div>
                    </li>
                    <li class="nav-item{gallery_active}"><a href="gallery.html" class="nav-link">Gallery</a></li>
                    <li class="nav-item nav-cta-item{contact_active}"><a href="contact.html" class="nav-link nav-cta">Contact</a></li>
                </ul>
            </div>
        </div>
    </nav>"""

HTML_FILES = [
    "index.html", "about.html", "atlanta.html", "chimney-cap-service.html", "chimney-repair.html", 
    "contact.html", "fairburn.html", "frequently-asked-questions.html", "gallery.html", 
    "griffin.html", "newnan.html", "peachtree-city.html", "slate-roofing-service.html", 
    "tyrone.html"
]

def update_navbar(filepath):
    print(f"Updating {filepath}...")
    with open(filepath, 'r') as f:
        content = f.read()

    filename = os.path.basename(filepath)
    home_active = ' active' if filename == 'index.html' else ''
    about_active = ' active' if filename == 'about.html' else ''
    contact_active = ' active' if filename == 'contact.html' else ''
    gallery_active = ' active' if filename == 'gallery.html' else ''
    
    services_pages = ["chimney-cap-service.html", "chimney-repair.html", "slate-roofing-service.html"]
    services_active = ' active' if filename in services_pages else ''
    
    areas_pages = ["newnan.html", "tyrone.html", "peachtree-city.html", "fairburn.html", "atlanta.html", "griffin.html"]
    areas_active = ' active' if filename in areas_pages else ''

    new_navbar = NAVBAR_TEMPLATE.format(
        home_active=home_active,
        about_active=about_active,
        services_active=services_active,
        areas_active=areas_active,
        gallery_active=gallery_active,
        contact_active=contact_active
    )

    # Regex to replace existing navbar
    # Try with <!-- Navbar --> comment first, then fallback to just <nav> with navbar class
    pattern_with_comment = r'<!-- Navbar -->\s*<nav[^>]*>.*?</nav>'
    pattern_nav_only = r'<nav[^>]*class=["\'][^"\']*navbar[^"\']*["\'][^>]*>.*?</nav>'
    
    if re.search(pattern_with_comment, content, re.DOTALL):
        new_content = re.sub(pattern_with_comment, new_navbar, content, flags=re.DOTALL)
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"  Successfully updated {filepath} (using comment pattern)")
    elif re.search(pattern_nav_only, content, re.DOTALL):
        new_content = re.sub(pattern_nav_only, new_navbar, content, flags=re.DOTALL)
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"  Successfully updated {filepath} (using nav pattern)")
    else:
        print(f"  Could not find navbar in {filepath}")

if __name__ == "__main__":
    for html_file in HTML_FILES:
        if os.path.exists(html_file):
            update_navbar(html_file)
        else:
            print(f"  File not found: {html_file}")
