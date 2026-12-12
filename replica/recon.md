# Recon map: Robin Ahmad Portfolio v2 (web, single page)

Scope: the whole public page — hero → creator.exe six roles → Fluvow → selected work → process → journey → contact
For: a rebuild that keeps the six-role proof and drops the payload
Date: 2026-12-12
URL: https://robin-ahmad.pages.dev/ (the netlify.app host still returns `503 usage_exceeded`)

## Sources

| # | source | URL | notes |
| --- | --- | --- | --- |
| 1 | the page | https://robin-ahmad.pages.dev/ | HTML 121,530 B; inline `<style>` 49,548 B; `scrollcraft.css` 19,769 B; `scrollcraft.js` 62,176 B; second inline script 36,610 B |
| 2 | HTTP headers | same | Cloudflare, `Cache-Control: public, max-age=0, must-revalidate`, **no CSP, no HSTS**, `Access-Control-Allow-Origin: *` |
| 3 | asset inventory | 58 files under `assets/` | **13.36 MB total**, measured per-file with a full GET (no `Content-Length` is sent — everything is chunked) |
| 4 | robots.txt / sitemap.xml | same host | both **soft-404**: HTTP 200, `Content-Type: text/html`, body = the homepage |
| 5 | og.png / favicon.ico | same host | same soft-404 — **no social image and no favicon exist** |
| 6 | linked products | fluvow.com, app.fluvow.com, linkedin.com/company/fluvow | outbound links in the page |
| 7 | previous version | https://robin-ahmad.netlify.app/ | 2026-12-11: 154,130 B, dark theme, 13.69 MB — now 503. Archived as `recon-2026-12-11-netlify.md` |

No help centre, pricing, changelog or store listing exists: this is a personal portfolio, not a product.
Screenshots: `screens/D01-top`, `D02-fluvow`, `D02-roles`, `D03-work`, `D04-process`, `D05-journey`,
`D06-contact`, `D07-lightbox`, `M-top`, `M-work` — captured 2026-12-12 at 1440×900 and 390×844.

## Core loop

A visitor lands on a name, a face and one sentence, watches six roles fold out of a fake Photoshop
window, browses five folders of work, and leaves through LinkedIn. No account, no form, no data
capture — a five-minute persuasion surface with one outbound channel.

## Screens

One route, seven viewport-level sections. Geometry measured at 1440×900; document height 17,198 px.

| ID | screen | route / how to reach | purpose | key components | states seen |
| --- | --- | --- | --- | --- | --- |
| S01 | Hero `#top` | `/` | Name, face, positioning, primary CTA | pin stage `data-sc-act="pin"` span 4.6 → **4,140 px tall**; pixel-block canvas; lanyard badge; floating stickers; dock nav | desktop, mobile 390, reduced-motion |
| S02 | creator.exe `#exe` | scroll inside S01, ~2.6 viewports down | Six roles inside a Photoshop clone | window chrome, menu bar, tool rail, `roles.psd` artboard, 6 hotspots built by JS from `ROLES`, properties panel `#pp`, "PICK ONE!" burst | default, role selected (panel swaps title/body/tags), mobile |
| S03 | Fluvow `#fluvow` | nav tab / scroll | Product pitch + phone carousel | `data-sc-act="flow"` (1,569 px), autoplaying screen carousel `#fxA/#fxB`, prev / pause / next buttons, 5 phone screens | autoplaying, paused, mobile |
| S04 | Selected work `#work` | nav tab / scroll | Five folders of thumbnails | pin stage span 7 → **6,300 px tall**, folder-stack art, 5 `data-j` tabs, 15 `data-src` open buttons, `<dialog id="vw">` lightbox | desktop, lightbox open (video + caption), tab switched, mobile |
| S05 | Process `#process` | nav tab / scroll | Six-step method | pan stage span 3.2 (2,880 px), horizontal rail, 6 `.step` articles, one "MY EDGE" line each | desktop, mobile |
| S06 | Journey `#journey` | nav tab / scroll | Career timeline | `flow` (1,229 px, **no longer pinned** — changed from v1), SVG route `#trksvg`, dated milestones, face marker | desktop, mobile |
| S07 | Contact `#contact` | nav tab / CTA | Closing ask | pin stage span 1.2 (1,080 px), `work-with-me.exe` window, LinkedIn CTA, fluvow.com, footer | desktop, mobile |
| — | Error | any unknown path | — | Cloudflare returns the homepage for every unknown path; there is no 404 state anywhere | soft-404 |

