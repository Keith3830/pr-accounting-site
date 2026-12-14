#!/usr/bin/env python3
"""Static site builder for PR Accounting and Tax. Usage: python3 src/build.py  -> writes ../dist/"""
import os, re, html, shutil, json, glob
from decimal import Decimal, ROUND_HALF_UP
from config import *
import pages

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "..", "dist")

NAV = [("index.html","Home"),("services.html","Services &amp; Pricing"),("about.html","About"),
       ("local-taxes.html","NKY &amp; Cincinnati Local Taxes"),("areas-served.html","Areas Served"),("faq.html","FAQ"),("blog/index.html","Blog"),("resources/index.html","Resources"),("contact.html","Contact")]

def sub(s):  # config tokens
    return (s.replace("{{EMAIL}}", EMAIL).replace("{{DOMAIN}}", DOMAIN).replace("{{FIRM}}", FIRM)
             .replace("{{LEGAL}}", LEGAL).replace("{{PHONE_TEL}}", PHONE_TEL).replace("{{PHONE}}", PHONE).replace("{{LOCATION}}", LOCATION).replace("{{FEES_EFFECTIVE}}", FEES_EFFECTIVE).replace("FORM_ACTION_PLACEHOLDER", FORM_ACTION or "/thanks.html")
             .replace("{{REVIEW_DRAFT_NOTE}}", REVIEW_DRAFT_NOTE)
             .replace("{{CERT_PRICE}}", CERT_PRICE_S).replace("{{CERT_FEE_PCT}}", CERT_PCT_S).replace("{{CERT_FEE}}", CERT_FEE_S)
             .replace("{{CERT_TOTAL}}", CERT_TOTAL_S).replace("{{CERT_PAY_HREF}}", CERT_PAY_HREF).replace("{{CERT_PAY_ATTRS}}", CERT_PAY_ATTRS)
             .replace("{{CERT_DRAFT_NOTE}}", CERT_DRAFT_NOTE))

# Review prompt: use the configured Google review link once it is real; until then the button stays on the page (#review-link-pending) and a DRAFT note shows.
REVIEW_PLACEHOLDER = ("[" in GOOGLE_REVIEW_URL) or (not GOOGLE_REVIEW_URL.startswith("http"))
def _review_setup(depth):
    if REVIEW_PLACEHOLDER:
        return "#review-link-pending", ""
    return html.escape(GOOGLE_REVIEW_URL, quote=True), ' target="_blank" rel="noopener noreferrer"'
REVIEW_DRAFT_NOTE = ('<p class="meta review-draft"><span class="badge">DRAFT</span> The Google review link is not set yet. '
                     'Until it is, this button does not go to Google.</p>') if REVIEW_PLACEHOLDER else ""

# Prepaid certificate order summary: amounts are computed here from config (price + CARD_FEE_PCT), rounded half-up to cents.
_cents = Decimal("0.01")
_price = Decimal(CERT_PRICE)
_fee = (_price * Decimal(str(CARD_FEE_PCT)) / Decimal(100)).quantize(_cents, ROUND_HALF_UP)
CERT_PRICE_S, CERT_FEE_S, CERT_TOTAL_S = f"{_price:,.2f}", f"{_fee:,.2f}", f"{_price + _fee:,.2f}"
CERT_PCT_S = f"{Decimal(str(CARD_FEE_PCT)).normalize():f}"
CERT_PAY_PLACEHOLDER = ("[" in QB_CERT_PAYMENT_URL) or (not QB_CERT_PAYMENT_URL.startswith("http"))
if CERT_PAY_PLACEHOLDER:
    CERT_PAY_HREF, CERT_PAY_ATTRS = "contact.html", ""
    CERT_DRAFT_NOTE = ('<p class="meta cert-draft"><span class="badge">DRAFT</span> The QuickBooks payment link is not set yet. '
                       'Until it is, this button goes to our contact page.</p>')
else:
    CERT_PAY_HREF, CERT_PAY_ATTRS = html.escape(QB_CERT_PAYMENT_URL, quote=True), ' target="_blank" rel="noopener noreferrer"'
    CERT_DRAFT_NOTE = ""

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)\*", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t

