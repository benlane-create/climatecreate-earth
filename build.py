"""Generates the static pages. Run: python build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).parent
SITE = "https://www.climatecreate.earth"
CAL = "https://calendly.com/benlane-climatecreate/30min"
NAV = [("about-us/", "About us"), ("press-start/", "Press Start!"), ("founder-focus/", "Founder Focus"),
       ("reviews/", "Reviews"), ("contact/", "Contact")]
FOOT = [("", "Home")] + NAV + [("privacy/", "Privacy")]
KEY = "24752f09-60e7-4968-8e21-37fb272766d1"


def page(path, title, desc, body, og="images/home-1.jpg"):
    def links(items):
        return "".join('<a href="/%s"%s>%s</a>' % (u, ' class="active"' if u == path else "", n) for u, n in items)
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
<link rel="preload" href="/fonts/lato-400.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#151515">
</head>
<body>
<header class="site-header"><div class="header-inner">
<a class="brand" href="/"><img src="/images/logo.png" alt="Climate Create" width="207" height="50"></a>
<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Menu"><label for="nav-toggle" class="burger" aria-hidden="true">&#9776;</label>
<nav class="site-nav">{links(NAV)}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap"><nav>{links(FOOT)}</nav><p>&copy; Copyright 2026</p></div></footer>
</body></html>"""
    p = ROOT / path / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(out, encoding="utf8")


def btn(href, label):
    return '<a class="btn" href="%s">%s</a>' % (href, label)


def sec(txt, img=None, alt="", side="right"):
    """One content band: text plus an optional rounded image on the given side."""
    if not img:
        return '<section class="sec"><div class="wrap"><div class="row solo"><div class="txt">%s</div></div></div></section>' % txt
    im = '<img src="/images/%s" alt="%s" loading="lazy">' % (img, alt)
    cls = "img-left" if side == "left" else "img-right"
    t = '<div class="txt">%s</div>' % txt
    return '<section class="sec"><div class="wrap"><div class="row %s">%s%s</div></div></section>' % (cls, im + t if side == "left" else t + im, "")


def sessions(items, bold=False):
    out = ""
    for head, bullets in items:
        out += "<p%s>%s</p><ul>%s</ul>" % (' class="bold"' if bold else "", head, "".join("<li>%s</li>" % b for b in bullets))
    return out


# ---- Home
page("", "Climate Create", "We help emerging clean tech and climate-focused startups build investor-ready businesses.",
     sec("<h1>Supporting clean tech startups</h1><p>We help emerging clean tech and climate-focused startups build investor-ready businesses.</p><p>Led by the co-founder of Zapmap, we provide the support that new clean tech ventures need to develop product, engage with early customers, and grow into mature businesses.</p>" + btn("/about-us/", "Learn more about us"), "home-1.jpg", "Europe at night seen from space")
     + sec("<h2>Our clients</h2><p>We work with startups at early stages of the company lifecycle from early ideation, product development and seed funding through to team building and securing Series A.</p><p>We also partner with impact investors and accelerators looking to assess or strengthen high-potential clean tech ventures within their portfolios.</p>" + btn("/reviews/", "Read our client reviews"), "home-2.jpg", "A team of founders taking a group selfie", "left")
     + sec("<h2>Our services</h2><p>Climate Create provides everything startups need for early-stage positioning and growth including product strategy, business model design and customer development.</p><p>We also provide ongoing support including market analysis, go-to-market strategy and team building to ensure your early venture is built for long-term sustainable growth.</p>" + btn("/press-start/", "Press Start!"), "home-3.jpg", "People working together on laptops"))

# ---- About
team = [("ben-lane.jpg", "Dr Ben Lane", "Founder, CEO", "Clean Tech Entrepreneur &amp; Zero Carbon Specialist"),
        ("fidal-bashir.jpg", "Dr Fidal Bashir", "Clean Tech Consultant", "Chemical Engineer &amp; Clean Tech Advisor"),
        ("guillaume-lane.png", "Guillaume Lane", "Sustainability Consultant", "Climate Policy &amp; Transformation Expert")]
