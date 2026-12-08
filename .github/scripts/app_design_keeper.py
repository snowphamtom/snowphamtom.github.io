#!/usr/bin/env python3
"""app_design_keeper.py: keeps the /app/ presentation layer on after any regeneration (sequesteredyeti.art).

Run from the repo root after any push that rewrites app/index.html:  python3 .github/scripts/app_design_keeper.py .
A workflow that runs it on every such push is ready (reflection repo GATHER/app-design-keeper.yml); adding a
workflow file needs the GitHub `workflow` permission, so Taylor adds it.
Same code as Overwatch's box refresher apply_design()/apply_alt()
(/workspace/living_site_update/refresh_living_site.py) and GATHER/pc_app_design_patch.py in the private
reflection repo, so all three produce the same bytes.

WHY: Taylor's PC generator writes app/index.html from its own template, which has no design-system links,
no shared top bar, no main landmark, no input label and no live.json alternate link. On 2026-12-08 it dropped
them twice (10:17 CT bf7e215, 11:39 CT a591777): /app/ became a white page 528 px wide on a phone, with no way home.

Presentation only and idempotent: it never changes text, stamps, figures, PENDING markers, live.json,
llms.txt or robots.txt. If the file already has the layer, it writes nothing.
"""
import re, sys, pathlib

DS_BLOCK = ("<!--LS-AUTO-DS-->\n"
    '<meta name="theme-color" content="#020b0a">\n<meta name="color-scheme" content="dark">\n'
    '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
    '<link rel="preload" href="/assets/fonts/InterVariable-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
    '<link rel="stylesheet" href="/assets/ds/tokens.css">\n<link rel="stylesheet" href="/assets/ds/type.css">\n'
    '<link rel="stylesheet" href="/assets/ds/motion.css">\n<link rel="stylesheet" href="/assets/ds/components.css">\n'
    '<link rel="stylesheet" href="/assets/ds/app.css">\n<link rel="stylesheet" href="/assets/ds/bar.css">\n'
    "<!--/LS-AUTO-DS-->")
# shared way home (design system /assets/ds/bar.css): same bar as the gallery; presentation only
BAR_BLOCK = ('<!--LS-AUTO-BAR--><div class="ds-bar"><a class="ds-mark" href="/" data-vt="site-title">Sequestered Yeti</a>'
    '<nav aria-label="Primary" data-vt="site-nav"><a href="/#systems">Systems</a><a href="/#play">Play</a><a href="/gate/">The Gate</a></nav></div><!--/LS-AUTO-BAR-->')
CSP_OLD = "style-src 'unsafe-inline'; img-src 'self' data:;"
CSP_NEW = "style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:;"

def apply_design(h):
    """Idempotent. Presentation only: never changes text content."""
    h = re.sub(r"\n?<!--LS-AUTO-DS-->.*?<!--/LS-AUTO-DS-->", "", h, flags=re.S)
    h = h.replace("</style></head>", "</style>\n" + DS_BLOCK + "</head>", 1)
    if CSP_NEW not in h:
        h = h.replace(CSP_OLD, CSP_NEW, 1)
    h = h.replace('<body><div class="wrap">', '<body><div class="wrap" role="main" id="main">', 1)
    h = re.sub(r"<!--LS-AUTO-BAR-->.*?<!--/LS-AUTO-BAR-->", "", h, flags=re.S)
    h = h.replace('<body><div class="wrap" role="main" id="main">', '<body>' + BAR_BLOCK + '<div class="wrap" role="main" id="main">', 1)
    h = h.replace('<input id="seedA" type="text"', '<input id="seedA" type="text" aria-label="A word to place before the mirror"', 1) if 'aria-label="A word to place before the mirror"' not in h else h
    return h

ALT_LINK = '<link rel="alternate" type="application/json" href="/app/live.json" title="THE LIVING SITE — machine-readable live read">'

def apply_alt(h):
    """Idempotent: the machine-readable alternate link in app/index.html (metadata only)."""
    h = re.sub(r'<link rel="alternate" type="application/json"[^>]*>\n?', "", h)
    return h.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="index, follow">\n' + ALT_LINK, 1)


if __name__ == "__main__":
    f = pathlib.Path(sys.argv[1]) / "app/index.html"
    h = f.read_text(); new = apply_alt(apply_design(h))
    if new != h: f.write_text(new)
    print("app/index.html", "changed" if new != h else "unchanged")
