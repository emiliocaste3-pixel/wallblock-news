// Own illustrations for news about Bitcoin and Ether (no copyright issues): site/fotos/btc.jpg and eth.jpg (1200x750).
// Emilio can replace them with his own photos: same file names in site/fotos/.
const {chromium}=require('playwright');
const path=require('path');
const R=path.resolve(__dirname,'..')+'/';
function candles(seed){let s=seed,r=()=>{s=(s*16807)%2147483647;return s/2147483647};let out='',x=20,y=420;
 for(let i=0;i<58;i++){const up=r()>0.45,h=20+r()*110,w=9,top=y-h*(up?1:0.3)+(r()-0.5)*60;const col=up?'#39ff14':'#ff3d6e';
  out+=`<line x1="${x+w/2}" x2="${x+w/2}" y1="${top-18-r()*40}" y2="${top+h+18+r()*40}" stroke="${col}" stroke-width="2" opacity=".55"/><rect x="${x}" y="${top}" width="${w}" height="${h}" fill="${col}" opacity=".6"/>`;
  x+=20.5;y+= (r()-0.55)*18;y=Math.max(260,Math.min(520,y));}
 return out}
function page(coin){return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="750" viewBox="0 0 1200 750">
<defs><radialGradient id="bg" cx="50%" cy="46%" r="75%"><stop offset="0" stop-color="#0b2a1a"/><stop offset="1" stop-color="#02070a"/></radialGradient>
<radialGradient id="g" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#fff2a8"/><stop offset=".45" stop-color="#f5b82e"/><stop offset="1" stop-color="#9a6410"/></radialGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#b9780f"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect width="1200" height="750" fill="url(#bg)"/>
<g filter="url(#blur)" opacity=".5">${candles(7)}</g>
<g opacity=".85">${candles(coin==='btc'?11:23)}</g>
<g stroke="#39ff14" stroke-opacity=".12">${Array.from({length:12},(_,i)=>`<line x1="0" x2="1200" y1="${60*i+40}" y2="${60*i+40}"/>`).join('')}</g>
<ellipse cx="600" cy="640" rx="250" ry="34" fill="#000" opacity=".5" filter="url(#blur)"/>
<circle cx="600" cy="360" r="235" fill="#39ff14" opacity=".10" filter="url(#blur)"/>
<circle cx="600" cy="360" r="205" fill="url(#rim)"/><circle cx="600" cy="360" r="186" fill="url(#g)"/><circle cx="600" cy="360" r="168" fill="none" stroke="#9a6410" stroke-opacity=".55" stroke-width="3"/>
${coin==='btc'?`<text x="600" y="440" text-anchor="middle" font-family="DejaVu Sans,Arial,sans-serif" font-weight="800" font-size="250" fill="#7a4d08" opacity=".95">B</text><rect x="565" y="215" width="12" height="40" fill="#7a4d08"/><rect x="618" y="215" width="12" height="40" fill="#7a4d08"/><rect x="565" y="465" width="12" height="40" fill="#7a4d08"/><rect x="618" y="465" width="12" height="40" fill="#7a4d08"/>`
 :`<polygon points="600,215 515,365 600,415 685,365" fill="#7a4d08" opacity=".95"/><polygon points="600,215 685,365 600,330" fill="#a9690e"/><polygon points="515,395 600,445 685,395 600,505" fill="#7a4d08" opacity=".95"/>`}
</svg>`}
(async()=>{
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1200,height:750}});
 const fs=require('fs');fs.mkdirSync(R+'site/fotos',{recursive:true});
 for(const c of ['btc','eth']){await pg.setContent('<html><body style="margin:0;background:#000">'+page(c)+'</body></html>');await pg.waitForTimeout(300);await pg.screenshot({path:R+'site/fotos/'+c+'.jpg',type:'jpeg',quality:86});console.log(c,fs.statSync(R+'site/fotos/'+c+'.jpg').size,'bytes')}
 await b.close();
})();
