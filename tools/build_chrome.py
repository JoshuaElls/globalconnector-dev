#!/usr/bin/env python3
"""Shared header + footer for the main pages.

The site is static HTML, so the header and footer are copied into every main
page. Edit the templates below, then run:  python3 tools/build_chrome.py
It rewrites the <header class="site-header">...</header> and
<footer class="site-footer">...</footer> blocks in each page listed in PAGES.
Migrated article folders are never touched (see CLAUDE.md rule 1).
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# page file -> active menu key
PAGES = {
    'index.html': 'home',
    'who-we-are/index.html': 'about',
    'capabilities/index.html': 'capabilities',
    'quality/index.html': 'capabilities',
    'expertise/index.html': 'howwework',
    'devices/index.html': 'applications',
    'insights/index.html': 'resources',
    'news/index.html': 'resources',
    'faq/index.html': 'resources',
    'contact-us/index.html': 'quote',
}

DEFINING = ('Global Interconnect (Gii) is a medical device connector and cable assembly specialist that designs, '
            'value-engineers and manufactures custom connectors and cable assemblies for energy-based medical devices.')

HEADER = '''<header class="site-header" id="site-header">
    <nav class="nav-container" aria-label="Main">
      <a href="{home}" class="nav-logo{logo_cls}">
        <img src="{r}assets/images/logos/logo-white.svg" alt="Global Interconnect, Inc." class="logo-img" />{regions}
      </a>

      <button class="nav-toggle" id="nav-toggle" aria-label="Toggle navigation" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>

      <ul class="nav-links" id="nav-links">
        <li class="has-dropdown"><a href="{r}capabilities/"{a_capabilities}>Capabilities</a>
          <ul class="dropdown">
            <li><a href="{r}capabilities/#cap-connectors">Custom Connectors</a></li>
            <li><a href="{r}capabilities/#cap-cable">Cable Assemblies</a></li>
            <li><a href="{r}capabilities/#cap-stamping">Stamping &amp; Contacts</a></li>
            <li><a href="{r}capabilities/#cap-coating">Coating &amp; Surface Treatment</a></li>
            <li><a href="{r}capabilities/#cap-pcba">Connector Electronics</a></li>
            <li><a href="{r}capabilities/#cap-cleanroom">Clean Room Manufacturing</a></li>
            <li><a href="{r}capabilities/#cap-device-build">Subassembly &amp; Device Builds</a></li>
            <li class="dropdown-divider"><a href="{r}quality/">Quality &amp; Compliance</a></li>
          </ul>
        </li>
        <li><a href="{r}expertise/"{a_howwework}>How We Work</a></li>
        <li><a href="{r}devices/"{a_applications}>Applications</a></li>
        <li class="has-dropdown"><a href="{r}insights/"{a_resources}>Resources</a>
          <ul class="dropdown">
            <li><a href="{r}insights/">Insights</a></li>
            <li><a href="{r}news/">News</a></li>
            <li><a href="{r}faq/">FAQ</a></li>
          </ul>
        </li>
        <li><a href="{r}who-we-are/"{a_about}>About</a></li>
        <li><a href="{r}contact-us/" class="nav-cta">Get a Quote</a></li>
      </ul>
    </nav>
  </header>'''

FOOTER = '''<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="{r}assets/images/logos/logo-white.svg" alt="Global Interconnect, Inc." class="footer-logo" />
          <p>{defining}</p>
          <p class="footer-regions">Engineering in the US &middot; Manufacturing in China and Costa Rica</p>
          <div class="footer-certs">
            <span>FDA Registered</span>
            <span>ISO 13485</span>
          </div>
        </div>

        <div class="footer-nav-col">
          <h4>Capabilities</h4>
          <ul>
            <li><a href="{r}capabilities/#cap-connectors">Custom Connectors</a></li>
            <li><a href="{r}capabilities/#cap-cable">Cable Assemblies</a></li>
            <li><a href="{r}capabilities/#cap-stamping">Stamping &amp; Contacts</a></li>
            <li><a href="{r}capabilities/#cap-pcba">Connector Electronics</a></li>
            <li><a href="{r}quality/">Quality &amp; Compliance</a></li>
          </ul>
        </div>

        <div class="footer-nav-col">
          <h4>How We Work</h4>
          <ul>
            <li><a href="{r}expertise/#cost-down">Cost-Downs</a></li>
            <li><a href="{r}expertise/#transfer">Program Transfers</a></li>
            <li><a href="{r}expertise/#next-gen">Next-Generation Redesigns</a></li>
            <li><a href="{r}expertise/#new-program">New Programs</a></li>
            <li><a href="{r}devices/">Applications</a></li>
          </ul>
        </div>

        <div class="footer-nav-col">
          <h4>Company</h4>
          <ul>
            <li><a href="{r}who-we-are/">About</a></li>
            <li><a href="{r}insights/">Insights</a></li>
            <li><a href="{r}news/">News</a></li>
            <li><a href="{r}faq/">FAQ</a></li>
            <li><a href="https://www.globalinterconnect.com/careers/" target="_blank" rel="noopener">Careers</a></li>
            <li><a href="{r}contact-us/">Get a Quote</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <p>&copy; <span id="year"></span> Global Interconnect, Inc. All rights reserved.</p>
        <div class="footer-bottom-links">
          <a href="#">Privacy Policy</a>
          <a href="#">Terms of Use</a>
        </div>
      </div>
    </div>
  </footer>'''

def build(page, active):
    r = '../' if '/' in page else ''
    keys = ['capabilities', 'howwework', 'applications', 'resources', 'about']
    vals = {f'a_{k}': (' class="active" aria-current="page"' if k == active else '') for k in keys}
    home = r if r else './'
    is_home = active == 'home'
    head = HEADER.format(r=r, home=home, logo_cls=' nav-logo--home' if is_home else '',
                         regions='\n        <span class="logo-regions">USA &middot; China &middot; Costa Rica</span>' if is_home else '',
                         **vals)
    foot = FOOTER.format(r=r, defining=DEFINING)
    return head, foot

def main():
    for page, active in PAGES.items():
        path = os.path.join(ROOT, page)
        t = open(path, encoding='utf-8').read()
        head, foot = build(page, active)
        t2, n1 = re.subn(r'<header\b[^>]*class="site-header"[^>]*>.*?</header>', head, t, count=1, flags=re.S)
        t2, n2 = re.subn(r'<footer\b[^>]*class="site-footer"[^>]*>.*?</footer>', foot, t2, count=1, flags=re.S)
        if not (n1 and n2):
            sys.exit(f'{page}: header {n1} footer {n2} — not found')
        open(path, 'w', encoding='utf-8').write(t2)
        print('updated', page)

if __name__ == '__main__':
    main()
