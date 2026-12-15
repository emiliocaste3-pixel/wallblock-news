// Wallblock News · Wall Street Bubbles: precios de Yahoo Finance (sin clave), cacheados 5 min en Netlify
const SYMBOLS = ["AAPL","MSFT","NVDA","AMZN","GOOGL","META","TSLA","AVGO","AMD","NFLX","ORCL","PLTR","INTC","TSM","BABA",
  "JPM","GS","BAC","V","MA","BRK-B","COIN","MSTR","HOOD","XOM","CVX","WMT","LLY","UNH","DIS"];
const UA = {"User-Agent":"Mozilla/5.0 (WallblockNews)"};
async function chart(s, range, interval){
  const r = await fetch(`https://query1.finance.yahoo.com/v8/finance/chart/${s}?range=${range}&interval=${interval}`,{headers:UA});
  if(!r.ok) throw new Error(s+" "+r.status);
  const j = await r.json(); return j.chart.result[0];
}
const pct=(a,b)=> (a!=null&&b)? +(((a-b)/b)*100).toFixed(2) : null;
const clean=a=>(a||[]).filter(x=>x!=null);
async function one(s){
  const [d,m] = await Promise.all([chart(s,"1d","5m"), chart(s,"1mo","1d")]);
  const meta=d.meta, price=meta.regularMarketPrice;
  const i=clean(d.indicators.quote[0].close), c=clean(m.indicators.quote[0].close);
  const back=n=> i.length>n ? i[i.length-1-n] : i[0];
  return {s, name: meta.shortName||meta.longName||s, price,
    "15m":pct(price,back(3)), "30m":pct(price,back(6)), "1h":pct(price,back(12)),
    "1d":pct(price,meta.chartPreviousClose ?? meta.previousClose),
    "1w":pct(price,c.length>5?c[c.length-6]:c[0]), "1m":pct(price,c[0]),
    t: meta.regularMarketTime};
}
export default async () => {
  const out = await Promise.allSettled(SYMBOLS.map(one));
  const data = out.filter(x=>x.status==="fulfilled").map(x=>x.value);
  return new Response(JSON.stringify({updated:Date.now(), data}),{
    status: data.length?200:502,
    headers:{"content-type":"application/json","Cache-Control":"public, max-age=60","Netlify-CDN-Cache-Control":"public, s-maxage=300, stale-while-revalidate=600"}});
};
export const config = { path: "/api/quotes" };