tc = "".join('<div class="card"><img src="/images/%s" alt="%s"><h3>%s</h3><p class="role">%s</p><p>%s</p></div>' % (i, n, n, r, d) for i, n, r, d in team)
page("about-us/", "About | Climate Create", "We partner with clean tech startups at critical growth milestones.",
     sec("<h1>About Climate Create</h1><p>We partner with clean tech startups at critical growth milestones: early-stage ventures developing breakthrough solutions and scale-ups preparing for market growth.</p><p>Our services include product development, early customer engagement, business model design and everything you need to create revenues and scale successfully.</p>" + btn("/contact/", "Get in touch"), "home-1.jpg", "Europe at night seen from space")
     + '<section class="sec"><div class="wrap"><div class="team">%s</div></div></section>' % tc
     + sec("<h2>About the founder</h2><p>The founder Dr Ben Lane has spent two decades working in technology and decarbonisation, with particular focus on the electrification of transport.</p><p>At Zapmap, which he co-founded in 2010, Ben served as CTO and helped scale the company from startup to Series A, building the UK's leading EV charging platform.</p><p>The combination of being a co-founder, successful fundraising, and managing established businesses means Ben has first-hand experience of the founder's journey from startup to scale-up.</p>" + btn("/free-session/", "Book a free intro session"), "ben-lane-portrait.jpg", "Dr Ben Lane"))

# ---- Press Start
PS_CTA = "<p>Ready to Press Start!? Secure your place for the next cohort.</p>" + btn("/press-start-sign-up/", "Sign up for Press Start!")
PS_INTRO = "<p>Four weekly online workshops for early-stage founders who have an idea and the drive to do something about it, but aren't sure where to begin.</p><p>Each session is practical and focused, covering idea validation and value proposition through to MVP and customer development. Limited places with 8 seats per group.</p>"
page("press-start/", "Press Start | Climate Create", "Four weekly online workshops for early-stage founders with an idea. Limited to 8 seats per group.",
     sec("<h1>Press Start!</h1>" + PS_INTRO + "<p>Ready to Press Start!? Secure your place for the next cohort.</p>" + btn("/press-start-sign-up/", "Sign up for Press Start!"), "press-start-1.jpg", "The journey is on neon sign")
     + sec("<h2>What we'll cover...</h2>" + sessions([
         ("Session 1: Start Here &mdash; Getting clarity on your idea", ["Problem solved: Whose problem are you solving?", "Value map: Creating a company value proposition", "Customer is King: Engage with early customers"]),
         ("Session 2: Build Smart &mdash; Developing your first MVP", ["Less is more: Design and build your first MVP", "Look ahead: Creating a road map for development", "Keep it real: Getting early customer feedback"]),
         ("Session 3: Sell Smart &mdash; Customer development and validation", ["Market ready? Test demand with real prospects", "Change is good: Turn learning into development", "What's it worth? Customers' willingness to pay"]),
         ("Session 4: Launch Ready &mdash; Company set-up and funding", ["Keep it legal: Articles, agreements and equity basics", "Pay the bills: Funding sources (grants, angels, VCs)", "Investor-ready: Checklist for making a successful pitch"])])
         + PS_CTA, "press-start-2.jpg", "A founders workshop in progress"), "images/press-start-1.jpg")

