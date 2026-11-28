---
name: wallblock-news
description: Market news rounds and updates for Emilio's WallBlock News site: Wall Street, Trump/US, geopolitics, crypto, ETFs, commodities, Asia, calendar, videos and Wallie. Runs the news round with the agents Ticker, Atlas, Hash, Radar and Sello, and updates the site through Forja.
---

# WallBlock News (versión actualizada, 28 nov 2026)

Use this skill whenever Emilio asks for market news ("qué pasa hoy", "ronda", "resumen diario", "cómo abre el mercado"), or to update, fix or improve the WallBlock site. Chat with Emilio in Spanish.

## The product
- **Site:** https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs (always update this same link; never create a new artifact). Later also on Netlify with his own domain (guide: `guia-publicar-web.md` in the repo).
- **Project folder:** the repo `wallblock-news`, branch `claude/zen-clarke-wqqg5p`. Everything to rebuild the site is in `proyecto-web/` (start with `proyecto-web/LEEME.md`). Agents: `.claude/agents/` and `agentes/README.md`.
- **Languages:** 7 (en, es, fr, it, pt, zh, ko). Every story has at least English plus Spanish twins (`title_es`, `text_es`).
- **Look:** black and fluorescent green (Neon) is the default theme; Midnight navy and older colours stay in the 🎨 selector. Videos at the top (Breaking News with Emilio, and the avatars' presentation in Spanish, with voice), news as rows with photo or mascot tile, QR cards (web, TikTok, Telegram), enlarge button on videos and photos.
- **Mascots (standing rule):** only the new avatars: Wallie (white and gold robot), Bullish (green armoured bull) and Bearish (red armoured bear). Never the old Wallie with the NYSE logo. In Spanish never "toro" or "oso": always Bullish and Bearish.
- **Plans:** Free is free (information and breaking news by email). Pro and Premium are "coming soon"; Emilio types the prices himself in the editor and Claude never writes prices. Premium includes Wallie AI (questions and answers on the subject, including how to use WallBlock) and breaking news by Telegram. Payments are not live: the checkout page is a preview and must never collect card data. Email sign-up opens a Brevo form once the link is pasted in Signup.
- **Socials:** TikTok @wallblock.wallie · Telegram bot @emiwalliebot (a public channel is planned) · X @CastellotPerez (display name WallBlock News; the account is private for now). YouTube and Facebook are on hold.

## The agents (the news round)
| Agent | Beat |
|---|---|
| **Ticker** | Wall Street, companies, ETFs |
| **Atlas** | Geopolitics and US politics |
| **Hash** | Crypto, ETF flows, liquidations, Fear & Greed, liquidity-map data |
| **Radar** | Macro news, yields, dollar, commodities, data panels |
| **Agenda** | The economic calendar: official dates and times (ET), earnings dates, holidays, six months ahead |
| **Pulso** | Market numbers: price bar, indices, Asia, stocks, forex, metals, S&P 500 heat map |
| **Codex** | Official institutions: FED, FOMC (statements, minutes), SEC, CFTC, FTC and any Emilio adds (Beige Book, rules, enforcement, reports); feeds the Official section |
| **Sello** | Chief editor and fact-checker: merges, verifies, ranks, writes the pack and the social posts |
| **Forja** | Applies the approved stories to the site sources, rebuilds, tests (never publishes) |

Rounds (Spain time first, ET beside it; the US opens at 15:30 Spain = 9:30 ET and data come out at 14:30 = 8:30 ET; for one or two weeks a year the gap is 5 hours, not 6): **Cripto** at any hour (24/7: Hash prepares anything relevant: a big BTC move, an ETF or SEC decision, a large liquidation), **Buenos días** on weekdays at 8:30 Spain, **Premercado de Wall Street** at 8:40 ET (14:40 Spain), **Apertura** at 9:35 ET, **Sesión** 10:00 to 16:00 ET only when something worth publishing happens, **Cierre y resultados** at 16:30 and 17:30 ET (company earnings come out after the close; one short report per company), **Oficial** whenever the Fed, FOMC, SEC, CFTC or FTC publish something (Codex), and a weekend recap on Saturday afternoon and Sunday night. Stagger the agents: five at once hit the usage limit on 28 Nov.

Flow: (1) launch Ticker, Atlas, Hash, Radar, Agenda and Pulso in parallel with the current date and the list of titles already on the site; (2) give their briefs to Sello, who writes `agentes/rondas/ronda-YYYY-MM-DD.md`; (3) Emilio chooses which stories go up and which one leads; (4) Forja applies them (the caller first copies the live `content.json` into `proyecto-web/build/user_content_v181.json`); (5) the main session publishes to the same link only after Emilio's go-ahead, then saves and pushes. For a single topic, call just the desk that fits.
No agent publishes on its own. X data is not reachable: if Emilio wants an X post used, he pastes the text or the link.

## A news round (when you do it yourself without the agents)
1. Check the real date and time (Spain and New York). The US opens at 15:30 Spain time. Before the open use futures and premarket and say so. On weekends or US holidays summarise the last session.
2. Search one category at a time with short queries: stocks, Trump and US politics, geopolitics, bitcoin and crypto, ETF flows, gold and oil, jobs/CPI/Fed, earnings, Asia closes. Open the 2 to 4 key articles to confirm figures. Prefer Reuters, Bloomberg, CNBC, WSJ, FT, Yahoo Finance, AP, Investing.com, CoinDesk, Cointelegraph, Kitco and official sources. Drop anything older than 48 hours and check each story's real date.
3. Lead with the biggest story and call it what it is, with the figures. Confirm numbers in two sources when possible; if they differ, say so. Never invent a price, close or forecast.
4. Reply in Spanish: headline of the day, then Wall Street, Trump/US, geopolitics, Asia, crypto and ETFs, macro/Fed, commodities, companies (2 to 4 lines each, with sources), then "A vigilar" in Spain time. End with a short "no es asesoramiento financiero" line.
5. Put the chosen stories in the site only after Emilio picks them (he uploads the ones he finds most relevant).

## How the site stores content
The page is fixed code; the editable content is `content.json`, edited by Emilio with ✏️ Edit site. **Always read the live `content.json` first** and build on it. Fields: `headline`, `index` (price bar), `news` (`cat`, `meta`, `title`, `text`, `title_es`, `text_es`, optional `image`, `body`, `url`, `mood`), `cal` (calendar; times "8:30 ET", Spain time is computed), `videos`, `heroVideo`, `links`, `plans`, `pricing`, `site` (about, legal texts, `socials`), `footer` and `footer_xx` per language, `panels` (data panels), `fearGreed`, `bubbles` and `heatCrypto`, `stocks`, `metals` (heat maps), `liquidity.markets` (BTC, ETH, SOL levels), `signup`. Categories: Wall Street, US Politics, Asia, Crypto, ETFs, Macro, Commodities, Companies.
To change content only, publish just `content.json` to the same link. Change page code only when Emilio asks for a new feature, keeping every existing feature.

## Calendar upkeep
Keep at least 6 months ahead. Official dates come from BLS (jobs, CPI, PPI, JOLTS), BEA (GDP, PCE), the Federal Reserve (FOMC) and NYSE holiday rules. Mark third-party or provisional dates as such.

## Always both languages
Everything for social media or users goes out in Spanish AND English: videos, A4 sheets, posts, captions, alerts. Names never change: Wallie, Bullish, Bearish, WallBlock News. Public times are "hora europea" (and ET when useful). Spanish uses 7.405,2 and −0,82 %; English uses 7,405.2 and −0.82%. Videos are in Spanish only unless Emilio asks otherwise, and the avatars must speak with their own voices.

## A4 report sheet (PDF + PNG for social media)
When Emilio asks to turn a report into a page or PDF: one A4 HTML page (210x297 mm) per language, team image as banner, gold tag, title with the day, a "Titular / Headline" box, 2-column cards (Asia, Futures, Companies, geopolitics, commodities, crypto) and a cyan data card, footer with sources and "No es asesoramiento financiero / Not financial advice". Dark background #0a1014, Poppins for headings, Inter for text, gains green #3ddc84, losses red #ff5a5f. Render with Playwright (`page.pdf({format:'A4', printBackground:true})` and a 1588x2246 screenshot). Names: `WallBlock_premercado_<YYYY-MM-DD>_ES.pdf/.png` and `WallBlock_premarket_<YYYY-MM-DD>_EN.pdf/.png`.

## Rules
- Inform, never advise: no buy or sell recommendations. Paraphrase; quotes under 15 words, at most one per source.
- Never invent numbers; every figure has a source and a time.
- Real payments, emails, Telegram or WhatsApp alerts need outside services (Stripe or PayPal, Brevo, Telegram Bot API); say so instead of pretending they work.
- For a daily automatic round, offer a scheduled task (weekdays, morning Spain time) that runs the round and leaves the pack ready; publishing still waits for Emilio.
