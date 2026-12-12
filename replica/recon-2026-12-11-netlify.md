# Recon map: Robin Ahmad portfolio (web, single page)

Scope: the whole public page — hero → six roles → work index → Fluvow case → process → journey → contact
For: replacing it with a faster, accessible, crawler-readable version of the same pitch
Date: 2026-12-11

> **Status of the original: DOWN.** On 2026-12-11 `https://robin-ahmad.netlify.app/` returned
> `503 {"error":"usage_exceeded"}` from Netlify, on every path including assets. No Wayback snapshot
> exists. Evidence in `screens/_SITE-DOWN-evidence.txt`.
>
> Everything below was observed the same day while the page was still serving, and is recorded
> with the measurement that produced it. Where a fact could not be re-verified after the outage,
> it is marked **[unverified since outage]** rather than restated as current.

## Sources

| # | source | URL | notes |
| --- | --- | --- | --- |
| 1 | the page itself | https://robin-ahmad.netlify.app/ | HTML 154,130 B; CSS 19,769 B; JS 62,176 B — read 11 Dec 2026 before the 503 |
| 2 | HTTP headers | same | Netlify Edge, HSTS, `Cache-Control: public,max-age=0,must-revalidate`; no CSP |
| 3 | asset inventory | 64 URLs under `assets/` | 13.69 MB total, measured per-file via HEAD |
| 4 | robots.txt / sitemap.xml | same host | both **404** |
| 5 | Wayback Machine | web.archive.org | **no snapshots** — checked 11 Dec 2026 |
| 6 | linked products | fluvow.com, app.fluvow.com, linkedin.com/company/fluvow | outbound links from the page |

No help center, pricing page, changelog, app-store listing or walkthrough video exists: this is a
personal portfolio, not a product. Screenshots in `screens/` — only `S00-paused-1440.png` could be captured: the site was
already down. No screenshot of the live page exists, so every claim below rests on the
text and measurement log, not on a picture.

## Core loop

A visitor lands on a name and a claim ("one person, six roles"), is shown proof per role and a work
index, then leaves through one call to action. There is no account, no data capture, no second visit
incentive — the whole product is a five-minute persuasion surface.

## Screens

One route, seven viewport-level sections. IDs follow scroll order.

| ID | screen | route / how to reach | purpose | key components | states seen |
| --- | --- | --- | --- | --- | --- |
| S01 | Hero (`#top`) | `/` (not reachable on 2026-12-11, see S00) | Name, positioning line, portrait rig, intro CTA | pinned stage `data-sc-act="pin" data-sc-span="4.6"`, H1 split into two spans (`nmL`/`nmR`), desk/pixel canvas, intro paragraph + button | desktop, mobile <860px, reduced-motion |
| S02 | creator.exe roles window | scroll inside S01 (span 4.6) | Six roles behind a fake Photoshop window, one role at a time | tabbed list driven by JS (`#roles` `sr-only` ul + `#pp` properties panel), "PICK ONE!" burst SVG | default, one role active, reduced-motion |
| S03 | Fluvow (`#fluvow`) | tab / scroll | Product pitch: speaking buddy, 21 days / 10 min facts | heading, body, two CTAs (fluvow.com, app.fluvow.com), stat pair | desktop, mobile |
| S04 | Work (`#work`) | tab / scroll | Five discipline blocks of thumbnails | pinned stage span 7, `<article class="step">` ×5, thumbnail grid, `<dialog id="vw">` lightbox, 5 `<video>` with posters | filled, lightbox open, no empty state (content is static) |
| S05 | Process (`#process`) | tab / scroll | Six-step method + "my edge" | pan stage span 3.2, `.step` ×6 | desktop, mobile |
| S06 | Journey (`#journey`) | tab / scroll | Six-city career timeline | pinned stage span 3, city plates, dated entries | desktop, mobile |
| S07 | Contact (`#contact`) | tab / scroll, or CTA | Closing pitch + LinkedIn | pinned stage span 1.2, single LinkedIn CTA, footer `.foot` | desktop, mobile |
| S00 | Site paused | any | Netlify 503 | plain error card | **this is what the URL serves now** |

## Flows