## Flows

```
F01 Recruiter decides in 90 seconds
    S01 -> S02 (six roles) -> S04 (five folders)
    happy path clicks: 2 (one scroll, one folder tab)
    edge: S02 sits 2.6 viewports into a 4,140 px pinned hero — a fast scroller skips it entirely
    edge: hotspots are JS-built; with JS off only the default role's text exists
    edge: reduced-motion keeps the pin, so scroll distance is unchanged

F02 Founder checks "can he actually build"
    S01 -> S03 (Fluvow) -> app.fluvow.com
    happy path clicks: 2
    edge: the carousel autoplays; pause is the only way to stop it

F03 Producer looks for one discipline
    S04 -> tab data-j=n -> tile -> dialog
    happy path clicks: 3
    edge: tabs are numbered in the DOM (data-j="0..4"); the label is cosmetic
    edge: the lightbox plays an 18-second mp4 with no captions and no transcript

F04 Anyone makes contact
    S07 -> linkedin.com/company/fluvow
    happy path clicks: 1
    edge: zero mailto in 121,530 B of HTML — a company page is the only channel
```

## Components

| component | variants | states | used on |
| --- | --- | --- | --- |
| Dock nav | floating pill, 7 items + CTA | active tab (blue fill), hover, mobile overflow | all |
| Button `.btn` | lime filled, white outline | hover, focus (`--focus` blue), active | S01, S03, S04, S07 |
| Window chrome | creator.exe, roles.psd, work-with-me.exe | static | S02, S04, S07 |
| Role hotspot `.ico` | 6 objects, `aria-pressed` | default, selected, focus | S02 |
| Properties panel | title, body, tag list | swaps per role | S02 |
| Folder art | stacked folder + peeking cards | static | S04 |
| Work tab `data-j` | 5 | active | S04 |
| Lightbox `dialog.vw` | video or image | open, closed, playing | S04 |
| Step card `.step` | 6, numbered | in/out of view (`in` class) | S05 |
| Milestone row | date, title, body | active (highlighted card) | S06 |
| Pixel-block canvas | one, decorative | animated | S01 |

## Inferred data model

```
Role       id ('role-video'…), label, body, tags[], x, y
           evidence: inline `const ROLES` in index.html, 6 rows, consumed by #deskarea
           confidence: high

RoleAsset  id, box (w,h)
           evidence: `const DIM = {'role-video':[860,285], …}`
           confidence: high

WorkItem   id, title, media (webp | mp4), poster, caption, group (0..4)
           evidence: 15 `data-src` buttons, aria-labels, `<dialog id="vw">`
           confidence: high

Folder     index, label (Video & 3D animation, Content, Design & 3D,
           Writing & planning, Apps & websites)
           evidence: #wkTabs buttons data-j="0..4"
           confidence: high

Milestone  date_label ('Back then','2023','2024','Apr 2026','Oct 2026','Now'), title, body
           evidence: S06 markup
           confidence: high

ProcessStep n, title, body, edge
           evidence: S05 markup
           confidence: high

Contact    channel (LinkedIn only)
           evidence: S07; 0 mailto, 0 <form>, 0 <input>
           confidence: high
```

Relationships: Folder 1-n WorkItem · Role 1-n WorkItem (implicit, by folder) · 6 ordered ProcessSteps ·
6 ordered Milestones. No user entity, no persistence, no storage APIs.

## Feature matrix

See `features.csv` — 26 rows.

| | must | should | could | skip | total |
| --- | --- | --- | --- | --- | --- |
| rows | 13 | 7 | 3 | 3 | 26 |

