---
name: avoid-ai-slop
description: Keep copy and design from reading as AI-generated. Use when writing or editing site text (EN or EL), headlines, the hero, cards, feature lists, or when choosing fonts, gradients, frames, device mockups or layout. Also use to review a page for "AI slop" before publishing.
---

# Avoid AI slop

Slop is output that was never decided on: the default word, the default font, the default layout. Every item below is a place where a default sneaks in. When you catch one, replace it with a specific fact about PG AI Solutions, or delete it.

Text patterns come from Wikipedia's *Signs of AI writing* (en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), which tracks them with sources. Visual patterns are our own checklist, since Wikipedia covers prose only. Wikipedia itself says one sign proves nothing: the problem is a cluster, so fix clusters.

Pair with `DESIGN.md` (tokens and its "Do not" list) and the `seo` skill. Page text lives in `scripts/build.py`; rebuild after changes.

## 1. Copy

**Cut the puffery.** Stating that something "is important" or "has a legacy" is filler. Say what it does.
- Words that signal it: *testament, pivotal, crucial, vital, key (as adjective), landscape, tapestry, vibrant, rich, seamless, robust, cutting-edge, game-changing, unlock, elevate, empower, leverage, foster, enhance, showcase, underscore, highlight, delve, deep dive, meticulously, intricate, ever-evolving, in today's fast-paced world, nestled, in the heart of, commitment to*. The fashionable words shift every model generation, so judge the pattern, not just the list.
- "Stands as", "serves as", "boasts", "features", "offers a": write **is / has**. "We are in Patras", not "Our studio serves as a hub".
- Sentence-opening *Additionally, Moreover, Furthermore*: delete, or just start the next sentence.

**Negative parallelism.** Kill "not just X, but Y", "it's not X, it's Y", "no X, no Y, just Z", and "Y rather than X". They dramatise a misconception nobody held. Say Y.

**Rule of three.** Three adjectives or three short phrases, every time ("fast, reliable and affordable"), is the loudest tell. Use the number of items that is true. Two is fine. One is better. Four is fine if it is a real list.

**Superficial analysis.** Trailing "-ing" clauses that comment on the sentence: "…, highlighting our commitment to quality", "…, ensuring a seamless experience". Delete the clause.

**Vague authority.** "Studies show", "experts agree", "trusted by businesses everywhere". Name the client, the number, the date, or cut it. Examples must be labelled as examples until real (see `DESIGN.md`).

**Outline conclusions.** No "In summary", "Overall", "Looking ahead", no closing paragraph that restates the section, no "Challenges and future outlook" structure. Stop when the point is made.

**Style tells.** Title Case Headings (use sentence case). Bold sprinkled through paragraphs. Lists where every item starts with a **bold label:** then a sentence. Emoji bullets. Em dashes (—) used as punch: the house rule is no em dashes, use a comma, colon or full stop. Also note the reverse: newer models avoid dashes and write only short, even sentences of 8 to 20 words. Vary sentence length on purpose.

**Plain words win.** Humans write *used, tried, moved, wrote*; slop writes *utilized, attempted, relocated, authored*. Short concrete verbs, specific nouns, one idea per sentence.

**Greek copy.** The Wikipedia list is English, so these are our own observations. Do not translate English slop word for word. Watch for: "στον σημερινό ταχύτατα εξελισσόμενο κόσμο", "υψηλής ποιότητας λύσεις", "ολοκληρωμένες λύσεις", "αξιοποιήστε τη δύναμη του AI", "ανεβάστε το business σας στο επόμενο επίπεδο", "δεν είναι απλά Χ, είναι Υ", and stiff katharevousa-ish register ("διαθέτει", "παρέχει") where a normal verb works. Write the way a person in Patras would explain it to a shop owner.

**Chatbot leftovers.** "Certainly!", "I hope this helps", "As an AI", "[Your Company]", `lorem ipsum`, placeholder dates and URLs, `utm_source=chatgpt.com` on links. None may ship. Strip `utm_*` from every external link.

## 2. Design tells

Not one of these is wrong alone. Slop is when a page has five of them and nothing else.