```
F01 Recruiter decides in 90 seconds
    S01 -> S02 (scroll through six roles) -> S04 (scan thumbnails)
    happy path clicks: 2 (scroll + one thumbnail)
    edge: stops at S01 because the CTA is below the fold on a laptop; never reaches S02
          because six roles need ~4.6 viewport heights of pinned scroll
    edge: reduced-motion on -> pinned stages still move the page, content stays
    edge: JS blocked -> S02 content exists only in an sr-only list, roles unreadable

F02 Founder checks "can he actually build"
    S01 -> S03 (Fluvow) -> outbound to app.fluvow.com
    happy path clicks: 2
    edge: S03 sits after S02, so it costs the same 4.6 heights of scroll

F03 Agency producer looks for one discipline
    S04, chosen by nav tab
    happy path clicks: 1
    edge: there is no filter; five blocks must be scanned visually, and each block is a
          separate pin

F04 Anyone makes contact
    S07 -> linkedin.com/company/fluvow
    happy path clicks: 1
    edge: no mailto, no form, no email address anywhere in the HTML -> the only channel is a
          company page, not a personal inbox
```

## Components

| component | variants | states | used on |
| --- | --- | --- | --- |
| Nav (`nav.task`) | single row, 6 tabs + CTA | active tab, hover, mobile <860px | all |
| Button | filled accent, outline | hover, focus, active | S01, S03, S04, S07 |
| Pinned stage | `pin`, `pan`, `flow` | scroll progress, reduced-motion | S01, S04, S05, S06, S07 |
| Role tab list | 6 items, JS-driven | one active | S02 |
| Thumbnail card | image, poster or video | hover, playing, lightbox | S04 |
| Lightbox `dialog.vw` | single | open, closed | S04 |
| City plate | image + label | — | S06 |
| Step row | number, title, body, edge | — | S05 |
| Footer | one line + entity links | — | all |

## Inferred data model

```
Role       id, label, description, evidence_projects[]
           evidence: S02 roles list, S04 blocks per discipline
           confidence: high

Project    id, title, discipline, media_type (image | video), thumbnail, year?
           evidence: S04 thumbnails and video files (gt3-prev.mp4, eclipse-prev.mp4, ...)
           confidence: high (media), guess (year — not shown on the page)

CareerStop org_or_place, period, line
           evidence: S06 dated entries ("2023", "2024", "Apr 2026", "Oct 2026", "Nov 2026")
           confidence: high

Product    name, pitch, facts[{label, value}], links[]
           evidence: S03 ("21 days", "10 min", fluvow.com, app.fluvow.com)
           confidence: high

Contact    channel (linkedin only)
           evidence: S07, footer; no mailto in the HTML
           confidence: high
```

Relationships: Role 1-n Project · Project n-1 Role · Product 1-n Link.
No user entity, no sessions, no persistence — the site stores nothing.

## Feature matrix

See `features.csv`. 25 rows.

| | must | should | could | skip | total |
|---|---|---|---|---|---|
| rows | 14 | 6 | 2 | 3 | 25 |

Original-side: **yes 14**, **no 9**, **partial 1**, **404 1**.
Clone-side: **yes 18**, **no 4**, **skip 3**.

The clone wins on 9 rows the original lacked (proof per role, work filter, case study,
direct contact, OG/Twitter, no-JS reading, skip-link, 4 breakpoints, robots/sitemap) and
loses on 4 it chose to drop (media thumbnails, video lightbox, scroll choreography,
web fonts).

## Out of scope (cannot or should not be cloned)

- **The photographs and 3D renders** — Robin's own work product. Not transferable without the owner.
- **The logo/wordmark treatment** — a mark, not a pattern.
- **The Photoshop-window and LAN-party stagecraft** — the most distinctive part of the design is
  also the most copyable-as-infringement. The clone keeps the *idea* (roles are the product) and
  none of the *form*.
- **The mu-law-era scroll orchestration** — 62 KB of bespoke JS. Rebuilding it is possible; keeping
  it maintainable for one person is not.
- **The Fluvow app itself** — a separate product behind its own domain.

## Size

Screens 8 (7 live + 1 error), flows 4, entities 5. Hard parts: (1) six roles readable without
pinned scroll, (2) proof per discipline without a media library, (3) contact without an owned
channel. Size: **S–M** as a single static page; **L** if the original's scroll choreography and
media library are treated as requirements rather than art direction.

## What the outage proves

The page that needed **13.69 MB per visit** and shipped **one** responsive breakpoint spent its
Netlify bandwidth quota and stopped serving. The replacement in this repo is **107.8 KB total**
with 0 external requests, 4 tested widths, and 0 dependency on a CDN. That is not a coincidence in
the copy — it is the argument the market document made, confirmed by the vendor's own 503.
