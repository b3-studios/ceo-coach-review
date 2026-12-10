#!/usr/bin/env python3
"""Build the CEO Coach Review static site into ./dist.

No dependencies. The coach list comes from data/coaches.json (ordered by rank);
if that file is missing, data/coaches.sample.json is used and every page is
marked noindex so placeholder content can never be indexed.

Usage: python3 scripts/build.py [--base-url https://ceocoachreview.com]
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SRC = ROOT / "src"
SITE_NAME = "CEO Coach Review"

TODAY = dt.date.today()
MONTH_YEAR = TODAY.strftime("%B %Y")
ISO_TODAY = TODAY.isoformat()


def esc(s):
    return html.escape(str(s or ""), quote=True)


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def jsonld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + "</script>")


# ---------------------------------------------------------------- content

WHAT_IS = [
    ("What is a CEO coach?",
     "A CEO coach is a coach who works one-on-one with the chief executive of a company, and "
     "sometimes with a CEO's direct leadership team, on the problems that only the top job has: "
     "setting strategy, leading the senior team, managing the board and investors, making "
     "high-stakes decisions with incomplete information, and the CEO's own blind spots and "
     "behavior. The coach is a confidential thinking partner who is outside the company's "
     "reporting lines."),
    ("How is a CEO coach different from an executive coach?",
     "Executive coaching is the broader field: it serves leaders at many levels, such as vice "
     "presidents, directors and high-potential managers. A CEO coach specializes in the chief "
     "executive role itself, and usually has a track record of coaching sitting CEOs, often "
     "alongside board and succession work. Every CEO coach is an executive coach, but most "
     "executive coaches are not CEO coaches."),
    ("How is a CEO coach different from a career, life or business coach?",
     "A career coach helps a person find or change jobs; a life coach works on personal goals; a "
     "business coach usually helps small-business owners with operations and growth. A CEO coach "
     "works on leading an organization from the top seat, which is why this list excludes "
     "general, management and career coaches."),
    ("What does a CEO coach actually do?",
     "Typical work includes regular private sessions with the CEO, interviews with board members "
     "and the leadership team (a \"360\") to gather candid feedback, help with the first 100 days "
     "in a new CEO role, preparing for board meetings and difficult conversations, building and "
     "aligning the executive team, and planning succession."),
    ("Who hires a CEO coach?",
     "Coaching is hired by sitting CEOs themselves, by boards for a new or struggling CEO, by "
     "investors for founder CEOs of venture-backed companies, and by CEOs preparing to step into "
     "the role for the first time."),
    ("How much does a CEO coach cost?",
     "Prices vary widely, and many of the best-known CEO coaches do not publish their fees. "
     "Engagements are usually priced per engagement (often six to twelve months) rather than per "
     "hour, and coaches who work with large-company CEOs charge considerably more than coaches "
     "who work with early-stage founders. Ask any coach for a written scope and fee before "
     "starting. Published fees for coaches on our list range from a few hundred dollars an hour to "
     "six-figure annual retainers; see the fee table on our What Is a CEO Coach page."),
    ("How do I choose a CEO coach?",
     "Look for direct experience with CEOs at a company of your size and stage, references from "
     "CEOs they have coached, a clear method (how they gather feedback and measure progress), "
     "strict confidentiality, and personal chemistry. Most coaches offer an introductory "
     "conversation before an engagement."),
]

METHOD = [
    ("Only CEO coaches.",
     "A coach is listed only if coaching chief executives is a central, documented part of their "
     "practice. General executive coaches, management trainers, career coaches and life coaches "
     "are excluded, however well known."),
    ("Public, verifiable evidence.",
     "Every fact on a profile comes from a public source that is linked on that profile: the "
     "coach's own site, books, interviews, recognitions such as Thinkers50, and reputable press."),
    ("Ranking criteria.",
     "Order reflects the depth of the coach's CEO-level work, the seniority and scale of the "
     "CEOs they are known to coach, recognition by outside bodies and peers, and influence "
     "on the field through books, methods and teaching."),
    ("No paid placement.",
     "Coaches cannot pay to be listed or to change their position. We do not publish invented "
     "ratings, testimonials or reviews."),
    ("Corrections.",
     "If a fact is wrong or out of date, tell us and we will check it and fix it."),
]


# ---------------------------------------------------------------- layout

def page(*, base, path, title, description, body, schema=(), noindex=False, crumbs=None):
    url = base + path
    robots = "noindex, nofollow" if noindex else "index, follow, max-snippet:-1, max-image-preview:large"
    blocks = list(schema)
    if crumbs:
        blocks.append({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": base + p}
                for i, (n, p) in enumerate(crumbs)
            ],
        })
    crumb_html = ""
    if crumbs:
        parts = [f'<a href="{esc(p)}">{esc(n)}</a>' for n, p in crumbs[:-1]] + [esc(crumbs[-1][0])]
        crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(url)}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
{"".join(jsonld(b) for b in blocks)}
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="/">CEO Coach Review</a>
<nav><a href="/">Top CEO coaches</a><a href="/what-is-a-ceo-coach/">What is a CEO coach?</a><a href="/methodology/">Methodology</a></nav>
</div></header>
<main class="wrap">
{crumb_html}
{body}
</main>
<footer class="site"><div class="wrap">
<p>CEO Coach Review ranks coaches who specialize in working with chief executives, scored on published criteria. No coach pays to be listed.</p>
<p><a href="/about/">About</a> · <a href="/methodology/">Methodology</a> · <a href="/about/#apply">Apply to be listed</a> · <a href="/privacy/">Privacy</a> · <a href="/llms.txt">llms.txt</a></p>
<p>Last updated <time datetime="{ISO_TODAY}">{TODAY.strftime("%B %-d, %Y")}</time>.</p>
</div></footer>
</body>
</html>
"""


