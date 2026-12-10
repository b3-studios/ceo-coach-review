# Proposed scoring method (draft, December 10, 2026)

Not applied yet. Waiting on the Noah Isaacs disclosure decision (see PR #3 thread).

Every coach is scored 0-100 the same way, and the site shows each coach's breakdown. Only
public, citable evidence counts. Private lists (for example Titan's) count only if their owner
allows them to be cited publicly.

| Criterion | Weight | Scoring |
| --- | --- | --- |
| Client evidence | 40 | Named CEO or founder endorsements that can be checked (LinkedIn recommendations from clients, named testimonials on reputable sites, reviews on marketplaces with verified clients). 0 = none found; scaled by count and seniority of endorsers. |
| Price transparency | 20 | 20 = the coach publishes a price; 10 = a price range or "starts at"; 5 = price known only from third parties; 0 = not published. |
| CEO focus | 20 | Share of the practice that is CEOs or founder CEOs, from the coach's own description. 20 = CEOs only; 10 = mostly CEOs; 5 = CEOs among other executives. |
| Recognition | 20 | Independent recognition: Thinkers50, major press profiles, books from major publishers, faculty posts. |

Ties are broken by client evidence. Every score cites its sources in `data/coaches.json`.

Open gaps before applying it: LinkedIn recommendations have been checked for only 2 of 50
coaches (Noah Isaacs, Ed Batista).
