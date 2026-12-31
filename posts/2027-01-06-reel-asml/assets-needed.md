# Assets needed: 2027-01-06-reel-asml

Needed by **Saturday 2027-01-02**, merged before Adi's reel session on Sunday 2027-01-03 (Monday 2027-01-04 morning at the latest; ready deadline is 2027-01-04 19:00, 48 hours before publish_at).
This is a reel: it is produced only with Adi at his computer, signed in to sensebase.io in his browser, not by the scheduled run.

## Scene plan (copy direction; numbers are filled at production from Sensebase screens and checked sources, with an "as of" date)

Research screencast in the approved style, 90 to 120 s, 1080x1920. Three scenes use photos; every other scene is a real Sensebase screen. No photo is used twice.

| # | scene | media | says |
|---|---|---|---|
| 01 | Cover | photo 01 + ASML logo | THE BOTTLENECK BEHIND AI CHIPS: WHAT IS IT WORTH? / subtitle with the one key fact / Research \| $ASML |
| 02 | Disclaimer | fixed frame | The fixed disclaimer, unchanged |
| 03 | Setup | Sensebase: stock page, 1Y chart | The year on the chart and today's price: the market already knows the AI story |
| 04 | The company | photo 02 + lines | What ASML is: the Dutch company whose lithography machines print chip patterns onto silicon wafers. Founding and 3 or 4 milestones |
| 05 | What it sells | Sensebase: Revenue Breakdown | New systems against installed base service and upgrades, and where the sales go by region |
| 06 | Why it matters now | photo 03 + lines | The bottleneck: the only supplier of EUV machines, which the most advanced chips need; decades of optics and a supplier network that is hard to copy; every machine sold keeps earning through service |
| 07 | Latest quarter | Sensebase: Earnings Recap | Reported against expectations, bookings, what management guided for the year ahead |
| 08 | Zoom out | Sensebase: Financials | Revenue and margins over the years, against the latest twelve months |
| 09 | What moved the stock | Sensebase: price chart with dated events (music break) | The dated news behind the year's move |
| 10 | The other side | Sensebase: Investor Concerns, then Management View | Customer concentration (a few chipmakers buy most machines), the equipment cycle, export rules on sales to China, and how much is already in the price |
| 11 | Valuation | Sensebase: Valuation tool | Three multiples, assumptions stated out loud; what each scenario implies |
| 12 | The answer | Sensebase screen, title + body | Answers the cover question in 7 words or fewer, the one or two facts behind it, and what to watch next (next earnings date) |
| 13 | End card | fixed | Invest beyond the headline. sensebase.io |

The calendar hook ("Everyone watches the chip. Fewer watch the machine that makes it possible.") opens the caption. The caption ends with "Not investment advice."

## Logo

`logos/ASML.svg` or `logos/ASML.png`: the official full-color ASML logo, transparent background. It does not exist yet.
ASML's own site (brand, press or media page), or Wikimedia Commons / its Wikipedia page, has it. Never generated or redrawn. Saved once in `logos/` and reused in later posts.
On the reel cover it sits large over the dark top of photo 01. Claude renders from a trimmed copy (`tools/logo_fit.py`, then the reel's logo prep, which may turn dark lettering white on that copy only); the file in `logos/` stays exactly as downloaded.

## Photos

One different photo per photo scene, saved as `assets/01.jpg` ... `assets/03.jpg` (png also fine).
Spec for all: vertical 2:3 (1024x1536) or 9:16, at least 1024 px wide, subject in the upper half, dark empty lower third, no text, no logos, no recognizable people. The reel crops the sides to 9:16, so keep the subject near the center.
One series: deep indigo-blue shadows with warm amber highlights in every photo (the amber recalls the yellow safelight of chip cleanrooms), so the three read together. Generic equipment only: no company names, no brand marks, no readable labels on machines, wafers or optics.

**01 Cover: one huge enclosed machine standing alone in a long, dim cleanroom bay**
- Prompt: `Cinematic photo of a single huge enclosed industrial machine with smooth white panels standing alone in the middle of a long dim cleanroom bay, warm amber safelight glowing along the ceiling and reflecting on the polished floor, the machine dwarfing the space around it, wide calm dark ceiling area across the top fifth of the frame for a large logo, no people, dramatic moody lighting, deep indigo-blue shadows with warm amber highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject just above the middle, dark empty lower third, no readable text, no signs with words, no logos, no brand names`
- Stock search: cleanroom machine, semiconductor fab equipment, cleanroom yellow light

**02 The company: a patterned silicon wafer, its grid of chips shimmering on a precision holder**
- Prompt: `Cinematic close-up photo of a polished silicon wafer covered in a fine grid of chip patterns, its surface shimmering with iridescent color, resting on a precision vacuum holder in a dark lab, a thin edge of warm light grazing the wafer, shallow depth of field, no people, no hands, dramatic moody lighting, deep indigo-blue shadows with warm amber highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject in the upper half, dark empty lower third, no readable markings, no text, no logos, no brand names`
- Stock search: silicon wafer close up, semiconductor wafer, iridescent wafer chips

**03 Why it matters now: a thin beam of violet light reflecting off a large curved precision mirror**
- Prompt: `Cinematic photo of a large polished curved precision mirror on a heavy metal mount in a dark optics lab, a thin beam of violet light striking it and reflecting away in a sharp line, faint haze making the beam visible, fine machined details catching warm light, no people, dramatic moody lighting, deep indigo-blue shadows with warm amber highlights, deep shadows, rich color, full-frame camera look, vertical 2:3, subject in the upper half, dark empty lower third, no readable labels, no text, no logos, no brand names`
- Stock search: precision optics laser, curved mirror laser beam, optics lab light
