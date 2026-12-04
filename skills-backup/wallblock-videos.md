---
name: "wallblock-videos"
description: "Make Emilio's WallBlock News short videos (ES and EN) with Wallie, Bullish and Bearish speaking: structure, voices, avatars, logo, footer and timing."
---

# WallBlock News videos

Use this whenever Emilio asks for WallBlock videos (premercado, apertura, cierre, noticia del día). Chat with him in Spanish. Spanish only for now (from 26 Nov 2026): make just the `_ES` version, and write reports and posters in Spanish, unless Emilio asks for English (he is setting up a separate English channel himself). Names never change: **WallBlock News**, **Wallie** (AI agent / agente IA), **Bullish**, **Bearish** (never "toro"/"oso").

## 0. Before anything: can the avatars speak?
The avatars MUST speak with their own voices. Before building, check that a voice tool is available in this session (e.g. the ElevenLabs connector, or audio files Emilio attached).
- If no voice is available: STOP and tell Emilio in one line, before making anything. Offer: (a) reconnect the voice connector, (b) he sends the audio clips per line, (c) do it from his computer via the desktop app. Never deliver a silent video without warning.

## 1. Timing and rhythm
- News videos: 30-40 seconds maximum. Educational explainer videos (e.g. Fed Beige Book): 20 seconds maximum.
- Videos must be very dynamic, with energy. Avatars change fast (every 3-4 s) in this order: **Wallie → Bullish → Bearish**, then repeat (since 27 Nov 2026).
- Bearish must NOT sound slow: speed his voice up and give him punch. Avatars move (punch-in zoom, bounce, Bearish shake).
- Show positive things too, so the viewer stays (not only crashes).
- Hard cuts from one avatar to the next, no transition animations.
- One news item per avatar turn; each turn 1-2 short sentences.
- Emilio adds his own short intro / explosive hook in front; leave the first frames clean for it (start straight on the team image + headline).

## 2. Fixed structure (do not change)
1. FIRST FRAME = Cartel 1 from second 0, with Wallie's voice already on top: the hook question(s) in big type (3-4 questions max) with a chart or news image, logo small. A video must NEVER start on a blank/white frame (it showed white on TikTok). Wallie speaks first with the hook line.
2. Cartel 2: charts + bubble map with all the day's data (bubble style like the 17 Nov video: LECCIÓN tag, key points, speech bubble with a short intriguing phrase).
3. Cartel 3: Emilio's photo with the three avatars in the studio, with the WallBlock News logo behind it.
4. News turns, one per avatar (Wallie → Bullish → Bearish): Bullish on bullish charts/gains, Bearish on bearish charts/losses, Wallie on neutral items and data. Use ALL the charts and news captures Emilio sends (X, Instagram), redrawn in our own design with the source name.
5. Intrigue questions that leave uncertainty (what happens next, has it hit bottom).
6. End card (section 7).
No self-introductions of the avatars.

