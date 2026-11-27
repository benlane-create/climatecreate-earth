"""Generates the static pages. Run: python build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).parent
SITE = "https://www.climatecreate.earth"
CAL = "https://calendly.com/benlane-climatecreate/30min"
NAV = [("about-us/", "About us"), ("press-start/", "Press Start!"), ("founder-focus/", "Founder Focus"),
       ("reviews/", "Reviews"), ("contact/", "Contact"), ("privacy/", "Privacy")]


def page(path, title, desc, body, og="images/home-1.jpg"):
    nav = "".join('<a href="/%s"%s>%s</a>' % (u, ' class="active"' if u == path else "", n) for u, n in NAV)
    foot = "".join('<a href="/%s">%s</a>' % (u, n) for u, n in [("", "Home")] + NAV)
    out = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Climate Create">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="/favicon.png">
<meta name="theme-color" content="#151515">
</head>
<body>
<header class="site-header"><div class="header-inner">
<a class="brand" href="/"><img src="/images/logo.png" alt="Climate Create" width="182" height="44"></a>
<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Menu"><label for="nav-toggle" class="burger" aria-hidden="true">&#9776;</label>
<nav class="site-nav">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap"><nav>{foot}</nav><p>&copy; Copyright 2026 Climate Create Limited &middot; Registered in England &amp; Wales, company no. 15480784</p></div></footer>
</body></html>"""
    p = ROOT / path / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(out, encoding="utf8")


def btn(b, secondary=False):
    return '<a class="btn%s" href="%s">%s</a> ' % (" btn-secondary" if secondary else "", b[0], b[1]) if b else ""


def split(h, text, img, alt, b=None, flip=False):
    return ('<section><div class="wrap split%s"><div>%s%s<p>%s</p></div>'
            '<img src="/images/%s" alt="%s" loading="lazy"></div></section>') % (" flip" if flip else "", h, text, btn(b), img, alt)


def hero(h1, lede, b=None):
    return '<section class="hero"><div class="wrap"><h1>%s</h1><p class="lede">%s</p><p>%s</p></div></section>' % (h1, lede, btn(b))


def cards(items):
    return '<div class="grid4">' + "".join(
        '<div class="card"><p class="step">Session %s</p><h3>%s</h3><p>%s</p></div>' % i for i in items) + "</div>"


# ---- Home
page("", "Climate Create | Supporting clean tech startups",
     "Climate Create helps emerging clean tech and climate-focused startups build investor-ready businesses. Led by the co-founder of Zapmap.",
     '''<section class="hero"><div class="wrap split"><div>
<p class="eyebrow">Climate Create</p><h1>Supporting clean tech startups</h1>
<p class="lede">We help emerging clean tech and climate-focused startups build investor-ready businesses. Led by the co-founder of Zapmap, we provide support on product, early customers and growth.</p>
<p><a class="btn" href="/about-us/">Learn more about us</a></p></div>
<img src="/images/home-1.jpg" alt="Europe at night seen from space"></div></section>'''
     + split("<h2>Our clients</h2>", "<p>We work with startups from ideation, product development and seed funding through to team building and Series A. We also partner with impact investors and accelerators.</p>",
             "home-2.jpg", "Earth seen from orbit", ("/reviews/", "Read our client reviews"))
     + split("<h2>Our services</h2>", "<p>Product strategy, business model design and customer development, plus ongoing market analysis, go-to-market strategy and team building.</p>",
             "home-3.jpg", "City lights seen from orbit", ("/press-start/", "Press Start!"), True))

# ---- About
team = [("ben-lane.jpg", "Dr Ben Lane", "Founder, CEO &middot; Clean Tech Entrepreneur &amp; Zero Carbon Specialist"),
        ("fidal-bashir.jpg", "Dr Fidal Bashir", "Clean Tech Consultant &middot; Chemical Engineer &amp; Clean Tech Advisor"),
        ("guillaume-lane.png", "Guillaume Lane", "Sustainability Consultant &middot; Climate Policy &amp; Transformation Expert")]
tc = "".join('<div class="card person"><img src="/images/%s" alt="%s" loading="lazy"><h3>%s</h3><p class="role">%s</p></div>' % (i, n, n, r) for i, n, r in team)
page("about-us/", "About | Climate Create",
     "We partner with clean tech startups at critical growth milestones, from early-stage ventures to scale-ups.",
     hero("We partner with clean tech startups at critical growth milestones",
          "Early-stage ventures and scale-ups: product development, early customer engagement, business model design, and revenue and scaling.")
     + '<section><div class="wrap"><h2>Our team</h2><div class="grid3">%s</div></div></section>' % tc
     + '<section><div class="wrap narrow"><h2>Ben Lane, founder</h2><p>Ben co-founded Zapmap in 2010, served as its CTO, and helped it scale to Series A. He has two decades of experience in technology and decarbonisation, with a focus on EV transport electrification.</p><p>'
     + btn(("/contact/", "Get in touch")) + btn(("/free-session/", "Book a free intro session"), True) + "</p></div></section>")

# ---- Press Start
page("press-start/", "Press Start! | Climate Create",
     "Four weekly online workshops for early-stage founders with an idea. Limited to 8 seats per group.",
     hero("Press Start!", "Four weekly online workshops for early-stage founders with an idea. Limited to 8 seats per group.",
          ("/press-start-sign-up/", "Sign up for Press Start!"))
     + '<section><div class="wrap">' + cards([
         ("1", "Start Here", "Problem, value map and early customers."),
         ("2", "Build Smart", "MVP, roadmap and customer feedback."),
         ("3", "Sell Smart", "Demand testing, turning learning into development, and willingness to pay."),
         ("4", "Launch Ready", "Legal set-up and equity basics, funding sources, and an investor pitch checklist.")])
     + "</div></section>", "images/press-start-1.jpg")