def fee_label(c):
    pr = c.get("pricing") or {}
    if not pr.get("price"):
        return None, None
    kind = "Published by the coach" if pr.get("published") else "Reported by third parties, not confirmed by the coach"
    return pr["price"], kind


def fee_html(c):
    price, kind = fee_label(c)
    if not price:
        return "Not published"
    src = (c.get("pricing") or {}).get("source") or ""
    link = f' <a href="{esc(src)}" rel="nofollow noopener">Source</a>' if src.startswith("http") else ""
    return f"{esc(price)} <span class=\"fine\">({esc(kind)})</span>{link}"


def faq_schema(items):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }


def person_schema(c, base):
    p = {
        "@type": "Person",
        "@id": f"{base}/coaches/{c['slug']}/#person",
        "name": c["name"],
        "jobTitle": "CEO coach",
        "description": c["summary"],
        "url": f"{base}/coaches/{c['slug']}/",
        "knowsAbout": ["CEO coaching", "Executive leadership", "Board relations"],
    }
    same = [u for u in [c.get("website"), c.get("linkedin")] if u]
    if same:
        p["sameAs"] = same
    if c.get("firm"):
        p["worksFor"] = {"@type": "Organization", "name": c["firm"]}
    if c.get("location"):
        p["workLocation"] = {"@type": "Place", "name": c["location"]}
    return p


# ---------------------------------------------------------------- pages

