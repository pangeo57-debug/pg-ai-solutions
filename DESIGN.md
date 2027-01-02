# PG AI Solutions: design system

**Direction: show the product, say one thing.** Every service and every project gets its own tile: a name, one line, one or two actions, and a large picture of the real thing. Few words, a lot of room, our own colours.

Owner's brief, 2 January 2027: shorter pages, fewer words, better first screens, easier on every device. The way Apple hands over a product: minimal but expensive. In the colours already chosen. No dead white pages.

Owner's decisions that still stand (November and December 2026): four services (websites, AI agents, SEO, apps); the PG mark shows for about a second and then becomes a route along streets; no distance numbers, no statistics strip and no phones in the home hero; no week-by-week estimates; no em dashes; projects are Oraroute, Cash Flow and MathDecoded only; no prices, no sample sites, no demo shop.

Copy follows `.claude/skills/human-writing` and `.claude/skills/avoid-ai-slop`. Examples are labelled as examples.

## Pages

| Page | First screen | Then |
|---|---|---|
| Home | The night city fills the screen, the words stand on it | Four tiles, one per service; contact sentence |
| Services | The sentence | Four names, one open at a time, its picture on the right; six questions; contact |
| Work | The sentence | Oraroute standing in the city; MathDecoded; Cash Flow; contact |
| Studio | The sentence | The city with a route of four stops, one over each step; contact |

Before adding a section, take one out. Heights at 1440 px when this was made: home 3100, services 2400, work 2750, studio 2030.

## Color

Night is the default for everyone. The switch in the header sets day and remembers it (`data-theme="light"`, `localStorage` `pg-theme`, applied before paint by the inline script in `<head>`). Day is sky blue, never white.

| Token | Night | Day | Role |
|---|---|---|---|
| `--bg` | `#06080F` | `#D5E3EF` | Page |
| `--bg2`, `--bg3` | `#0D1322`, `#151D31` | `#E6EFF7`, `#C4D6E6` | Fields, steps above the page |
| `--line`, `--line2` | `#1E2740`, `#46526F` | `#B5CADC`, `#7E9AB1` | Hairlines, borders |
| `--ink` | `#F2F5FA` | `#0A1824` | Text, main button |
| `--mute` | `#A3ACBF` | `#3D5265` | Second half of a heading, secondary text |
| `--sky`, `--sky-ink` | `#0593C6`, `#3FB8EA` | `#0593C6`, `#03597B` | Brand blue; blue for text |
| `--pink`, `--pink-ink` | `#D83995`, `#EE6DB5` | `#D83995`, `#941B62` | Brand pink; warnings |
| `--ok` | `#2FD27A` | `#0A6A3A` | Success |
| `--t-night`, `--t-sky`, `--t-pink` | | | Tile grounds. One hue each, darker where the words are |

- Sky and pink tiles are the same in both themes, with white text. Inside them `--ink`, `--mute` and `--bg` change, so buttons and links follow.
- On the home page sky is top left and pink is bottom right: blue to pink, the same way the route runs.
- The blue to pink gradient means "route". It is used on the route, the steps of a project on phones, and the PG mark. Nowhere else.

## Type

Manrope, self-hosted. Headings are all weight 600 with tight tracking (`-0.05em` for `.h1`, `-0.04em` for `.h2`). Nothing a visitor has to read is under 15px, except field labels (14px).
A heading has two parts: the name in `--ink`, then what it does in `--mute` on its own line (`two()` in `build.py`). That replaces the paragraph under it.

## Layout

- Tiles run to the edge of the screen with a 12px gap (10px on phones) and a 28px radius. Text columns are 1240px wide.
- Home tiles are 7/5 and then 5/7. On phones they stack, words first, picture after.
- Buttons are pills. One filled button in a group, the second is outlined.
- Services: `<details name="svc">`. The picture lives inside each one and is placed on the right half with CSS, so it works without scripts. `services.html#s3` opens the third.
- Under 900px the header keeps the logo, Contact and Menu. The menu is the same `<nav>`, shown as a full-screen popover.

## Contact

One sentence with gaps: what, for which business, name, email. Details and budget are behind "Add details" and are optional. A button with `data-want="n"` fills the first gap. It is the last thing on every page.

## The home city (`assets/map.js`)

- Streets are a generated grid, not a real map of Patras. Do not caption it as Patras.
- Tap a street corner to add a stop, tap a stop to remove it, "New stops" starts over. 13 stops at most. Stops stay on the right 43% of the screen, and on phones in the upper part, so that the route never crosses the title.
- Sequence: PG is written in about 2.8s (1.5s without the video), holds for half a second and becomes a line through the stops. That line fades while the search spreads from both ends. The spread is real: street distances from the two ends (Dijkstra), each street in the colour of the nearer end. Then the exact shortest route is drawn from both sides. A dot drives it and each stop answers when it passes.
- Layers in `.stage`, bottom to top: `ground-*`, the route canvas, `top-*` (buildings with transparency, so the route runs behind them), the stops canvas, and the opening video until it ends.
- The video is an extra. If the browser refuses autoplay, is slow (1.8s) or saves data, the canvas writes the mark. Nothing may depend on the video.
- `assets/city/`: `d` for screens over 900px (1920x1114), `p` for phones (1080x1108), each in `light` and `dark`. The street positions and the camera at the top of `map.js` belong to these pictures. The ground of the light pictures has the day page colour.
- It stops when it is off screen. With reduced motion only the solved route is shown. No canvas `filter`: Safari does not support it.

## Product pictures (`assets/work`)

Rendered in Blender from real screenshots of our own work with example data. The scripts are in `scripts/render`. Never draw a screen that does not exist.

| File | What | Ground |
|---|---|---|
| `sites-*` | MathDecoded on a laptop and a phone | transparent |
| `cash-*` | Cash Flow | transparent |
| `apps-el-*`, `apps-en-*` | Oraroute and Cash Flow | transparent |
| `oraroute-el-d`, `-p`, and `en` | Oraroute in the city, wide and for phones | night |
| `studio` | The route with four stops. They stand at 4.6%, 29.2%, 53.8% and 78.4% of the width, over the text columns | night |

When an app changes its look, take new screenshots and render again.

## Motion

`--ease-out: cubic-bezier(.23,1,.32,1)`. The title rises in once. While scrolling, the hero tucks in and becomes a tile, and products settle into place (CSS scroll timelines; older browsers show the end state). Buttons scale to .97 when pressed. Everything is off with reduced motion.

## Do not

White pages, stock photos, icon-on-top cards in threes, arrows after button text, small labels above headings, gradient text, invented numbers or testimonials, a second contact form, placeholder text on a public page.
