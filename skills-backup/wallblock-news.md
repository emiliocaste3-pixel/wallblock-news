---
name: "wallblock-news"
description: "Market news rounds and updates for Emilio's WallBlock News site: Wall Street, Trump/US, crypto, ETFs, commodities, Asia, calendar, videos and Wallie."
---

# WallBlock News

WallBlock News is Emilio's financial news website and mobile web app. Use this skill whenever he asks for market news ("qué pasa hoy", "nueva ronda", "resumen diario", "cómo abre el mercado"), or to update, fix or improve the WallBlock site.

## The product
- Site: https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs (always update this same link; never create a new artifact for it).
- The site is in English with a Spanish version (🌐 Español / English toggle). Every text field you write in `content.json` also gets its Spanish twin in a `_es` field (see below). Chat with Emilio in Spanish.
- Coverage: US market (Wall Street, Trump and US politics), global/Asia, crypto, ETFs, commodities, macro and the Fed, company earnings. No Spanish/European market unless he asks.
- Mascot and AI agent: **Wallie**. AVATARS (Emilio's standing rule): in every video, image, A4 sheet and the site use ONLY the new official avatars of Wallie (white-and-gold round robot), Bullish (green armored bull robot) and Bearish (red armored bear robot). NEVER use the old Wallie (asset `2f163882b279eaddd7c12fde41f7e32e`, the one with the NYSE logo). Official assets in the site artifact: Wallie video image `5b79b5ab92565b78c0327bb05b33ac70`, Wallie no background `7e162415b40a703a2bdb38c0721f7f6f`, Wallie poster `f5470cf68c5cacf2d6f9cb7403f98a8b`; Bullish no background `1bb5826cc56f422e9bb775604b7d7b49`, poster `cbb8e5e309748febbc636ad9d13be2ee`, face `6b6cffee0da7a10a68374fa1beda232e`; Bearish no background `98c189f574f228fa1223d35427df4b32`, poster `5b63ec93a1b85e3d612869dfaa7a9823`, face `aa7090d9750361d4227e23180a624cc1`; team image `2f9894d40e409fd53d3ac4c67d0af726`, square 1024 `10434f26e029a2c68ff3250048ca1bf0`. Before rendering, look at a frame and check that only these avatars appear. In Spanish, never say "toro" or "oso": always "Bullish" and "Bearish". "Ask Wallie" is free for everyone. "WallBlock Chat" is the Pro chat. There is no separate WallBlock AI tab anymore.
- Plans: Free $0 (4 Ask Wallie questions, short WallBlock Chat trial); Pro $29.99/month (unlimited WallBlock Chat, email alerts); Premium $49.99/month (unlimited Ask Wallie, instant Telegram/WhatsApp alerts, breaking-news info and video). Both are "coming soon". Payments are not live yet: the checkout page is a preview and must never collect card or payment details.
- Features: Spain time first in the world clock, market buttons (Indices, Crypto, Commodities, Asia, Stocks, Forex), price bar with charts and TradingView/Finviz links, month-view economic calendar with US and Spain times, Videos tab with uploads, favorites, search, colour themes, "How to use" tour, owner-only "Edit site" editor.
- Preferred sources/links: TradingView and Finviz (Elite) for charts and heat maps; Google Finance for quick price checks (see below).

## How the site stores content
The page (`index.html`) is fixed; all editable content lives in `content.json` in the same artifact. Emilio edits it from the site's ✏️ Edit site button, so ALWAYS read the live `content.json` first (Artifact read with `path: "content.json"`) and build on it; never overwrite his edits with an old copy.

`content.json` fields:
- `headline`: `{label, text}` (the red top banner).
- `index`: `[{name, value, pct, link, group}]`; `pct` is a number; `group` is one of Indices, Crypto, Commodities, Asia, Stocks, Forex.
- `news`: `[{cat, title, text, meta}]`; `cat` is one of Wall Street, US Politics, Asia, Crypto, ETFs, Macro, Commodities, Companies; `meta` = "date · sources".
- `cal`: `[{date: "YYYY-MM-DD", time: "8:30 ET" | "2:00 pm ET" | "All day" | "After close", title, text, type, imp}]`; `type` is Jobs, Inflation, Fed, Growth, Earnings, Holiday or Other; `imp` is high, medium or low. Spain time is computed by the page from "H:MM ET" times.
- `videos`: `[{title, text, url}]`; `heroVideo` is the URL of the top video.
- `links`, `plans` (`features` one per line, a trailing `*` means Coming soon), `footer`.
- Spanish twins: `headline.label_es`, `headline.text_es`, `footer_es`, and `title_es` / `text_es` on every news item, calendar event and video. Use Spain number and time conventions (7.405,2; −0,82 %; 15:30 hora de España). Keep the existing `_es` fields of items you do not change.

To update content, publish only `content.json` to the same URL (files map), leaving `index.html` unchanged. Change the page code only when Emilio asks for a new feature, and then keep every existing feature.

## A news round
1. Check the real date and time (Spain and New York). The US opens at 15:30 Spain time. Before the open, use futures and premarket and say so. On weekends or US holidays, summarise the last session.
2. Search one category at a time with short queries and extended mode: stocks today / closes; Trump and US politics; bitcoin and crypto; ETF flows; gold and oil; jobs, CPI and Fed; earnings movers; Asia closes.
3. Check live levels on Google Finance (google.com/finance): quote pages like `google.com/finance/quote/.INX:INDEXSP` (S&P 500), `.IXIC:INDEXNASDAQ` (Nasdaq), `.DJI:INDEXDJX` (Dow), `RUT:INDEXRUSSELL`, `NI225:INDEXNIKKEI`, `HSI:INDEXHANGSENG`, `BTC-USD`, `ETH-USD`, `EUR-USD`, and `<TICKER>:NASDAQ` or `<TICKER>:NYSE` for stocks (price, % change, after-hours, earnings date). Note the time shown. If a Google Finance page cannot be opened, search "<name> Google Finance" or use the other sources; never guess a number.
   Then open the 2-4 key articles to confirm figures. Prefer Reuters, Bloomberg, CNBC, WSJ, FT, Yahoo Finance, AP, Investing.com, CoinDesk, Cointelegraph, Kitco and official sources. Drop anything older than 48 hours.
4. **Lead with the biggest story.** If there is a crash, a record, a historic move, a circuit breaker or a Fed surprise, it goes first and is called what it is (for example "historic crash", "record one-day loss"), with the figures.
5. Confirm numbers in two sources when possible; if they differ, say so. Never invent a price, close or forecast; if a market has no reliable figure, leave it out and say so.
6. Reply in Spanish: headline of the day, then Wall Street, Trump/US, Asia, Crypto and ETFs, Macro/Fed, Commodities, Companies (2-4 lines each, with sources), then "A vigilar" with upcoming events in Spain time. End with a short "not financial advice" line and the sources.
7. Update the site's `content.json`: new headline, prices with groups, 2 stories per category in English plus their Spanish `_es` versions, calendar additions (with `_es`), footer and `footer_es` with the data date. Keep summaries short and paraphrased.

## Calendar upkeep
Keep at least 6 months ahead. Official dates come from BLS (jobs, CPI, PPI, JOLTS), BEA (GDP, PCE), the Federal Reserve (FOMC decisions and minutes) and NYSE holiday rules. Mark third-party or provisional dates as such in `text`.

## Design rules
- No intrusive ads, full summaries (no paywalled snippets), stable updates, one-click cancellation: these are the main complaints about rival news apps.
- Mobile first: works at 390px wide; can be added to the phone home screen.
- Remind Emilio that Wallie's robot image shows the NYSE logo, a registered trademark, which should be replaced before the site goes public.

## Always both languages (Emilio's standing rule)
Every deliverable for social media or users is made in **Spanish AND English**, never only one, unless Emilio asks for one language: videos (`_ES` and `_EN`), A4 sheets/PDFs, images, posts and captions, Telegram/email alerts with ready-to-publish posts. Names never change in any language: **Wallie** (AI agent / agente IA), **Bullish**, **Bearish**, and "WallBlock News". Times in public material are "European time" / "hora europea" (and ET when useful). Spanish uses 7.405,2 and −0,82 %; English uses 7,405.2 and −0.82%.

## A4 report sheet (PDF + PNG for social media)
When Emilio asks to turn a report (premarket, pre-close, week opening, etc.) into a page or PDF:
- Build one HTML page per language at A4 (210x297 mm): the team image (Bullish, Wallie, Bearish) as a banner at the top; a gold tag (PREMERCADO / PREMARKET...); a title with the day; a sub line with the time in European time and when Wall Street opens; a gold "Titular / Headline" box; then cards in a 2-column grid: Asia, Futures (green top border), Companies, Iran war/geopolitics (red), Commodities, Crypto (gold), and a full-width cyan card with today's data and "this week" chips; a footer with WALLBLOCK NEWS · Wallie, Bullish y Bearish, the sources and "No es asesoramiento financiero / Not financial advice". Dark background #0a1014, Poppins for headings, Inter for text, gains green #3ddc84, losses red #ff5a5f.
- Render with Playwright: `page.pdf({format:'A4', printBackground:true})` and a screenshot at deviceScaleFactor 2 (1588x2246 PNG). Check that everything fits on one page.
- Name them `WallBlock_premercado_<YYYY-MM-DD>_ES.pdf/.png` and `WallBlock_premarket_<YYYY-MM-DD>_EN.pdf/.png`, send both languages with SendUserFile, and save them in the "WallBlock News" folder under marketing/. Templates from 9 Nov 2026: programa_videos/plantillas_a4/ (premercado.html, premarket_en.html).
- Team image: artifact asset `2f9894d40e409fd53d3ac4c67d0af726` (or the one Emilio attaches).

## Rules
- Inform, never advise: no buy or sell recommendations.
- Paraphrase; quotes under 15 words, at most one per source.
- Real payments, emails, Telegram or WhatsApp alerts need outside services (for example Stripe or PayPal, an email provider, Telegram/WhatsApp Business APIs) and a real hosting setup; say so instead of pretending they work.
- For a daily automatic round, offer a scheduled task (weekdays, morning Spain time) that runs this skill and updates the site.