Original-side: **yes 19**, **partial 2**, **no 4**, **soft-404 1**.
Clone-side (what `index.html` in this repo already ships): **yes 21**, **no 2**, **skip 3**.

Head-to-head: the clone wins 8 rows (direct contact, social metadata, crawler files, four tested
breakpoints, no-JS reading, skip-link, JSON-LD, payload), loses 3 (media thumbnails, lightbox video,
the Photoshop-window craft), ties the rest.

## Measured defects in v2

| # | Defect | Evidence |
| --- | --- | --- |
| 1 | Payload still enormous | 13.36 MB; the four full mp4s alone are 9.97 MB (`jawa.mp4` 4.21 MB, `reel.mp4` 3.05 MB, `gt3.mp4` 1.23 MB, `eclipse.mp4` 1.02 MB) |
| 2 | No social metadata | zero `og:*`, zero `twitter:*`, no `canonical`, no JSON-LD |
| 3 | No crawler files | `robots.txt` and `sitemap.xml` both soft-404 (200 + `text/html`) |
| 4 | No social image, no favicon | `og.png` and `favicon.ico` both soft-404 |
| 5 | Videos have no captions | 5 `<video>`, 0 `<track>` |
| 6 | No skip-link | absent |
| 7 | Contact is LinkedIn-only | 0 `mailto:`, 0 `<form>`, 0 `<input>` |
| 8 | Only max-width breakpoints | 1160, 860, 760 — nothing tested between 391 and 759 |
| 9 | Horizontal overflow at 390 | 9 elements report `right > innerWidth` (`a`, `div.desk`, `button` ×2, `div.rail`, `article.step`); the document hides it |
| 10 | Pinned scroll dominates | hero 4,140 + work 6,300 = 10,440 px of 17,198 px = **61% of the page is scroll-jacked** |
| 11 | Third-party fonts | Archivo + Geist + Plus Jakarta Sans from `fonts.googleapis.com`; `Instrument Sans` still declared in `scrollcraft.css` and never loaded |
| 12 | Security headers absent | no CSP; `Access-Control-Allow-Origin: *` on an HTML document |
| 13 | The only live region is off | `aria-live="off"` |

## What cannot or should not be cloned

- **Photographs and renders** — Robin's face, desk, car renders, character models. Also the largest
  single reason a real clone cannot shrink the payload: the weight is the work.
- **Logo, lanyard badge, sticker set** — brand marks, not patterns.
- **The Photoshop-window and `.exe` stagecraft** — take the idea (roles are the product, work lives in
  folders), not the pixels.
- **The 62 KB scroll engine** — rebuildable; maintainable by one person, not.
- **The Fluvow product** — a separate app on its own domain.
- **Third-party likenesses** — Lily and client faces.

## Size

Screens 8 (7 live + soft-404), flows 4, entities 6. Hard parts: (1) six roles readable without 4.6
viewports of pinned scroll, (2) proof per discipline with no licensed media library, (3) contact
without an owned channel. Size: **S–M** as a static page; **L–XL** if the scroll choreography, media
library and renders are requirements.

## Delta against 2026-12-11 (netlify version)

| | v1 | v2 |
| --- | --- | --- |
| HTML | 154,130 B | 121,530 B (−21%) |
| Assets | 13.69 MB / 64 files | 13.36 MB / 58 files (−2.4%) |
| Theme | dark `#08090b` | light `#EEF1F8` + blue / navy / pink / lime |
| Breakpoints | 1 (860) | 3 (1160, 860, 760) |
| Journey | pinned | **flow** — fixed |
| Fonts | 3 families | 3 families — unchanged |
| og / canonical / JSON-LD | none | none |
| robots / sitemap | 404 | soft-404 |
| mailto | none | none |
| `<track>` | 0 of 5 | 0 of 5 |
| Skip-link | none | none |

The redesign changed the skin and one scroll behaviour. Every accessibility, metadata and payload
finding from v1 is still open.
