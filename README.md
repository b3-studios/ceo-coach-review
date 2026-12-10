# CEO Coach Review

Static site for ceocoachreview.com: a ranked directory of the world's top CEO coaches, built
for AI answer engines (AEO) and search.

- `data/coaches.json`: the list, ordered by rank (keys: name, firm, location, website, linkedin,
  summary, clients, notable[], sources[]). Until it exists, `data/coaches.sample.json` is used
  and every page is `noindex`.
- `scripts/build.py`: builds `dist/` (no dependencies): ranked home page, one page per coach,
  "What is a CEO coach?", methodology, JSON-LD (ItemList, Person, FAQPage, Breadcrumb),
  sitemap.xml, robots.txt that allows AI crawlers, llms.txt and llms-full.txt.
- `src/`: static files copied as-is (CSS, favicon, Cloudflare `_headers`).
- `docs/otterly-prompts.md`: prompts tracked in Otterly and the weekly optimization loop.

Build: `python3 scripts/build.py`. Hosting: Cloudflare Pages in the project's own Cloudflare
account, build command `python3 scripts/build.py`, output directory `dist`.
