# Notes: 2027-01-04-carousel-msft

Produced Wednesday 2026-12-30 in the scheduled 12:11 run, from the slide plan in `assets-needed.md`, the seven photos and `logos/MSFT.svg` merged in PR #8. Slides `slide-01.png` to `slide-07.png`, 1080x1350, photos `assets/01.jpg` to `assets/07.jpg` in slide order.

Business figures are from Microsoft's fiscal 2027 first quarter (July to September 2026, reported Oct 28, 2026). The price is the **Dec 29, 2026 close**. Next Microsoft report: late January 2027, after this post goes out. If the post moves by more than 3 days, refresh slide 05 and the caption.

The cover badge uses a trimmed render copy of `logos/MSFT.svg` made with `tools/logo_fit.py` (1200x256 px; the logo is a wide wordmark, so it fills the circle's width). `logos/MSFT.svg` is unchanged.

## Figures and sources

| figure | value | where | source |
|---|---|---|---|
| Paid Microsoft 365 commercial seats, growth year over year, Q1 FY2027 | +5% | slide 04, 06, caption | Microsoft Q1 FY2027 earnings call, Oct 28, 2026, CFO Amy Hood: "Paid M365 commercial seats grew 5% with some impact from the weaker sales execution noted earlier." Transcript: https://singjupost.com/transcript-microsoft-q1-2027-earnings-call/ . Also Zacks, https://www.zacks.com/stock/news/3018768/microsoft-q1-earnings-beat-estimates-as-cloud-accelerates , and licenseq (Oct 31, 2026), https://licenseq.com/microsoft-fy27-q1-results-explained/ |
| Same metric, prior quarter (Q4 FY2026, Apr to Jun 2026) | +6% | slide 06 | Microsoft Investor Relations, FY2026 Q4 metrics table, "Microsoft 365 Commercial seat growth (y/y)": 6% for Q4 and for the full year. https://www.microsoft.com/en-us/Investor/earnings/FY-2026-Q4/metrics . Office365itpros (Jul 30, 2026) agrees: 6%, "the same percentage cited for the last few quarters". Note: licenseq says "down from 7% in Q4"; Microsoft's own table says 6%, so 6% is used. |
| Microsoft 365 commercial cloud revenue, growth year over year, Q1 FY2027 | +17% reported | slide 04, caption | Same call: "On a reported basis, revenue growth was 17% and 18% in constant currency." (Adjusted for a one-point prior-year benefit from in-period revenue recognition: 18%, 19% in constant currency.) The reported 17% is used. |
| What drove revenue per seat | premium seat plans: M365 Copilot, E5, E7 | slide 04 title, caption ("paid more per seat") | Same call: "Year over year growth was driven by both ARPU and seats." and "ARPU growth was led by our premium seat based offerings, including M365 Copilot, E5, and E7" |
| Microsoft Cloud revenue, Q1 FY2027 | $63.9B, +30% (31% constant currency) | slide 04 | Same call: "Revenue was $63.9 billion and growth accelerated to 30% and 31% in constant currency." Zacks and licenseq agree. |
| Capital expenditures, Q1 FY2027 | $45.2B | slide 06 | Same call: "Capital expenditures were $45.2 billion as some third party capacity deliveries we expected in Q1 were delayed." Q2 guidance: over $50B. |
| EU Teams commitments | Microsoft 365 and Office 365 offered without Teams at a lower price; binding for 7 years; accepted by the European Commission | slide 06 ("the EU made Teams optional") | TechCrunch, Sep 12, 2025: https://techcrunch.com/2025/09/12/microsoft-slips-unscathed-through-eu-competition-probe-after-promising-to-unbundle-teams |
| Share price | $461.84, Dec 29, 2026 close | slide 05 | StockInvest.us ("At Close: Dec 29, 2026", $461.84), https://stockinvest.us/stock/MSFT ; MarketChameleon ("closed at $461.84 on December 29, 2026"), https://marketchameleon.com/Overview/MSFT/Summary/ |
| GAAP diluted EPS, Q1 FY2027 | $4.92 (+32%) | P/E calculation | Securities.io, Oct 28, 2026: "diluted earnings per share was $4.92, also up 32%." https://www.securities.io/microsoft-q1-revenue-rises-19-to-92-3-billion-as-azure-grows-48/ ; 24/7 Wall St. and Shacknews agree on $4.92. Non-GAAP: $4.89 (excludes OpenAI investment gains). |
| GAAP diluted EPS, fiscal 2026 (12 months to Jun 30, 2026) | $17.95 | P/E calculation | Google Finance quote page, Oct 26, 2026 (EPS 17.95, before the Q1 FY2027 report), https://www.google.com/finance/quote/MSFT:NASDAQ |
| P/E, last 12 months | about 24x | slide 05, caption | Calculated (below), and checked against FullRatio (24.05 as of Dec 29, 2026; EPS TTM $19.2 to Sep 2026), https://fullratio.com/stocks/nasdaq-msft/pe-ratio , and CompaniesMarketCap (24.1, Dec 2026), https://companiesmarketcap.com/microsoft/pe-ratio/ |
| 10-year average P/E | about 31x | slide 05, caption | FullRatio: 10-year average 31.11 (median 31.21; 5-year average 31.03). CompaniesMarketCap year-end P/E 2016 to 2025 (23.1, 49.9, 21.9, 25.9, 31.5, 34.4, 26.0, 33.4, 33.6, 30.2): average 31.0, median 30.9 (calculated). Two methods, same answer. |

Context checked but not on the slides:
- Forward view agrees: Microsoft at 21.7x next-12-months earnings against a 5-year average of 29.2x (TIKR, Dec 6, 2026), https://www.tikr.com/blog/microsoft-trades-at-18x-and-apple-at-33x-bloomberg-intelligence-says-the-delta-is-just-too-wide
- Commercial remaining performance obligation: $677B, +73%, weighted average duration 2.3 years (same call). OpenAI committed to buy an additional $250B of Azure services in October 2025 (TechCrunch, Oct 28, 2026, https://techcrunch.com/2026/10/28/microsoft-recorded-10-billion-in-revenue-from-openai/ ). At fiscal 2026 year-end Hood said commercial RPO "increased 25% when excluding OpenAI" (Benzinga via Webull, https://www.webull.com/news/15317720163771392 ).
- Commercial bookings fell 12% (11% constant currency) against large prior-year Azure commitments (same call, Zacks).
- Record close $555.80 on Nov 4, 2026; Dec 29 close is about 17% below it (Kalkine, Dec 29, 2026; FourWeekMBA). Left off the slides: a short-term price move, not the point of a moats post.

## Calculations

- Q1 FY2026 GAAP diluted EPS, derived from the reported +32%: 4.92 / 1.32 = $3.73 (the rounded growth rate allows $3.72 to $3.74).
- GAAP EPS, last 12 months to Sep 30, 2026: 17.95 - 3.73 + 4.92 = $19.14 (FullRatio: $19.2).
- P/E: 461.84 / 19.14 = 24.1x (24.0x on FullRatio's $19.2), shown as "about 24x". Note that GAAP EPS includes Microsoft's gains and losses on its OpenAI investment (a $0.41 loss in Q1 FY2026, a $0.03 gain in Q1 FY2027); on the non-GAAP basis the multiple is slightly lower.

## Copy decisions

- Pillar: moats. Photos and pillar as planned.
- **Angle adjusted to the numbers.** The plan's slide 05 assumed the usual tension, "a durable business is not automatically a good price". The latest figures show the stock below its own long-term multiple (about 24x against about 31x), so slide 05 now reads "Cheaper than usual. Ask why." under the kicker "Great business. What price?". The point stays the same (separate business quality from the price paid), but it no longer implies the stock is expensive. Slide 06 then lists what could weaken the moat, without claiming that these are what the market is pricing.
- **Slide 04 signal changed.** The plan named Microsoft Cloud revenue and commercial RPO. RPO was dropped: its +73% jump is driven largely by very large Azure commitments (OpenAI's above all), which says more about AI infrastructure demand than about workplace switching costs, and Microsoft does not split it out for this quarter. In its place: paid Microsoft 365 business seats +5% against Microsoft 365 business cloud revenue +17%, the most direct switching-cost signal in the report (customers stay and pay more per seat). Microsoft Cloud ($63.9B, +30%) stays. "Business" stands for Microsoft's "commercial".
- Slide 03 has no number: Microsoft no longer gives a paid seat total (the last one, "over 450 million", was in January 2026, per Office365itpros, Oct 30, 2026, https://office365itpros.com/2026/10/30/microsoft-cloud-fy27-q1/ ), only growth, which is on slide 04.
- Slide 06: the plan's "price increases testing customers" and "cheaper rivals" were replaced by two checked facts, seat growth slowing (5% from 6%) and $45.2B of capital spending in one quarter. "Regulators pushing to unbundle" became "the EU made Teams optional" (the 2025 commitments).
- Layout: the takeaways on slides 04 and 05 are titles above the figures, not a sentence below them (the template sets no gap between figures and a body line). Slide 06's EU line was shortened so "Teams" no longer sat alone on a line. Slide 07 ends with a one-line pointer to sensebase.io.
- The calendar hook opens the caption; the cover headline follows the plan ("Leaving costs more than staying", 2 lines at 128 px).
- No em dashes, no hype emojis, no buy, sell or hold language.