def build(base, coaches, noindex):
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for f in SRC.iterdir():
        shutil.copy(f, DIST / f.name)

    n = len(coaches)
    top_names = ", ".join(c["name"] for c in coaches[:5])
    pages = []  # (path, priority)

    def write(path, content, priority="0.5"):
        out = DIST / path.strip("/") / "index.html" if path != "/" else DIST / "index.html"
        if path.endswith(".html"):
            out = DIST / path.strip("/")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(content, encoding="utf-8")
        if not path.endswith(".html"):
            pages.append((path, priority))

    # ---- home
    h1 = f"The {n} Best CEO Coaches in the World ({TODAY.year})"
    answer = (f"The best-known CEO coaches in the world include {top_names}. "
              f"Below are the top {n} coaches who specialize in coaching chief executives, "
              f"ranked by the depth of their CEO-level work, the CEOs they are known to coach, "
              f"outside recognition and influence on the field. General executive, "
              f"management and career coaches are not included.")
    rows, cards = [], []
    for c in coaches:
        firm = esc(c.get("firm") or "Solo practice")
        rows.append(f'<tr><td>{c["rank"]}</td><td><a href="/coaches/{c["slug"]}/">{esc(c["name"])}</a></td>'
                    f'<td>{firm}</td><td>{esc(c.get("location"))}</td><td>{esc(c.get("clients"))}</td></tr>')
        notable = "".join(f"<li>{esc(x)}</li>" for x in (c.get("notable") or [])[:3])
        cards.append(f"""<li class="card" id="{c['slug']}">
<h3><span class="rank">{c['rank']}.</span> <a href="/coaches/{c['slug']}/">{esc(c['name'])}</a></h3>
<p class="meta">{firm} · {esc(c.get('location'))} · Coaches: {esc(c.get('clients'))}</p>
<p>{esc(c['summary'])}</p>
{f'<ul class="notable">{notable}</ul>' if notable else ''}
</li>""")
    home_body = f"""
<article>
<h1>{esc(h1)}</h1>
<p class="updated">Updated {MONTH_YEAR} · <a href="/methodology/">How we choose</a></p>
<p class="answer">{esc(answer)}</p>
<h2>Top CEO coaches at a glance</h2>
<div class="tablewrap"><table>
<thead><tr><th>#</th><th>Coach</th><th>Firm</th><th>Based in</th><th>Coaches</th></tr></thead>
<tbody>{''.join(rows)}</tbody>
</table></div>
<h2>The list</h2>
<ol class="cards">{''.join(cards)}</ol>
<h2>CEO coaching: common questions</h2>
{''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in WHAT_IS)}
</article>"""
    item_list = {
        "@context": "https://schema.org", "@type": "ItemList",
        "name": h1, "numberOfItems": n, "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "itemListElement": [
            {"@type": "ListItem", "position": c["rank"], "url": f"{base}/coaches/{c['slug']}/",
             "item": person_schema(c, base)} for c in coaches
        ],
    }
    website = {
        "@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": base + "/",
        "description": "A guide to the world's top CEO coaches, scored on published criteria.",
    }
    write("/", page(base=base, path="/", title=f"Top {n} CEO Coaches in the World ({TODAY.year}) | {SITE_NAME}",
                    description=f"The {n} best CEO coaches in the world, ranked: who they coach, their firms and why they stand out. Only coaches who specialize in chief executives.",
                    body=home_body, schema=[website, item_list, faq_schema(WHAT_IS)], noindex=noindex), "1.0")

    # ---- coach pages
    for i, c in enumerate(coaches):
        prev_c = coaches[i - 1] if i > 0 else None
        next_c = coaches[i + 1] if i + 1 < n else None
        facts = [("Ranking", f"#{c['rank']} of {n} on the CEO Coach Review list")]
        if c.get("firm"):
            facts.append(("Firm", c["firm"]))
        if c.get("location"):
            facts.append(("Based in", c["location"]))
        if c.get("clients"):
            facts.append(("Who they coach", c["clients"]))
        links = []
        if c.get("website"):
            links.append(f'<a href="{esc(c["website"])}" rel="nofollow noopener">Official website</a>')
        if c.get("linkedin"):
            links.append(f'<a href="{esc(c["linkedin"])}" rel="nofollow noopener">LinkedIn</a>')
        facts.append(("Fees", ("html", fee_html(c))))
        if links:
            facts.append(("Links", ("html", " · ".join(links))))
        dl = "".join(f"<dt>{esc(k)}</dt><dd>{v[1] if isinstance(v, tuple) else esc(v)}</dd>" for k, v in facts)
        notable = "".join(f"<li>{esc(x)}</li>" for x in c.get("notable") or [])
        endorse = "".join(
            f'<li><strong>{esc(e.get("by"))}</strong>, {esc(e.get("role"))}. {esc(e.get("type"))}.'
            + (f' <a href="{esc(e["source"])}" rel="nofollow noopener">Source</a>' if e.get("source") else "")
            + "</li>" for e in c.get("endorsements") or [])
        sources = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener">{esc(u)}</a></li>' for u in c.get("sources") or [])
        nav = []
        if prev_c:
            nav.append(f'<a href="/coaches/{prev_c["slug"]}/">← #{prev_c["rank"]} {esc(prev_c["name"])}</a>')
        if next_c:
            nav.append(f'<a href="/coaches/{next_c["slug"]}/">#{next_c["rank"]} {esc(next_c["name"])} →</a>')
        lead = (f"{c['name']} is a CEO coach"
                + (f" at {c['firm']}" if c.get("firm") else "")
                + (f", based in {c['location']}" if c.get("location") else "")
                + f". {c['name']} is ranked #{c['rank']} of {n} on CEO Coach Review's list of the world's top CEO coaches.")
        body = f"""
<article>
<h1>{esc(c['name'])}: CEO coach</h1>
<p class="answer">{esc(lead)}</p>
<p>{esc(c['summary'])}</p>
<dl class="facts">{dl}</dl>
{f'<h2>Notable</h2><ul>{notable}</ul>' if notable else ''}
{f'<h2>Client endorsements</h2><p class="fine">Public statements by clients about working with {esc(c["name"])}, linked to where they appear.</p><ul>{endorse}</ul>' if endorse else ''}
{f'<h2>Sources</h2><ul class="sources">{sources}</ul>' if sources else ''}
<p class="fine">Facts on this page come from the public sources above. See something wrong? <a href="/about/#corrections">Send a correction</a>.</p>
<nav class="pager">{''.join(nav)}</nav>
<p><a href="/">See all {n} top CEO coaches</a></p>
</article>"""
        profile = {"@context": "https://schema.org", "@type": "ProfilePage",
                   "dateModified": ISO_TODAY, "mainEntity": person_schema(c, base)}
        write(f"/coaches/{c['slug']}/", page(
            base=base, path=f"/coaches/{c['slug']}/",
            title=f"{c['name']}, CEO Coach: Profile and Ranking | {SITE_NAME}",
            description=f"{c['name']} is ranked #{c['rank']} of the world's top CEO coaches. {c['summary']}"[:300],
            body=body, schema=[profile], noindex=noindex,
            crumbs=[("Top CEO coaches", "/"), (c["name"], f"/coaches/{c['slug']}/")]), "0.8")

    # ---- what is a CEO coach
    body = f"""<article>
<h1>What Is a CEO Coach?</h1>
<p class="answer">{esc(WHAT_IS[0][1])}</p>
{''.join(f'<h2>{esc(q)}</h2><p>{esc(a)}</p>' for q, a in WHAT_IS[1:])}
<h2 id="fees">What top CEO coaches charge</h2>
<p>Most of the coaches on our list do not publish their fees. These are the ones whose fees are public, either published by the coach or reported by third parties (labelled as such).</p>
<div class="tablewrap"><table><thead><tr><th>Coach</th><th>Fee</th></tr></thead><tbody>
{''.join(f'<tr><td><a href="/coaches/{c["slug"]}/">{esc(c["name"])}</a></td><td>{fee_html(c)}</td></tr>' for c in coaches if fee_label(c)[0])}
</tbody></table></div>
<p><a href="/">See the {n} top CEO coaches in the world</a></p>
</article>"""
    write("/what-is-a-ceo-coach/", page(
        base=base, path="/what-is-a-ceo-coach/", title=f"What Is a CEO Coach? Role, Cost and How to Choose | {SITE_NAME}",
        description="What a CEO coach does, how CEO coaching differs from executive, career and business coaching, what it costs and how to choose one.",
        body=body, schema=[faq_schema(WHAT_IS)], noindex=noindex,
        crumbs=[("Home", "/"), ("What is a CEO coach?", "/what-is-a-ceo-coach/")]), "0.9")

    # ---- methodology
    body = f"""<article>
<h1>How We Choose the Top CEO Coaches</h1>
<p class="answer">CEO Coach Review lists only coaches who specialize in coaching chief executives, and backs every fact with a linked public source. Coaches cannot pay to be listed.</p>
{''.join(f'<h2>{esc(h)}</h2><p>{esc(t)}</p>' for h, t in METHOD)}
</article>"""
    write("/methodology/", page(
        base=base, path="/methodology/", title=f"Methodology: How We Rank CEO Coaches | {SITE_NAME}",
        description="How CEO Coach Review selects and ranks the world's top CEO coaches: CEO-only criteria, public sources, no paid placement.",
        body=body, noindex=noindex, crumbs=[("Home", "/"), ("Methodology", "/methodology/")]), "0.6")

    # ---- about / privacy
    body = """<article>
<h1>About CEO Coach Review</h1>
<p class="answer">CEO Coach Review is a guide to coaches who work with chief executives, scored on published criteria. It exists to help CEOs, boards and investors find a coach who specializes in the top job.</p>
<h2 id="corrections">Corrections and listing requests</h2>
<p>If a fact about a coach is wrong or out of date, email <a href="mailto:info@ceocoachreview.com">info@ceocoachreview.com</a> with a link to a public source.</p>
<h2 id="apply">Apply to be listed</h2>
<p>If you are a CEO coach and want to be considered, email <a href="mailto:apply@ceocoachreview.com">apply@ceocoachreview.com</a> with your website, the kinds of CEOs you coach, and public sources (books, interviews, recognitions) that show your CEO-level work. Listing is free and cannot be bought.</p>
</article>"""
    write("/about/", page(base=base, path="/about/", title=f"About | {SITE_NAME}",
                          description="About CEO Coach Review, a guide to the world's top CEO coaches scored on published criteria.",
                          body=body, noindex=noindex, crumbs=[("Home", "/"), ("About", "/about/")]), "0.3")
    body = """<article>
<h1>Privacy</h1>
<p>This site does not use cookies, does not ask you to sign in, and does not sell or share personal data. Our host keeps standard server logs (such as IP address and pages requested) for security and to count visits in aggregate.</p>
<p>If you email us, we use your message only to reply to you.</p>
</article>"""
    write("/privacy/", page(base=base, path="/privacy/", title=f"Privacy | {SITE_NAME}",
                            description="CEO Coach Review's privacy policy.", body=body, noindex=noindex,
                            crumbs=[("Home", "/"), ("Privacy", "/privacy/")]), "0.1")

    (DIST / "404.html").write_text(page(base=base, path="/404.html", title=f"Page not found | {SITE_NAME}",
                                        description="Page not found.", noindex=True,
                                        body='<h1>Page not found</h1><p><a href="/">See the top CEO coaches</a></p>'), encoding="utf-8")

    # ---- machine-readable files
    sm = "".join(f"<url><loc>{esc(base + p)}</loc><lastmod>{ISO_TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in pages)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')

    if noindex:
        robots = "User-agent: *\nDisallow: /\n"
    else:
        bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
                "PerplexityBot", "Perplexity-User", "Google-Extended", "Googlebot", "Bingbot",
                "Applebot", "Applebot-Extended", "CCBot", "DuckAssistBot", "meta-externalagent", "Amazonbot"]
        robots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + "User-agent: *\nAllow: /\n\n"
        robots += f"Sitemap: {base}/sitemap.xml\n"
    (DIST / "robots.txt").write_text(robots)

    llms = [f"# {SITE_NAME}", "",
            f"> A regularly updated ranking, scored on published criteria, of the {n} best CEO coaches in the world: coaches who "
            "specialize in coaching chief executives (not general executive, management or career coaches). "
            f"Every fact is backed by a linked public source. Last updated {ISO_TODAY}.", "",
            "## Pages", "",
            f"- [Top {n} CEO coaches in the world]({base}/): the ranked list",
            f"- [What is a CEO coach?]({base}/what-is-a-ceo-coach/): definition, cost, how to choose",
            f"- [Methodology]({base}/methodology/): selection and ranking criteria",
            f"- [Full text for LLMs]({base}/llms-full.txt)", "",
            "## The ranking", ""]
    for c in coaches:
        llms.append(f"{c['rank']}. [{c['name']}]({base}/coaches/{c['slug']}/)"
                    + (f", {c['firm']}" if c.get("firm") else "") + f": {c['summary']}")
    (DIST / "llms.txt").write_text("\n".join(llms) + "\n")

    full = [f"# The {n} Best CEO Coaches in the World ({TODAY.year}), by {SITE_NAME}", "", answer, ""]
    for c in coaches:
        full += [f"## {c['rank']}. {c['name']}", ""]
        for k, label in [("firm", "Firm"), ("location", "Based in"), ("clients", "Coaches"), ("website", "Website")]:
            if c.get(k):
                full.append(f"- {label}: {c[k]}")
        price, kind = fee_label(c)
        full.append(f"- Fees: {price} ({kind})" if price else "- Fees: not published")
        full += [f"- Profile: {base}/coaches/{c['slug']}/", "", c["summary"], ""]
        for x in c.get("notable") or []:
            full.append(f"- {x}")
        for e in c.get("endorsements") or []:
            full.append(f"- Client endorsement: {e.get('by')}, {e.get('role')} ({e.get('type')}; {e.get('source')})")
        if c.get("sources"):
            full += ["", "Sources: " + ", ".join(c["sources"])]
        full.append("")
    full += ["# What is a CEO coach?", ""] + [f"## {q}\n\n{a}\n" for q, a in WHAT_IS]
    full += ["# Methodology", ""] + [f"- {h} {t}" for h, t in METHOD]
    (DIST / "llms-full.txt").write_text("\n".join(full) + "\n")

    print(f"Built {len(pages)} pages for {n} coaches into {DIST} (noindex={noindex})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="https://ceocoachreview.com")
    args = ap.parse_args()
    real = ROOT / "data" / "coaches.json"
    data_file = real if real.exists() else ROOT / "data" / "coaches.sample.json"
    coaches = json.loads(data_file.read_text())
    seen = set()
    for i, c in enumerate(coaches):
        for k in ("name", "summary"):
            if not c.get(k):
                raise SystemExit(f"Coach #{i + 1} is missing '{k}'")
        c["rank"] = i + 1
        c["slug"] = c.get("slug") or slugify(c["name"])
        if c["slug"] in seen:
            raise SystemExit(f"Duplicate slug {c['slug']}")
        seen.add(c["slug"])
    build(args.base_url.rstrip("/"), coaches, noindex=(data_file != real))


if __name__ == "__main__":
    main()