# ---- Founder Focus
FF_CTA = "<p>Ready to Focus? Book your free exploratory session.</p>" + btn("/contact/", "Sign up for Founder Focus")
page("founder-focus/", "Founder Focus | Climate Create", "Four weekly one-to-one sessions for early-stage founders, starting with a free exploratory session.",
     sec("<h1>Founder Focus</h1><p>Four weekly one-to-one sessions for founders in the early stages of the entrepreneurial journey who want individually tailored support rather than a group setting.</p><p>Each session is designed around you: your idea, your market, your challenges, your vision. Together we'll work through the foundations of building a business around your innovation.</p><p>No obligation. Start with a free exploratory session. Pricing for four follow-on sessions available on request.</p>" + FF_CTA, "founder-focus-1.png", "Founder Focus")
     + sec("<h2>What we'll explore...</h2>" + sessions(bold=True, items=[
         ("Session 1: You, the Founder &mdash; Clarity and confidence", ["Crystal clear: Getting clarity on your purpose", "Super-power: Understanding your unique strengths", "Style council: Revealing your leadership style"]),
         ("Session 2: Product-Market Fit &mdash; Testing your product", ["Seeking solutions: Whose problem are you solving?", "Stress test: Critical analysis of your initial product", "Cultivating customers: Learning with your early market"]),
         ("Session 3: Getting Business-like &mdash; Set up for success", ["Value validation: Crafting a compelling value proposition", "Money mechanics: Refining your business model", "Pitch perfect: Funding options and readiness assessment"]),
         ("Session 4: Journey On! &mdash; Strategy and support", ["Way ahead: Map your personal founder roadmap", "Not alone: Build your support networks and resources", "Next steps: Identify the top priorities for the next quarter"])])
         + FF_CTA, "founder-focus-2.jpg", "A founder meeting"), "images/founder-focus-2.jpg")

# ---- Reviews
page("reviews/", "Reviews | Climate Create", "What founders say about working with Climate Create.",
     sec("""<h1>Client reviews</h1>
<p class="quote"><em>"Ben's advice has been consistently sharp and practical. From improving documentation and challenging new ideas to helping refine the roadmap, his input has been very on point. He also makes himself available whenever urgent questions come up, which is extremely valuable when building something at an early stage.</em></p>
<p class="quote"><em>"What I appreciate most is that his guidance is not only strategic but also thoughtful and balanced. He encourages clarity of thinking, asks the right questions, and helps ensure that decisions are grounded in both vision and practicality."</em></p>
<p class="cite gap">Aniket Lunagariya, Founder, Sixth Lab</p>
<p class="quote"><em>"Ben has been instrumental in helping Kintara find its true purpose and where it can make the biggest positive impact in the world. His approach is analytical and clear-headed (but very human) drawing on a remarkable breadth of experience across sustainability, tech and entrepreneurship. He's saved us so much time getting to market and helped us have more impact, sooner."</em></p>
<p class="cite">Edward Chinn, Founder, Kintara</p>"""
         + btn("/contact/", "Get in touch"), "reviews.jpg", "A founder at work").replace("class=\"row ", "class=\"row top ", 1), "images/reviews.jpg")

# ---- Forms (Web3Forms)
SCRIPT = """<script>
document.querySelectorAll('[data-form]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var m=f.querySelector('.form-msg'),b=f.querySelector('button');b.disabled=true;m.textContent='Sending...';
fetch(f.action,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){if(d.success){f.reset();m.textContent='Thank you for contacting Climate Create. We will get back to you shortly.'}else throw 0}).catch(function(){m.textContent='There was an error submitting your message. Please try again.'}).finally(function(){b.disabled=false})})});
</script>"""


def form(ps_only):
    ps = '<label class="check"><input type="checkbox" name="Press Start signup" value="Yes"%s> Sign me up for Press Start!</label>' % (" checked" if ps_only else "")
    ff = "" if ps_only else '<label class="check"><input type="checkbox" name="Founder Focus signup" value="Yes"> Sign me up for Founder Focus</label>'
    subj = "Climate Create: Press Start sign-up" if ps_only else "Climate Create: website enquiry"
    return f"""<form class="form" action="https://api.web3forms.com/submit" method="POST" data-form>
<input type="hidden" name="access_key" value="{KEY}">
<input type="hidden" name="subject" value="{subj}">
<input type="hidden" name="from_name" value="Climate Create website">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
<label>Name*<input name="name" required autocomplete="name"></label>
<label>E-mail*<input type="email" name="email" required autocomplete="email"></label>
<label>Message<textarea name="message" rows="6"></textarea></label>
{ps}{ff}
<p class="req">* Indicates required fields</p>
<button class="btn send" type="submit">Send</button>
<p class="form-msg" role="status" aria-live="polite"></p>
</form>{SCRIPT}"""


