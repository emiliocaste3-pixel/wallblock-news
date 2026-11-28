// Share-preview card (1200x630) for links on X, Telegram, WhatsApp, Facebook...: site/og-image.jpg
// Run from the project folder: node build/make_og.js
const {chromium}=require('playwright');
const fs=require('fs');
const path=require('path');
const R=path.resolve(__dirname,'..')+'/';
(async()=>{
 const html0=fs.readFileSync(R+'build/host_index_final.html','utf8');
 const m=html0.match(/@font-face\{font-family:"Poppins";font-style:normal;font-weight:800;[^}]*\}/);
 if(!m) throw new Error('Poppins 800 font rule not found');
 const m7=html0.match(/@font-face\{font-family:"Poppins";font-style:normal;font-weight:600;[^}]*\}/);
 const html=`<!doctype html><html><head><meta charset="utf-8"><style>
 ${m[0]}
 ${m7?m7[0]:''}
 *{box-sizing:border-box;margin:0}
 body{width:1200px;height:630px;background:#030605;position:relative;overflow:hidden;font-family:"Poppins",system-ui,sans-serif;color:#eafff1}
 .glow{position:absolute;inset:0;background:radial-gradient(700px 420px at 18% 8%,rgba(57,255,20,.20),transparent 62%),radial-gradient(520px 360px at 60% 100%,rgba(46,230,166,.10),transparent 60%)}
 .pic{position:absolute;right:0;top:0;width:640px;height:630px;background:url('file://${R}site/assets/wallblock-equipo.jpg') 0 -330px/640px auto no-repeat}
 .fade{position:absolute;right:0;top:0;width:640px;height:630px;background:linear-gradient(90deg,#030605 0,rgba(3,6,5,.78) 14%,rgba(3,6,5,0) 48%),linear-gradient(0deg,rgba(3,6,5,.55),transparent 28%)}
 .rim{position:absolute;inset:14px;border:2px solid rgba(57,255,20,.55);border-radius:22px;box-shadow:0 0 36px rgba(57,255,20,.25) inset}
 .txt{position:absolute;left:62px;top:64px;width:600px}
 .logo{width:92px;height:92px;border-radius:50%;box-shadow:0 8px 28px rgba(0,0,0,.6)}
 h1{font-weight:800;font-size:76px;line-height:1.02;letter-spacing:.01em;margin-top:26px}
 h1 b{color:#39ff14;font-weight:800}
 .tag{font-weight:600;font-size:27px;line-height:1.35;color:#bfe9cc;margin-top:22px}
 .chip{display:inline-block;margin-top:30px;font-weight:600;font-size:22px;color:#021004;background:#39ff14;border-radius:999px;padding:10px 24px}
 .foot{position:absolute;left:62px;bottom:48px;font-weight:600;font-size:20px;color:#8db39d;letter-spacing:.04em}
 </style></head><body>
 <div class="glow"></div><div class="pic"></div><div class="fade"></div><div class="rim"></div>
 <div class="txt">
  <img class="logo" src="file://${R}site/assets/logo-wallblock.png">
  <h1>WALLBLOCK<br><b>NEWS</b></h1>
  <div class="tag">Wall Street · Crypto · Asia<br>ETFs · Commodities · Geopolitics</div>
  <div class="chip">Free daily market news</div>
 </div>
 <div class="foot">With Wallie, Bullish &amp; Bearish · Not financial advice</div>
 </body></html>`;
 const tmp=path.join(require('os').tmpdir(),'wb_og.html');
 fs.writeFileSync(tmp,html);
 const b=await chromium.launch();
 const pg=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});
 await pg.goto('file://'+tmp);
 await pg.waitForTimeout(700);
 await pg.screenshot({path:R+'site/og-image.jpg',type:'jpeg',quality:88});
 await b.close();
 console.log('og-image.jpg written',fs.statSync(R+'site/og-image.jpg').size,'bytes');
})();
