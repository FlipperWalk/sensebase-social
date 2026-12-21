# Sensebase Social: Playbook

This repo is the shared desk for the Sensebase Instagram account (sensebase.io).

- **Muse** (Meta's agent) plans the calendar, publishes to Instagram and reports results.
- **Claude** produces the media and the captions.
- **Adi** owns the account, supplies photos and logos, and approves every publish.

Read this file before every change. If a request from Adi conflicts with this file, Adi wins, and this file gets updated to match.

## Files

```
PLAYBOOK.md          this contract
calendar.yaml        the schedule, one entry per post; the only source of truth for status
reports/YYYY-Www.md  Muse's weekly performance note
logos/<TICKER>.svg   official company logos (or .png), saved once and reused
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
  ticker: NVDA                        # leave empty for brand posts
  campaign: 2                         # 1 to 7, see Campaigns
  hook: "You can be right about the company. And wrong about the stock."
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
| published | Muse | live on Instagram; `published_url` is filled |
| skipped | Adi or Muse | dropped; the reason is in `notes` |

## Who edits what

- **Muse** creates entries and edits `publish_at`, `format`, `ticker`, `campaign`, `hook`, `angle`, `funnel`. Muse sets `published`, `skipped` and `changes`, fills `published_url`, and writes `reports/`. Muse only reads `posts/`, with one exception: when Adi asks, Muse saves photos he approved into `posts/<id>/assets/`.
- **Claude** sets `needs_assets`, `in_production` and `ready`, and writes everything in `posts/<id>/` except `assets/`.
- **Adi** can change anything. Photos go into `posts/<id>/assets/` and logos into `logos/`: through Muse, by GitHub upload, or by attaching them in a Claude chat (Claude commits them).
- Re-read `calendar.yaml` right before writing, change only your own fields, and keep it valid YAML. If a write is rejected because the file changed in the meantime, re-read and retry.
- Commit messages: `<who>: <id or scope> <what>`, for example `muse: plan week 2027-W02` or `claude: 2026-12-29-carousel-nvda ready`.

## Timing

- Plan at least 7 days ahead, 10 for reels. Photos and screen captures take time.
- A post must be `ready` at least 48 hours before `publish_at`. If it is not ready 24 hours before, Muse tells Adi and moves the date. Nothing incomplete gets published.
- Publish on the day, from this repo. Do not pre-schedule inside Instagram: scheduled posts there cannot be edited or cancelled through Muse's connector, and this repo must stay the truth.

## Formats

| format | spec | content | needs from Adi |
|---|---|---|---|
| carousel | 1080x1350; cover + up to 9 slides | one company or one idea | a different photo for every slide, plus the company logo |
| post | 1080x1350, single image | one idea | one photo, plus the logo if it is about a company |
| reel | 1080x1920; 90 to 120 s; narrated research screencast inside sensebase.io | one stock, one campaign | company logo and 2 or 3 vertical photos; Adi signed in to sensebase.io in his browser |
| ad-reel | 1080x1920; about 15 to 20 s feature showcase | paid promotion | usually nothing |

- **ad-reel is never posted organically.** Any paid campaign (budget, targeting, markets, dates) needs Adi's explicit approval.

## Photos and logos

- Every slide has its own photo; no photo is used twice. Claude lists what each one should show in `assets-needed.md`, with an image-generator prompt and stock search words.
- Sources: Adi's own photos, free stock (Unsplash, Pexels), or images generated from those prompts (for example by Muse, when Adi asks). Adi sees every photo before it goes into `assets/`.
- Spec: vertical 4:5 or taller, at least 1080 px wide, subject in the upper half, dark empty lower third, no text, no logos, no recognizable people. Never photos of public figures taken from the web.
- Logos are always the official file, transparent background, colored version. Nobody generates or redraws a logo.

## Content rules (all formats)

- All copy is English. No em dashes.
- Neutral voice: never buy, sell or hold, no price targets as advice, no return promises, no hype words ("revolutionary", "seamless", "powerful").
- Real data only. Every number comes from a Sensebase screen or a checked source, listed in `notes.md`. Muse never adds or changes numbers or factual claims.
- Muse may swap hashtags. Any other change to a caption goes back to Claude as `changes`.
- Reel captions end with "Not investment advice." Every reel has the fixed disclaimer frame right after the cover.
- Time-sensitive posts (earnings, an "as of" date): if `publish_at` moves by more than 3 days, set `changes` so Claude can refresh the numbers.
- Product facts for CTAs: 7-day free trial, no credit card required, sensebase.io.

## Campaigns (one per post)

Sell a better way to think about investments, not "a stock analysis platform". Audience: independent, curious investors who manage their own money.
Core line: **Stop following stocks. Start understanding businesses.**

1. **The Investor Mindset.** "You're not buying a ticker. You're buying a business." Any quality company.
2. **A Great Business. At What Price?** "You can be right about the company. And wrong about the stock." Loved, richly valued stocks; valuation scenarios.
3. **Look Beyond Revenue.** "Revenue is growing. Great. What about everything else?" Fast growers with weak cash flow or dilution.
4. **Would You Buy It Again?** "Would you buy the stocks you own at today's prices?" Popular stocks that moved a lot in a year.
5. **The Expectations Game.** "A growing company isn't always an undervalued stock." High-multiple growers.
6. **The Research Mess.** "At some point, 14 open tabs stop being research." A tour of many Sensebase tabs for one company.
7. **AI Without the Hype.** "AI can summarize a stock. It can't decide what you should believe." Opens from the AI report, then checks it in the numbers.

Short hooks for the first second:
01 The stock is up. Is the business actually better? · 02 You bought the story. Did you check the math? · 03 Your portfolio is more than a list of tickers. · 04 A price target means nothing without the assumptions behind it. · 05 Good companies can make bad investments. · 06 Before you buy the dip, check what changed. · 07 How well do you really know the companies you own? · 08 The stock price is the easy part. Understanding the business takes work. · 09 What would need to happen for this stock to justify its price? · 10 Most investing mistakes don't start with a bad chart. They start with an assumption nobody questioned. · 11 You can track 50 stocks and still understand none of them. · 12 The best research question isn't always 'Will it go up?'

Funnel: awareness opens with a question an investor should ask; consideration shows one real research problem; conversion shows a screen, one action and its result.
Success is measured by visits, trial starts and returning users, not by views or likes alone.

## Publishing (Muse)

1. On the publish day, take entries with status `ready` whose `publish_at` is today.
2. Read `caption.md` and the media in `posts/<id>/`: slides in numeric order; `reel.mp4` with `cover.png` as its cover.
3. Send Adi a preview and wait for his approval. This stays on until Adi says otherwise.
4. Publish at `publish_at`, then set `published` and fill `published_url`.
5. Every week, write `reports/YYYY-Www.md`: what each post did, by campaign and format, and what to change in the next plan.