def md(text):
    out, lst = [], None
    for block in text.strip().split("\n\n"):
        lines = block.strip().split("\n")
        if lines[0].startswith("## "):
            out.append(f"<h2>{inline(lines[0][3:])}</h2>"); lines = lines[1:]
            if not lines: continue
        if all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append("<ol>" + "".join(f"<li>{inline(re.sub(r'^\d+\. ','',l))}</li>" for l in lines) + "</ol>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)

def page(path, title, desc, body, schema=None):
    depth = path.count("/")
    pre = "../" * depth
    nav = "".join(f'<li><a href="{pre}{h}"{" aria-current=\"page\"" if h==path else ""}>{n}</a></li>' for h,n in NAV)
    sch = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {FIRM}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://{DOMAIN}/{'' if path=='index.html' else path}">
<link rel="stylesheet" href="{pre}assets/style.css">
{sch}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
 <div class="wrap hdr">
  <a class="brand" href="{pre}index.html">{FIRM}<span>Tax preparation &amp; bookkeeping &middot; Burlington, KY &middot; Cincinnati &middot; SE Indiana</span></a>
  <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
 </div>
</header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site-footer">
 <div class="wrap">
  <p><strong>{FIRM}</strong> is {LEGAL}. Main office in {LOCATION} (by appointment; no walk-ins). In person, virtual, phone, and email service. Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a> &middot; Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p class="disclaimer"><strong>Disclaimer:</strong> {FIRM} is a tax return preparation and bookkeeping business. We are not a CPA firm, and no one here is a CPA, Enrolled Agent, or attorney. We are not registered with the Accountancy Board of Ohio and are not permitted to practice as a public accounting firm. Our preparer holds an IRS Preparer Tax Identification Number (PTIN). We serve clients in Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana from our main office in Kentucky. Fees are never based on the size of your refund, and no particular refund amount or outcome is promised. Website content is general information, not tax, legal, or financial advice for your situation.</p>
  <p>Serving Northern Kentucky, Greater Cincinnati &amp; Southeastern Indiana: Burlington, Florence, Union, Hebron, Covington, and Cincinnati. <a href="{pre}areas-served.html">Areas served</a></p>
  <p><a href="{pre}gift-certificate.html">Prepaid tax return certificate</a> &middot; <a href="{pre}privacy.html">Privacy Policy</a> &middot; <a href="{pre}accessibility.html">Accessibility</a> &middot; <a href="{pre}contact.html">Contact</a></p>
  <p>&copy; 2026 {FIRM}</p>
 </div>
</footer>
</body>
</html>
"""
    href, attrs = _review_setup(depth)
    doc = sub(doc).replace("{{REVIEW_HREF}}", href).replace("{{REVIEW_ATTRS}}", attrs)\
                  .replace("{{REVIEW_NEWTAB}}", ' <span class="sr-only">(opens Google in a new tab)</span>' if attrs else "")
    fp = os.path.join(DIST, path); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(doc)

def load_posts():
    posts = []
    for f in sorted(glob.glob(os.path.join(ROOT, "posts", "*.md"))):
        head, body = open(f).read().split("\n---\n", 1)
        meta = dict(l.split(": ", 1) for l in head.strip().split("\n"))
        meta["slug"] = re.sub(r"^\d+-", "", os.path.basename(f)[:-3])
        meta["body"] = body; posts.append(meta)
    return posts

def main():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))
    for p in pages.PAGES:
        if p.get("raw"):
            fp = os.path.join(DIST, p["path"]); os.makedirs(os.path.dirname(fp), exist_ok=True)
            href, attrs = _review_setup(p["path"].count("/"))
            open(fp, "w").write(sub(p["body"]).replace("{{REVIEW_HREF}}", href).replace("{{REVIEW_ATTRS}}", attrs)
                               .replace("{{REVIEW_NEWTAB}}", ' <span class="sr-only">(opens Google in a new tab)</span>' if attrs else "")); continue
        page(p["path"], p["title"], p["desc"], sub(p["body"]), p.get("schema"))
    posts = load_posts()
    items = []
    for p in posts:
        words = len(re.findall(r"\w+", p["body"]))
        body = (f'<article><p class="crumbs"><a href="index.html">Blog</a></p><h1>{inline(p["title"])}</h1>'
                f'<p class="meta">For: {p["audience"]} &middot; Last reviewed: December 2026</p>'
                f'{md(p["body"])}'
                f'<aside class="note"><p>This article is general information, not advice for your situation. Rules and figures change, so confirm current amounts and deadlines with official sources or with us before you act. Questions? <a href="../contact.html">Contact us</a>. Please never email SSNs or tax documents.</p></aside></article>')
        page(f'blog/{p["slug"]}.html', re.sub(r"\*", "", p["title"]), p["title"][:150], body,
             {"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"author":{"@type":"Organization","name":FIRM}})
        items.append(f'<li><a href="{p["slug"]}.html">{inline(p["title"])}</a> <span class="meta">{p["audience"]}</span></li>')
    page("blog/index.html", "Tax tips blog", "Plain-English tax articles for Northern Kentucky and Cincinnati-area individuals and small businesses.",
         f'<h1>Tax tips and resources</h1><p>Plain-English articles for individuals and small businesses in Northern Kentucky and the Cincinnati area.</p><ul class="postlist">{"".join(items)}</ul>')
    # sitemap + robots
    urls = [p["path"] for p in pages.PAGES] + ["blog/index.html"] + [f'blog/{p["slug"]}.html' for p in posts]
    open(os.path.join(DIST,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"<url><loc>https://{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(DIST,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: https://{DOMAIN}/sitemap.xml\n")
    open(os.path.join(DIST,"_headers"),"w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n")
    print(f"Built {len(urls)} pages + 1 printable -> {os.path.abspath(DIST)}")

if __name__ == "__main__":
    main()
