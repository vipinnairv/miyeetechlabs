"""Shared header/footer pieces for generated pages (blog, reader) and for
refreshing the hand-written pages. Keep in sync with assets/style.css."""

LINKEDIN = "https://www.linkedin.com/in/vipin-nair-22a789207/"
X_URL = "https://x.com/vipinnairv"
EMAIL = "miyee.india@gmail.com"
SUPPORT = "support@miyeetechlabs.com"

LI_SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>')
X_SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>')
MAIL_SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>')


def brand(prefix):
    return (f'<a class="brand" href="{prefix}index.html"><img class="brand-mark" src="{prefix}assets/img/brand/mtl-mark.png" alt="" width="42" height="26">'
            f'<span class="brand-text">Miyee <span>Tech Labs</span></span></a>')


def footer(prefix, pages):
    links = "".join(f'<li><a href="{prefix}{f}">{n}</a></li>' for f, n in pages)
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      {brand(prefix)}
      <p>Intelligent finance, tax and productivity software for Indian MSMEs, finance professionals and investors.</p>
      <p class="fineprint">Built in India, privacy-first, and running in your browser.</p>
    </div>
    <nav class="footer-col" aria-label="Footer">
      <h2>Explore</h2>
      <ul>{links}</ul>
    </nav>
    <div class="footer-col">
      <h2>Connect</h2>
      <ul>
        <li><a href="mailto:{SUPPORT}">{MAIL_SVG} {SUPPORT}</a></li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">{LI_SVG} LinkedIn</a></li>
        <li><a href="{X_URL}" target="_blank" rel="noopener noreferrer">{X_SVG} X (Twitter)</a></li>
        <li><a href="{prefix}contact.html">Contact page</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© 2026 Miyee Tech Labs. All rights reserved.</p>
    <p><a href="{prefix}pricing.html">Pricing</a> · <a href="{prefix}privacy.html">Privacy</a> · <a href="{prefix}contact.html">Contact</a></p>
  </div>
  <div class="wrap footer-disclaimer">
    <p><strong>Disclaimer:</strong> Our Apps / Tools and guides are for information and to make your work easier. They do not replace professional advice from a Chartered Accountant, lawyer or financial adviser, so please consult one before important decisions.</p>
  </div>
</footer>'''


def icons(prefix):
    return (f'<link rel="icon" href="{prefix}assets/favicon-32.png" sizes="32x32" type="image/png">\n'
            f'<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">')


SITE_URL = "https://miyeetechlabs.com/"
OG_IMAGE = SITE_URL + "assets/og-image.jpg"


def social(title, desc, path=None):
    """Open Graph and Twitter card tags so shared links show a rich preview."""
    import html as _h
    t, d = _h.escape(title, quote=True), _h.escape(desc, quote=True)
    url = SITE_URL + (path or "")
    if path in ("", "index.html"):
        url = SITE_URL
    tags = [
        f'<link rel="canonical" href="{url}">' if path is not None else "",
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Miyee Tech Labs">',
        '<meta property="og:locale" content="en_IN">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:url" content="{url}">' if path is not None else "",
        f'<meta property="og:image" content="{OG_IMAGE}">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="Miyee Tech Labs: finance, tax and productivity software for Indian MSMEs">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:site" content="@vipinnairv">',
        '<meta name="twitter:creator" content="@vipinnairv">',
        f'<meta name="twitter:title" content="{t}">',
        f'<meta name="twitter:description" content="{d}">',
        f'<meta name="twitter:image" content="{OG_IMAGE}">',
        '<meta name="author" content="Miyee Tech Labs">',
    ]
    return "\n".join(x for x in tags if x)