- **Type.** Inter, Roboto, Poppins or system sans at default weights, used for everything. We use Manrope plus a mono for labels. Pick a face for a reason, keep two families at most, and give headings real size contrast and tight tracking. Never pair a display serif with a gradient.
- **Gradients.** Purple-to-blue or indigo-to-pink hero backgrounds, gradient text on every heading, blurred colour blobs behind content, glowing orbs. Our gradient is the route, at most one per viewport (`DESIGN.md`).
- **Triplets.** A row of three equal cards, each with an icon on top, a bold title and two lines of text. Also three pricing tiers with the middle one highlighted, three stats in a row, three testimonials. If you have three things, check they are really three, then give them different sizes and weights, or make it a list.
- **Cards and frames.** Everything in a rounded box with a border and a soft shadow, boxes nested in boxes, a coloured left border on callouts, glassmorphism. Let spacing and a hairline do the grouping. Fewer containers.
- **Bezels and mockups.** Generic floating browser windows with three traffic-light dots, perfect iPhone bezels with a fake notch around a Dribbble-style dashboard, tilted 3D screens with a reflection, chatbot bubbles with "Hi! How can I help?". Use real screenshots of real work. Our phone frames are a flat `--phone-b` frame around real app screens.
- **Icons.** Lucide or emoji icons as decoration above every heading, in a tinted rounded square. We use text arrows only.
- **Imagery.** Stock photos of smiling people at laptops, AI-rendered 3D blobs, robot hands, glowing brains, neural-network line art. Use our own artwork or nothing.
- **Layout.** Everything centred, one idea per full-height section, eyebrow pill + huge heading + subhead + two buttons + logo strip as the page skeleton, alternating image left/right. Left-align, vary the rhythm, let one section break the grid.
- **Filler sections.** Fake logo walls, "Trusted by 10,000+", 5-star rows, invented testimonials, "How it works: 1-2-3", a FAQ added for decoration, a closing CTA banner that repeats the hero. Only keep what we can prove.
- **Microcopy.** Buttons reading "Get started", "Learn more", "Unlock the power". Name the action: "Ask for a quote", "See the route app".
- **Motion.** Everything fading up on scroll with the same 0.6s ease, hover lift on every card, floating idle animations. Animate the one thing that explains something (see `animate` skill).

## 3. The hero

A hero earns the page by showing the product doing its job in one glance. Use this brief.

1. **One claim, concrete.** The H1 says what we do, for whom, where. Not a slogan, not a metaphor. Test: cover the logo and a stranger still knows what we sell. Max about 10 words.
2. **A proof, not a promise.** The visual is the real thing: our live route solver, a real app screen. Not a stock image, an abstract gradient or a mockup of a fake dashboard.
3. **One primary action,** named by its outcome, with at most one quiet secondary. No eyebrow pill unless it carries information (e.g. the live dot).
4. **Left-aligned, asymmetric.** Text on one side, proof on the other, or the proof running off the edge. No centred stack.
5. **Type does the work.** Large, tight, one weight jump. At most one emphasised phrase, and it earns it.
6. **No logo strip or rating row** unless the clients are real and named.
7. **Fast and robust.** Content visible without JS, no layout shift, works with `prefers-reduced-motion`, readable at 375px.
8. **Both languages.** Write the Greek H1 on its own terms. It may be a different length and a different sentence.

## 4. Review checklist

Run it on any page before it ships.

1. Read the page aloud. Mark every sentence you would not say to a customer.
2. Search the text for the word list above, and for ` — `, `not just`, `rather than`, `Additionally`, `utilize`, `seamless`.
3. Count triplets in the copy and in the layout. Each needs a reason.
4. Blur your eyes at the hero: is the shape distinctive, or could it be any SaaS site?
5. For each claim, can we show a fact, a client, a number, a date? If not, cut or label it as an example.
6. Check `DESIGN.md` "Do not" list.
7. Rebuild and validate: `python3 scripts/build.py && python3 scripts/validate_seo.py`.

When reporting a review, list the findings most important first, each with the offending line and a concrete rewrite, not a general note.
