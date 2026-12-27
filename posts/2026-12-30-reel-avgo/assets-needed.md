# Assets needed: 2026-12-30-reel-avgo

Needed by **Sunday 2026-12-27**, merged before Adi's reel session on Monday 2026-12-28 (ready deadline is 2026-12-29 19:00).
This is a reel: it is produced only with Adi at his computer, signed in to sensebase.io in his browser, not by the scheduled run.

## Scene plan (copy direction; numbers are filled at production from Sensebase screens and checked sources, with an "as of" date)

Research screencast in the approved style, 90 to 120 s, 1080x1920. Three scenes use photos; every other scene is a real Sensebase screen. No photo is used twice.

| # | scene | media | says |
|---|---|---|---|
| 01 | Cover | photo 01 + Broadcom logo | BEYOND THE CHIP: WHO COLLECTS THE TOLL? / subtitle with the one key fact / Research \| $AVGO |
| 02 | Disclaimer | fixed frame | The fixed disclaimer, unchanged |
| 03 | Setup | Sensebase: stock page, 1Y chart | The year on the chart and today's price: the market already sees the AI story |
| 04 | The company | photo 02 + lines | What Broadcom is: chips plus infrastructure software, built largely through acquisitions. Founding and 3 or 4 milestones |
| 05 | What it sells | Sensebase: Revenue Breakdown | Semiconductors against infrastructure software, and the biggest slice |
| 06 | Why it matters now | photo 03 + lines | The two toll roads: custom AI chips designed with a few very large customers, and the networking that connects AI clusters |
| 07 | Latest quarter | Sensebase: Earnings Recap | Reported against expectations, AI revenue, what management guided |
| 08 | Zoom out | Sensebase: Financials | Revenue and margins over the years, against the latest twelve months |
| 09 | What moved the stock | Sensebase: price chart with dated events (music break) | The dated news behind the year's move |
| 10 | The other side | Sensebase: Investor Concerns, then Management View | Customer concentration, customers designing their own chips, the chip cycle, debt from acquisitions |
| 11 | Valuation | Sensebase: Valuation tool | Three multiples, assumptions stated out loud; what each scenario implies |
| 12 | The answer | Sensebase screen, title + body | Answers the cover question in 7 words or fewer, the one or two facts behind it, and what to watch next (next earnings date) |
| 13 | End card | fixed | Invest beyond the headline. sensebase.io |

The calendar hook ("The AI buildout has more than one toll road.") opens the caption. The caption ends with "Not investment advice."

## Logo

`logos/AVGO.svg` or `logos/AVGO.png`: the official full-color Broadcom logo, transparent background. It does not exist yet.
Broadcom's own site (brand, press or media page), or Wikimedia Commons / its Wikipedia page, has it. Never generated or redrawn. Saved once in `logos/` and reused in later posts.
On the reel cover it sits large over the dark top of photo 01. Claude renders from a trimmed copy (`tools/logo_fit.py`, then the reel's logo prep, which may turn dark lettering white on that copy only); the file in `logos/` stays exactly as downloaded.

## Photos

One different photo per photo scene, saved as `assets/01.jpg` ... `assets/03.jpg` (png also fine).
Spec for all: vertical 2:3 (1024x1536) or 9:16, at least 1024 px wide, subject in the upper half, dark empty lower third, no text, no logos, no recognizable people. The reel crops the sides to 9:16, so keep the subject near the center.
One series: cool steel-blue light with warm copper highlights in every photo, so the three read together. Generic infrastructure only: no company names, no brand marks, no readable labels on chips or equipment.

**01 Cover: an empty highway toll plaza at night, a row of lit toll lanes under a wide canopy**
- Prompt: `Cinematic photo of an empty multi-lane highway toll plaza at night, a row of lit toll lanes under a long flat canopy, soft light trails passing through two lanes, wet asphalt reflecting the lights, wide calm dark sky across the top fifth of the frame for a large logo, no people, dramatic moody lighting, cool steel-blue light with warm copper highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject just above the middle, dark empty lower third, no readable text, no signs with words, no logos, no brand names`
- Stock search: toll plaza night, highway toll booths, toll road lights

**02 The company: a bare custom processor package on a server board, copper traces catching the light**
- Prompt: `Cinematic macro photo of a large square custom processor package mounted on a dense server circuit board, fine copper traces and tiny components catching the light, shallow depth of field, no people, dramatic moody lighting, cool steel-blue light with warm copper highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject in the upper half, dark empty lower third, no readable markings on the chip, no text, no logos, no brand names`
- Stock search: processor chip circuit board, semiconductor macro, server chip close up

**03 Why it matters now: bundles of fiber-optic cables plugged into a network switch in a dark data center**
- Prompt: `Cinematic close-up photo of dense bundles of fiber-optic cables plugged into the ports of a high-speed network switch in a dark data center aisle, tiny status lights glowing, cables curving up and out of frame, rows of server racks softly out of focus behind, no people, dramatic moody lighting, cool steel-blue light with warm copper highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject in the upper half, dark empty lower third, no readable labels, no text, no logos, no brand names`
- Stock search: fiber optic switch data center, network cables server rack, data center networking