def formrow(txt, ps_only):
    return '<section class="sec"><div class="wrap"><div class="row form-row"><div class="txt">%s</div><div>%s</div></div></div></section>' % (txt, form(ps_only))


page("contact/", "Contact | Climate Create", "Get in touch with Climate Create, or book a free 30-minute session.",
     formrow("""<h1>Get in touch</h1><p>Send us a message when you are ready to start your entrepreneurial journey.</p>
<p>We are always open to meet with founders who are driven by creating positive impact within a business context.</p>
<p><a href="/press-start-sign-up/">Ready to Press Start!?</a> Secure your place for the next cohort.</p>
<p><a href="/founder-focus/">Ready to Focus?</a> Book now for Founder Focus one-to-one sessions.</p>
<p><a href="%s">Book your free session</a> to discuss your objectives and learn more about our services.</p>""" % CAL + btn(CAL, "Book free session"), False))
page("press-start-sign-up/", "Press Start sign up | Climate Create", "Sign up for Press Start!",
     formrow("<h1>Sign up to Press Start!</h1>" + PS_INTRO + "<p>Press Start! is currently available at the founding cohort discounted price of &pound;599+VAT.</p><p>Ready to Press Start!? Secure your place for the next online group sessions. Get in touch for the next start date.</p>" + btn("/press-start/", "More info about Press Start!"), True))

# ---- Free session
page("free-session/", "Free session | Climate Create", "Book a free 30-minute consultancy session.",
     sec("<h1>Book a free session</h1><p>I offer free 30-minute consultancy sessions so we can discuss your startup objectives and you can decide whether I can support you on your journey.</p><p>Click on the image to the right or the button below to set up a free consultancy meeting. I'm always open to a conversation... select a date and time that best suits your schedule.</p>" + btn(CAL + "/", "Book a free session"), "free-session.jpg", "Book a free session")
     + sec("<h2>Hire me as a Fractional CXO</h2><p>One option I offer is to hire me as a Fractional CXO with the role fully dependent on your needs:</p><ul><li><u>Fractional CEO</u> to help define your startup's vision, set strategic goals and represent the company to stakeholders.</li><li><u>Fractional COO</u> to build lasting internal processes to boost performance, streamline delivery and optimise your team.</li><li><u>Fractional CTO</u> to provide strategic technology leadership from platform development to product strategy.</li></ul><p>Click on the button below to book a meeting and discuss how a Fractional CXO might best support your startup.</p>" + btn(CAL, "Book a meeting"), "fractional-cxo.webp", "Fractional CXO", "left"), "images/free-session.jpg")

# ---- Privacy (text carried over verbatim from the old site)
lines = [l.strip().replace("�", "") for l in (ROOT / "_src" / "privacy.txt").read_text(encoding="utf8").splitlines() if l.strip()][1:]
parts = []
for l in lines:
    e = html.escape(l)
    parts.append("<h2>%s</h2>" % (e.title() if l.isupper() else e) if (l.isupper() or l.startswith("CLIMATE CREATE LIMITED")) else "<p>%s</p>" % e)
page("privacy/", "Privacy policy | Climate Create", "How Climate Create collects and processes your personal data.",
     '<section class="sec"><div class="wrap"><div class="txt prose" style="max-width:760px"><h1>Privacy policy</h1>' + "\n".join(parts) + "</div></div></section>")

# ---- sitemap / robots / 404
urls = [""] + [u for u, _ in NAV] + ["privacy/", "press-start-sign-up/", "free-session/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join("<url><loc>%s/%s</loc></url>\n" % (SITE, u) for u in urls) + "</urlset>\n", encoding="utf8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf8")
(ROOT / "404.html").write_text('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><title>Not found</title><link rel="stylesheet" href="/styles.css"><p style="padding:2rem">Page not found. <a href="/">Go to the homepage</a>.</p>', encoding="utf8")
print("built")