# ---- Founder Focus
page("founder-focus/", "Founder Focus | Climate Create",
     "Four weekly one-to-one sessions for early-stage founders, starting with a free exploratory session.",
     hero("Founder Focus", "Four weekly one-to-one sessions for early-stage founders. Start with a free exploratory session; the four follow-on sessions are priced on request.")
     + '<section><div class="wrap">' + cards([
         ("1", "You, the Founder", "Purpose, strengths and leadership style."),
         ("2", "Product-Market Fit", "The problem, critical product analysis and the early market."),
         ("3", "Getting Business-like", "Value proposition, business model and funding readiness."),
         ("4", "Journey On!", "Founder roadmap, support networks and next-quarter priorities.")])
     + '</div></section><section><div class="wrap narrow center"><h2>Ready to Focus?</h2><p>Book your free exploratory session.</p><p><a class="btn" href="/contact/">Sign up</a></p></div></section>',
     "images/founder-focus-2.jpg")

# ---- Reviews
page("reviews/", "Reviews | Climate Create", "What founders say about working with Climate Create.",
     '''<section class="hero"><div class="wrap"><h1>Reviews</h1></div></section>
<section><div class="wrap narrow">
<blockquote class="card"><p>Ben's advice is sharp and practical: documentation, challenging our ideas and the roadmap, and he is available for urgent questions.</p><cite>Aniket Lunagariya, Founder, Sixth Lab</cite></blockquote>
<blockquote class="card"><p>Ben helped us find our purpose and reach market sooner.</p><cite>Edward Chinn, Founder, Kintara</cite></blockquote>
<p class="center"><a class="btn" href="/contact/">Get in touch</a></p></div></section>''', "images/reviews.jpg")

# ---- Forms (Web3Forms)
KEY = "YOUR_WEB3FORMS_ACCESS_KEY"
SCRIPT = """<script>
document.querySelectorAll('[data-form]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var m=f.querySelector('.form-msg'),b=f.querySelector('button');b.disabled=true;m.textContent='Sending...';
fetch(f.action,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){if(d.success){f.reset();m.textContent='Thank you for contacting Climate Create. We will get back to you shortly.'}else throw 0}).catch(function(){m.textContent='There was an error submitting your message. Please try again.'}).finally(function(){b.disabled=false})})});
</script>"""


def form(ps_only):
    chk = '<label class="check"><input type="checkbox" name="Press Start signup" value="Yes"%s> Sign me up for Press Start!</label>' % (" checked" if ps_only else "")
    ff = "" if ps_only else '<label class="check"><input type="checkbox" name="Founder Focus signup" value="Yes"> Sign me up for Founder Focus</label>'
    subj = "Climate Create: Press Start sign-up" if ps_only else "Climate Create: website enquiry"
    return f"""<form class="form-card" action="https://api.web3forms.com/submit" method="POST" data-form>
<input type="hidden" name="access_key" value="{KEY}">
<input type="hidden" name="subject" value="{subj}">
<input type="hidden" name="from_name" value="Climate Create website">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
<label>Name *<input name="name" required autocomplete="name"></label>
<label>E-mail *<input type="email" name="email" required autocomplete="email"></label>
<label>Message<textarea name="message" rows="5"></textarea></label>
{chk}{ff}
<button class="btn" type="submit">Send</button>
<p class="form-msg" role="status" aria-live="polite"></p>
</form>{SCRIPT}"""


page("press-start-sign-up/", "Press Start! sign up | Climate Create", "Sign up for the Press Start! founding cohort.",
     hero("Sign up for Press Start!", "Four weekly online workshops for early-stage founders with an idea. Limited to 8 seats per group. Founding cohort rate: &pound;599 + VAT. Get in touch for the next cohort dates.")
     + '<section><div class="wrap narrow">' + form(True) + "</div></section>")
page("contact/", "Contact | Climate Create", "Get in touch with Climate Create, or book a free 30-minute session.",
     hero("Get in touch", "Founders driven by positive impact: get in touch, or book a free 30-minute session.", (CAL, "Book free session"))
     + '<section><div class="wrap narrow">' + form(False) + "</div></section>")
page("free-session/", "Free intro session | Climate Create", "Book a free 30-minute intro session with Climate Create.",
     hero("Book a free intro session", "Thirty minutes to talk through where your startup is and where it needs to go.", (CAL, "Book free session")),
     "images/free-session.jpg")

# ---- Privacy (text carried over verbatim from the old site)
lines = [l.strip().replace("�", "") for l in (ROOT / "_src" / "privacy.txt").read_text(encoding="utf8").splitlines() if l.strip()][1:]
parts = []
for l in lines:
    e = html.escape(l)
    parts.append("<h2>%s</h2>" % (e.title() if l.isupper() else e) if (l.isupper() or l.startswith("CLIMATE CREATE LIMITED")) else "<p>%s</p>" % e)
page("privacy/", "Privacy policy | Climate Create", "How Climate Create collects and processes your personal data.",
     '<section class="hero"><div class="wrap"><h1>Privacy policy</h1></div></section><section><div class="wrap narrow prose">' + "\n".join(parts) + "</div></section>")

# ---- sitemap / robots
urls = [""] + [u for u, _ in NAV] + ["press-start-sign-up/", "free-session/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join("<url><loc>%s/%s</loc></url>\n" % (SITE, u) for u in urls) + "</urlset>\n", encoding="utf8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf8")
(ROOT / "404.html").write_text('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><title>Not found</title><link rel="stylesheet" href="/styles.css"><p style="padding:2rem">Page not found. <a href="/">Go to the homepage</a>.</p>', encoding="utf8")
print("built")
