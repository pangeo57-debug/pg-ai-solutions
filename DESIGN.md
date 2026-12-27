# PG AI Solutions: design system

**Direction: show it working.** Every service on the home page carries something the visitor can use or open.
The hero is a street map. The PG mark draws itself, turns into a route, and the route is improved until it is the shortest one. Visitors tap to add or remove stops and it solves again.

Owner's decisions that stand (November and December 2026):
four services (websites, AI agents, SEO, apps); short texts and large type; the PG mark shows for about a second and then becomes a route along streets; no distance numbers, no statistics strip and no phones in the hero; no week-by-week estimates; no em dashes; projects are RoutePal, Cash Flow and MathDecoded only; on 27 December 2026: sample sites, things to try, a request list and four guides, with no prices of ours anywhere.

Copy follows `.claude/skills/human-writing` and `.claude/skills/avoid-ai-slop`. Examples are labelled as examples.

---

## Color (dark + light)

Dark is the default design. Light follows the device (`prefers-color-scheme: light`) or the header toggle (`.theme`, stored in `localStorage` as `pg-theme`, applied before paint by an inline script in `<head>`). `theme-color` is `#06080F` in dark and `#FFFFFF` in light.

**Light values** (same names, set on `:root[data-theme="light"]`): `--bg #FFFFFF`, `--bg2 #F3F6FA`, `--bg3 #E9EFF5`, `--line #DCE5ED`, `--line2 #A9BCCA`, `--ink #0B1A26`, `--mute #4A6072`, `--sky-ink #046E95`, `--pink-ink #A82470`, `--ok #0E7F47`, `--street #D3DEE7`, `--avenue #E8EEF3`. The canvas reads the same names, so it follows the theme.

**Dark values:**

| Token | Value | Role |
|---|---|---|
| `--bg` | `#06080F` | Page background |
| `--bg2` | `#0C111D` | Alternate sections, inputs, search preview |
| `--bg3` | `#131A29` | Spare step above `--bg2` |
| `--line` | `#1C2436` | Hairlines |
| `--line2` | `#3A465F` | Stronger borders (inputs, language switch) |
| `--ink` | `#EEF1F7` | Headings and body text (17.7:1 on `--bg`) |
| `--mute` | `#A3ACBF` | Secondary text (8.8:1) |
| `--sky` | `#0593C6` | Brand blue: logo, route start |
| `--sky-ink` | `#3FB8EA` | Blue for text: numbers, search title, focus ring (8.8:1) |
| `--pink` | `#D83995` | Brand pink: route end |
| `--pink-ink` | `#EE6DB5` | Warnings and errors (7.1:1) |
| `--ok` | `#2FD27A` | Success messages |
| `--grad-text` | `#3FB8EA → #EE6DB5` | The route gradient (`#0593C6` to `#D83995`) lifted for legibility when used on text |
| `--street`, `--avenue` | `#20293C`, `#141B2A` | Streets on the map |

Rules:
- The gradient means "route". It is used on the map route, the logo and one phrase in the home headline. Nowhere else.
- Primary action: `--ink` background, `--bg` text.
- No glass, glow blobs or shadows. Hairlines and space separate things, not boxes.

## Typography

Manrope 400 to 800, self-hosted, for everything. No monospace labels and no uppercase eyebrows.
Body text is 18px. Nothing a visitor has to read is under 15px.

| Style | Size | Weight | Tracking |
|---|---|---|---|
| `.h1` | `clamp(2.35rem, 4.7vw, 4.2rem)` | 800 | -0.04em |
| `.h2` | `clamp(1.9rem, 3.2vw, 2.9rem)` | 800 | -0.035em |
| `.h3` | `1.3rem` | 700 | -0.015em |
| `.lead` | `clamp(1.12rem, 1.4vw, 1.25rem)` | 400 | 0 |

## Layout

Content width 1240px, side gutter 20px. Section padding `--sec`. Everything is left-aligned.
Home rows are 5/7: the words on the left, the working example on the right. Below 900px they stack.
Radius: 12px for buttons and images, 8px for inputs.

## The map (`assets/map.js`)

- Streets are a generated city grid, not a real map of Patras. Do not caption it as Patras.
- `.map.live` (home) is interactive: tap a street corner to add a stop, tap a stop to remove it, "New stops" starts over. 13 stops at most.
- Sequence: PG draws in 0.45s, holds until about 1s, becomes a route in random order, then each improvement moves the line once. The last step is the exact shortest open route from the blue start.
- `.map.still` (inner page headers, 900px and up) shows one solved route.
- It stops when it is off screen. With reduced motion only the solved route is shown.
- No canvas `filter`: Safari does not support it.

## Home page examples

- Websites: a real screenshot of MathDecoded.
- AI agents: three fixed messages and the steps an agent takes. No live model. The third one shows the agent handing over to a person.
- SEO: a search result preview from what the visitor types. It runs in the browser and sends nothing.
- Apps: RoutePal's own example week, before and after.

## Samples, things to try, guides

- Six made-up businesses (`scripts/samples/*.html`, texts in Greek, `en.txt` for English). They are samples, never projects: the page says so in its first lines, every sample carries a black bar that says the business is made up, they are `noindex`, out of the sitemap, and have no real phone link. Do not move them to Work.
- Each sample has its own colors and fonts on purpose. Fonts are open source and served from `assets/demo/fonts`. Photos of the samples: `node scripts/samples/shots.cjs`, after the build.
- Before and after: the "before" page is ours too, made for the comparison, and the page says it.
- Bookings, cart and QR menu run in the browser and send nothing (`assets/demos.js`, `assets/qr.js`). The euro amounts there belong to the made-up shops.
- The request list on Services writes a message the visitor can send to us or copy for someone else. It never shows a price or an estimate.
- Guides (`scripts/guides.py`) must hold whoever the reader chooses. No claim we cannot back, and anything about law or tax sends the reader to a professional.

## Motion

`--ease-out: cubic-bezier(.23,1,.32,1)`. Headline words rise in once. Buttons scale to .97 when pressed. Hover changes only where there is a mouse. Nothing fades in on scroll.

## Images

Real screenshots of our own work only, from the live apps with example data. Replace them when an app changes its look. The one exception is the Samples page, below.

## Do not

Stock photos, icon-on-top cards in threes, gradient text on section headings, invented numbers or testimonials, placeholder text on a public page.
