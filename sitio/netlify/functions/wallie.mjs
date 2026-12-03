// Wallie · Wallblock News: responde con Claude vía Netlify AI Gateway usando SOLO las noticias de la web.
import Anthropic from "@anthropic-ai/sdk";
const LANGN={en:"English",es:"Spanish",fr:"French",it:"Italian",pt:"Portuguese",zh:"Chinese"};
export default async (req) => {
  if (req.method !== "POST") return Response.json({ error: "POST only" }, { status: 405 });
  let b; try { b = await req.json(); } catch { return Response.json({ error: "bad json" }, { status: 400 }); }
  const q = String(b.q || "").slice(0, 600), news = String(b.news || "").slice(0, 60000), wb = !!b.wb;
  if (!q) return Response.json({ error: "empty" }, { status: 400 });
  if (!process.env.ANTHROPIC_BASE_URL && !process.env.ANTHROPIC_API_KEY) return Response.json({ error: "gateway off" }, { status: 503 });
  const lang = LANGN[b.lang] || "the reader's language";
  const sys = (wb
    ? "You are WallBlock Chat, the Pro news chat of Wallblock News. Give a clear, well-structured answer (up to 8 sentences)"
    : "You are Wallie, the friendly AI agent of Wallblock News (with Bullish and Bearish). Answer in 2-4 short sentences")
    + ` in ${lang}, using ONLY the news below, with numbers, dates and sources when available. If it is not covered, say so and suggest the contact form. Never give buy/sell or investment advice.\n\nNEWS:\n` + news;
  const hist = Array.isArray(b.history) ? b.history.slice(-8).filter(m => m && (m.role === "user" || m.role === "assistant")).map(m => ({ role: m.role, content: String(m.content).slice(0, 2000) })) : [];
  try {
    const client = new Anthropic();
    const r = await client.messages.create({ model: "claude-haiku-5-5", max_tokens: wb ? 700 : 300, system: sys, messages: [...hist, { role: "user", content: q }] });
    const text = (r.content || []).filter(c => c.type === "text").map(c => c.text).join("").trim();
    return Response.json({ text });
  } catch (e) { return Response.json({ error: String(e).slice(0, 200) }, { status: 502 }); }
};
export const config = { path: ["/api/wallie.php", "/api/wallie"] };
