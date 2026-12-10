# CEO Coach Review

A B3 project. Read `B3.md` in `b3-studios/b3-ops` first: it is the shared context for every B3
project (people, Slack IDs, shared rules, secrets, to-dos). This file wins on anything about
CEO Coach Review.

What the business does: not decided yet (as of December 10, 2026). Fill this in.

## The name rule

Decided by Jamie Irvine, December 10, 2026.

1. **Jamie's name on registrations.** Wherever a registration needs a person's name (domain
   registrant, payment card, later things like a Stripe account or a business filing), use
   Jamie's. Never Noah's or Jed's.
2. **Shared access.** This is only about the name on record. Noah, Jamie and Jed all keep full
   access: logins go in the shared **People only** 1Password vault, and recovery goes to the
   shared B3 Gmail, as for every B3 project.
3. **Nothing public links this business to B3.** Its own accounts, not B3's or Thesis Art's
   (Cloudflare, analytics, ad IDs, Stripe, contact email). No B3 entity name on the site, terms
   or privacy page. Keep this repo private. B3.md's rule 3 (keep the founders private) applies
   too. Ask before anything that would break this.

## Set up so far

| Thing | Status (Dec 10, 2026) |
| --- | --- |
| Gmail `ceocoachreview@gmail.com` | Created by Jamie. Recovery email: the shared B3 Gmail. Login in People only vault |
| Cloudflare account | Its own account (not Thesis Art's), signs in with Google as `ceocoachreview@gmail.com`. No separate Cloudflare 2-step; the Gmail's 2-step protects it |
| Domain `ceocoachreview.com` | Bought at Cloudflare Registrar Dec 10, registrant Jamie, Jamie's card, auto-renew on. Registrant-email verification must be clicked in that Gmail |
| GitHub repo | `b3-studios/ceo-coach-review` (private) |
| Claude Code project | "CEO Coach Review" |
| Cloud environment | `ceo-coach-review`, no variables yet |
| Slack channel | Not created yet |

Setup checklist: b3-studios/b3-ops issue #14.

## To-dos

GitHub Issues in this repo, with the labels in B3.md.