## 2b. Cartelera (poster) standard — always follow, never ask again
Every video gets a cartelera made first, and it is also the video's opening frame. Vertical 9:16, 1080x1920, built as a Design canvas artifact.
- Header: WallBlock News brand (the gold-circle logo with Bullish, Wallie and Bearish and the text WALL BLOCK NEWS; if the logo file is not in the session, use the team image in a gold circle and ask Emilio to attach the logo once) + "NETWORK".
- Date/topic chip, then a BIG hook as a question that makes people want to keep watching (educational angle, e.g. "Why does the Fed listen to the street before touching interest rates?").
- 4 key points in cards (label + one short line each), only confirmed facts from the source.
- Footer: icons of X, YouTube, TikTok and Instagram only (no handles), the source and "informative only, not financial advice".
- Palette: dark navy background, gold accents (#D4AF37), cream text. Keep it clear and eye-catching.

## 2c. Educational explainer videos (e.g. Beige Book, Fed, rates)
- Max 20 s, teacher tone: the avatars teach the reasons why the news matters ("Lesson 1 / Lesson 2 / Recap" captions, each cartelera point highlighted when named), direct cuts, no transitions.
- Order unless Emilio says otherwise: Wallie opens with the hook question over the cartelera, then Bullish (calm, positive points), then Bearish (price/risk points), then Wallie closes with the recap + like/comment/save/share.
- ES and EN versions, voices as in section 4. Warn first if no voice tool is available (section 0).

## 2d. Working rule for posters and videos (Emilio, 26 Nov 2026)
- Propose first, build after approval: for every cartelera or video, show the text and structure in the reply (hook question, key points, design idea) and wait for Emilio's yes. Do NOT build or rebuild before the yes: each rebuild costs him resources.
- Once a poster exists, a requested change (e.g. a new hook question) changes only that text; do not redesign.
- A new poster must look clearly different from earlier ones (colour and layout), not only the wording.
- Be concrete, professional and fast. Never re-ask what is already settled (voices order, no music, no bell, cartelera first, Spanish only unless asked).

## 3. Content (from that day's premarket report, only confirmed figures with time)
Wall Street heat map and crypto bubble map of the day, indices with metals (gold, silver, platinum, palladium), ETF flows, Michael Saylor/Strategy news if any, crypto, commodities, economic data and current earnings. Inform only, never advise. Pick only what fits in 30-40 s.

## 4. Voices (standing since 17-19 Nov 2026)
- Wallie: his established voice, ES and EN.
- Bearish: established voice, but more active, animated and intriguing, especially in Spanish.
- Bullish: Spanish = mix 60% Alex + 40% Adam; English = Michael (so he never sounds like Wallie).
- Natural voices, never robotic synthetic ones. Make sure "Bullish", "Bearish", "Wall Street" and "WallBlock News" are pronounced correctly in the Spanish version.

## 5. Sound
No background music. No opening bell (for now). Voices must be clearly audible.

## 6. Avatars and brand assets
Use ONLY the new official avatars: Wallie (white-and-gold round robot, floating, no legs for now, no NYSE logo), Bullish (green armored bull robot), Bearish (red armored bear robot). NEVER the old Wallie (asset `2f163882b279eaddd7c12fde41f7e32e`). Check a frame before rendering.
Assets in the WallBlock site artifact (read only, never edit the site):
- Wallie: video `5b79b5ab92565b78c0327bb05b33ac70`, no background `7e162415b40a703a2bdb38c0721f7f6f`, poster `f5470cf68c5cacf2d6f9cb7403f98a8b`
- Bullish: no background `1bb5826cc56f422e9bb775604b7d7b49`, poster `cbb8e5e309748febbc636ad9d13be2ee`, face `6b6cffee0da7a10a68374fa1beda232e`
- Bearish: no background `98c189f574f228fa1223d35427df4b32`, poster `5b63ec93a1b85e3d612869dfaa7a9823`, face `aa7090d9750361d4227e23180a624cc1`
- Team image `2f9894d40e409fd53d3ac4c67d0af726`, square 1024 `10434f26e029a2c68ff3250048ca1bf0`
- Logo: gold circle with Bullish, Wallie and Bearish, text "WALL BLOCK NEWS" (version without CapCut watermark). If not in the session, ask Emilio to attach it once.
- Emilio's photos (blue suit in front of logo and charts, 9:16; flaming-mask photos as opening hook) are his to use for hooks; ask him to attach if needed.
Vary the cover/first frame between videos.

## 7. Footer / end card
Since 27 Nov 2026: only the line "Deja tu comentario, dale a me gusta si te ha gustado y compártelo" plus the icons of **X, YouTube, TikTok and Instagram**. No account names, no Telegram, no Facebook, no website for now. Always write the brand as **WallBlock News**.

## 8. Format and delivery
Vertical 9:16, 1080x1920. Times on screen in European time (and ET when useful). Spanish numbers 7.405,2 / -0,82 %; English 7,405.2 / -0.82%. Name files `WallBlock_<tipo>_<YYYY-MM-DD>_ES.mp4` / `_EN.mp4`; send both. Remind him not to post before the open (15:15-15:30) so he sees how the market starts.