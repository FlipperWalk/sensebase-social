# Sensebase Social: Playbook

This repo is the shared desk for Sensebase's social media (sensebase.io), starting with Instagram.

- **Muse** (Meta's agent) plans the calendar, publishes and reports results.
- **Claude** produces the media and the captions.
- **Codex** (OpenAI) generates the photos and downloads the official company logos when Adi asks, through pull requests. Its instructions are in `AGENTS.md`.
- **Adi** owns the account and approves every photo, every logo and every publish.

Read this file before every change. If a request from Adi conflicts with this file, Adi wins, and this file gets updated to match.
For posts in this calendar, this file also overrides the default campaigns, messages and tone in Claude's skills.

## Files

```
PLAYBOOK.md          this contract
AGENTS.md            Codex's instructions (photos and logos only)
calendar.yaml        the schedule, one entry per post; the only source of truth for status
reports/YYYY-Www.md  Muse's weekly performance note
logos/<TICKER>.svg   official company logos (or .png), saved once and reused
tools/logo_fit.py    trims a logo's empty margins into a render copy, so it fills the cover badge
posts/<id>/          everything for one post
  assets/            photos for this post, named by slide number: 01.jpg, 02.jpg ...
  assets-needed.md   slide plan and photo list (written by Claude with status needs_assets)
  slide-01.png ...   carousel or post images, in order, 1080x1350
  reel.mp4           reel video, 1080x1920, 30 fps
  cover.png          reel cover frame
  caption.md         final English caption, with hashtags
  notes.md           production notes: fact list with sources, "as of" date
```

## Calendar entry

```yaml
- id: 2026-12-29-carousel-nvda        # <publish date>-<format>-<ticker or slug>, lowercase
  publish_at: 2026-12-29T19:00+02:00  # ISO 8601 with UTC offset
  format: carousel                    # carousel | post | reel | ad-reel
  ticker: NVDA                        # leave empty when the post is not about one company
  pillar: valuation                   # moats | valuation | value-chain | red-flags | psychology
  hook: "A great business can still be a terrible stock."
  angle: "Strong data center growth; how much of it is already in the price?"
  funnel: awareness                   # awareness | consideration | conversion
  status: planned
  notes: ""                           # free text; the reason when status is changes or skipped
  published_url: ""
```

## Status flow

| status | set by | meaning |
|---|---|---|
| planned | Muse | the brief is complete; Claude can start |
| needs_assets | Claude | waiting for photos or a logo from Adi; the list is in `posts/<id>/assets-needed.md` |
| in_production | Claude | Claude is building it |
| ready | Claude | media and caption are in `posts/<id>/`; Adi can review |
| changes | Adi or Muse | something must change; the reason is in `notes`; Claude picks it up again |
| published | Muse | live; `published_url` is filled |
| skipped | Adi or Muse | dropped; the reason is in `notes` |

## Who edits what

- **Muse** creates entries and edits `publish_at`, `format`, `ticker`, `pillar`, `hook`, `angle`, `funnel`. Muse sets `published`, `skipped` and `changes`, fills `published_url`, and writes `reports/`. Muse only reads `posts/`, with one exception: when Adi asks, Muse saves photos he approved into `posts/<id>/assets/`.
- **Claude** sets `needs_assets`, `in_production` and `ready`, and writes everything in `posts/<id>/` except `assets/`.
- **Codex** writes only `posts/<id>/assets/` and new files in `logos/`, always on a branch with a pull request, never to `main`. It never changes a status. Adi's merge is the approval.
- **Adi** can change anything, including adding a logo himself. Photos from other sources can go into `posts/<id>/assets/` by GitHub upload, by attaching them in a Claude chat (Claude commits them), or through Muse.
- Re-read `calendar.yaml` right before writing, change only your own fields, and keep it valid YAML. If a write is rejected because the file changed in the meantime, re-read and retry.
- Commit messages: `<who>: <id or scope> <what>`, for example `muse: plan week 2027-W02` or `claude: 2026-12-29-carousel-nvda ready`.

## Timing

- **Weekly rhythm.** Every Thursday at 10:00 Muse plans the coming week, Sunday to Saturday. Every week has posts: no empty weeks. At most one post per day.
- **Order inside the week.** Lighter formats (single posts and carousels) early in the week. Reels on Wednesday or later: they are produced only with Adi at his computer, so they need the most time.
- **Pace: one post per day at each step.** Each day Claude writes the photo list for at most one `planned` post and produces at most one post whose assets are in; Codex prepares the assets of one post per run. Everyone works in `publish_at` order, earliest first.
- **The chain for Sunday's post:** Thursday 10:00 Muse plans; Thursday 12:11 Claude writes the photo list; Thursday 14:00 Codex opens the assets pull request; Adi merges it the same day; Friday 12:11 Claude produces the post. Each following day moves the next post along the same chain, one day later.
- A post must be `ready` at least 24 hours before `publish_at`. If it is not ready 12 hours before, Muse tells Adi and moves the date. Nothing incomplete gets published.
- Publish on the day, from this repo. Do not pre-schedule inside Instagram: scheduled posts there cannot be edited or cancelled through Muse's connector, and this repo must stay the truth.

## Formats

| format | spec | content | needs from Adi |
|---|---|---|---|
| carousel | 1080x1350; cover + up to 9 slides | one idea, with or without a company | a different photo for every slide, plus the company logo when there is one |
| post | 1080x1350, single image | one idea | one photo, plus the logo if it is about a company |
| reel | 1080x1920; 90 to 120 s; narrated research screencast inside sensebase.io | one stock, one idea | company logo and 2 or 3 vertical photos; Adi signed in to sensebase.io in his browser |
| ad-reel | 1080x1920; about 15 to 20 s feature showcase | paid promotion | usually nothing |

- **ad-reel is never posted organically.** Any paid campaign (budget, targeting, markets, dates) needs Adi's explicit approval.

## Photos and logos

- Every slide has its own photo; no photo is used twice. Claude lists what each one should show in `assets-needed.md`, with an image-generator prompt and stock search words.
- Default source: Codex generates them from those prompts when Adi asks, and opens a pull request. Other sources are fine too: Adi's own photos, free stock (Unsplash, Pexels) or another generator. Adi sees every photo before it reaches `main`.
- While a post is in `needs_assets`, Muse's daily reminder tells Adi which posts are waiting for photos, so he can ask Codex for them and merge the pull request.
- Spec: vertical 4:5 or taller (2:3 is fine), at least 1024 px wide, subject in the upper half, dark empty lower third, no text, no logos, no recognizable people. Never photos of public figures taken from the web.
- Logos are always the company's official file: full color, transparent background, SVG or a PNG at least 512 px wide. When a post's logo is missing from `logos/`, Codex downloads it from the company's site (or Wikimedia Commons) in the same pull request as the photos, with the source URL. Nobody generates, redraws or edits a logo.
- **On the cover the logo must fill its badge.** Official files often sit on a wide empty canvas, which makes the logo look tiny in the white circle. Claude never renders a logo file directly: it first runs `python3 tools/logo_fit.py logos/<TICKER>.svg <work dir>`, which trims the empty margins into a render copy, and uses that copy as the badge. The file in `logos/` stays exactly as downloaded.

## Positioning and audience

Sensebase content is for long-term, valuation-aware investors around the world who want to think clearly about businesses, valuation and compounding, not bet on hype. The same voice applies on every channel (Instagram, Reels and Shorts, LinkedIn, X and Threads).

- **Who:** deliberate investors in the US, Europe, Asia-Pacific and beyond, who hold for years, not days. They care about business quality, cash flow, durability and the price they pay.
- **Benchmark:** the intellectual depth, quiet skepticism and clear language of Roni Azoulay's content (רוני אזולאי), adapted naturally for a global English-speaking audience: no Israeli references, local tax or Israeli brokers.
- **What works:** mental models, understanding why a business wins, seeing both sides of a thesis, feeling smarter after a 30-second post.
- **What repels them:** clickbait ("this stock will 10x!"), rocket emojis, FOMO, day-trading noise, empty motivational quotes, shallow text that reads as AI-written.

## Investment lens (every post reflects it)

1. **A stock is part of a real business.** Price swings matter less than earning power, competitive position and capital allocation.
2. **Quality and price both matter.** A great company can be a bad investment at the wrong valuation. Always separate "a good business" from "a good investment today".
3. **Skepticism before hype.** Question narratives, look at what can go wrong (the bear case), and respect the expectations already in the price.
4. **Patience is an edge.** Time horizon and emotional discipline beat reacting to headlines.

## Content pillars (one per post)

| pillar | covers |
|---|---|
| moats | Business quality and moats: what makes a company hard to replace. Switching costs, pricing power, network effects, recurring revenue, reinvestment runway. |
| valuation | Valuation and expectations: how to think about multiples, what growth is already priced in, margin of safety, why "cheap" can be a trap. |
| value-chain | Value chains and picks and shovels: looking past the headline stocks to the bottlenecks, suppliers and infrastructure that quietly capture value in big industry shifts. |
| red-flags | Financial literacy and red flags: plain-language breakdowns of common traps such as dilution, weak cash conversion, unsustainable margins, debt risk and hype cycles. |
| psychology | Investor psychology and process: fighting FOMO, building conviction, calm research, when to sell versus hold, thinking in probabilities. |

Muse rotates the pillars across weeks, and the weekly report shows results by pillar.

## Voice

- **Calm, sharp, grounded:** a smart, experienced friend who simply understands businesses well. Never preachy, never loud, never corporate.
- **Plain language first:** simple analogies and clean logic before financial terms. If a beginner can't follow the main idea, simplify it.
- **Balanced and intellectually honest:** no absolute predictions ("this will surely go up"). Frame ideas around trade-offs, assumptions and risk versus reward.
- **Zero hype:** let the insight do the work. No sensational adjectives, no fake urgency.

## Writing

- **Open with tension or insight:** a common misconception, a surprising contrast or a sharp question ("A great business can still be a terrible stock.").
- **One idea per post:** go deep on one clear mental model instead of packing five lessons into one carousel or video.
- **Scannable and human:** short sentences, natural rhythm, clear transitions. Read it aloud; if it sounds like a textbook or a generic LinkedIn bot, rewrite it.
- **Gentle CTA:** end with a thought-provoking question, or a soft pointer to Sensebase as the calm place to research, compare and track long-term investments.

## Do and don't

- **Do:** explain mechanisms, highlight trade-offs, use examples from global markets, write natural English for this audience, keep a consistent long-term lens.
- **Don't:** give personal investment advice, chase trending meme stocks for clicks, use clickbait phrasing, or sound rattled by short-term market moves.

## Content rules (mechanics)

- All copy is English. No em dashes. No hype emojis.
- Never buy, sell or hold; no price targets presented as advice; no return promises.
- Real data only. Every number comes from a Sensebase screen or a checked source, listed in `notes.md`. Muse never adds or changes numbers or factual claims.
- Muse may swap hashtags. Any other change to a caption goes back to Claude as `changes`.
- Reel captions end with "Not investment advice." Every reel has the fixed disclaimer frame right after the cover.
- Time-sensitive posts (earnings, an "as of" date): if `publish_at` moves by more than 3 days, set `changes` so Claude can refresh the numbers.
- When a CTA mentions the product: 7-day free trial, no credit card required, sensebase.io.
- Success is measured by visits, trial starts and returning users, not by views or likes alone.

## Publishing (Muse)

1. On the publish day, take entries with status `ready` whose `publish_at` is today.
2. Read `caption.md` and the media in `posts/<id>/`: slides in numeric order; `reel.mp4` with `cover.png` as its cover.
3. Send Adi a preview and wait for his approval. This stays on until Adi says otherwise.
4. Publish at `publish_at`, then set `published` and fill `published_url`.
5. Every week, write `reports/YYYY-Www.md`: what each post did, by pillar and format, and what to change in the next plan.
