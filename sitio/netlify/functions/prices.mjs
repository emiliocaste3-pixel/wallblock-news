// Wallblock News · precios en directo (Yahoo Finance, sin clave) para Materias primas y Cripto. Caché 2 min en Netlify.
const SETS = {
  cm: [["GC=F","Oro","Gold"],["SI=F","Plata","Silver"],["PL=F","Platino","Platinum"],["PA=F","Paladio","Palladium"],["HG=F","Cobre","Copper"],
       ["CL=F","Petróleo WTI","WTI Oil"],["BZ=F","Petróleo Brent","Brent Oil"],["NG=F","Gas natural","Natural Gas"]],
  ws: [["^GSPC","S&P 500","S&P 500"],["^IXIC","Nasdaq","Nasdaq"],["^DJI","Dow Jones","Dow Jones"],["^RUT","Russell 2000","Russell 2000"],["^VIX","VIX (miedo)","VIX"],
       ["^N225","Nikkei 225","Nikkei 225"],["^HSI","Hang Seng","Hang Seng"],["^KS11","Kospi","Kospi"],["^TNX","Bono EE. UU. 10a","US 10Y yield"],["DX-Y.NYB","Dólar (DXY)","US Dollar (DXY)"]],
  nq: [["NVDA","Nvidia","Nvidia"],["AAPL","Apple","Apple"],["MSFT","Microsoft","Microsoft"],["AMZN","Amazon","Amazon"],["GOOGL","Alphabet","Alphabet"],
       ["META","Meta","Meta"],["AVGO","Broadcom","Broadcom"],["TSLA","Tesla","Tesla"],["NFLX","Netflix","Netflix"],["AMD","AMD","AMD"]],
  cr: [["BTC-USD","Bitcoin","Bitcoin"],["ETH-USD","Ethereum","Ethereum"],["XRP-USD","XRP","XRP"],["BNB-USD","BNB","BNB"],["SOL-USD","Solana","Solana"],
       ["DOGE-USD","Dogecoin","Dogecoin"],["ADA-USD","Cardano","Cardano"],["TRX-USD","TRON","TRON"],["LINK-USD","Chainlink","Chainlink"],["AVAX-USD","Avalanche","Avalanche"],
       ["TON11419-USD","Toncoin","Toncoin"],["SUI20947-USD","Sui","Sui"],["LTC-USD","Litecoin","Litecoin"],["DOT-USD","Polkadot","Polkadot"],["XLM-USD","Stellar","Stellar"],
       ["HBAR-USD","Hedera","Hedera"],["SHIB-USD","Shiba Inu","Shiba Inu"],["UNI7083-USD","Uniswap","Uniswap"],["PEPE24478-USD","Pepe","Pepe"],["TRUMP-OFFICIAL-USD","TRUMP","TRUMP"]]
};
const UA = {"User-Agent":"Mozilla/5.0 (WallblockNews)"};
async function one([sym, es, en]){
  const r = await fetch(`https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(sym)}?range=1d&interval=1d`,{headers:UA});
  if(!r.ok) throw new Error(sym+" "+r.status);
  const m = (await r.json()).chart.result[0].meta, p = m.regularMarketPrice, pc = m.chartPreviousClose ?? m.previousClose;
  return { s: sym.replace(/^\^/,"").replace(/-USD$|=F$/,"").replace(/\d+$/,""), es, en, p, d1: pc ? +(((p-pc)/pc)*100).toFixed(2) : null, t: m.regularMarketTime };
}
export default async (req) => {
  const q = new URL(req.url).searchParams.get("set"); const set = SETS[q] ? q : "cm";
  const out = await Promise.allSettled(SETS[set].map(one));
  const data = out.filter(x=>x.status==="fulfilled").map(x=>x.value);
  return new Response(JSON.stringify({ set, updated: Date.now(), data }), { status: data.length?200:502,
    headers: {"content-type":"application/json","Cache-Control":"public, max-age=60","Netlify-CDN-Cache-Control":"public, s-maxage=120, stale-while-revalidate=300"} });
};
export const config = { path: "/api/prices" };
