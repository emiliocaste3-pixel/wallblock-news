// Prueba la web en un navegador (Playwright): errores, archivos que faltan, noticias, video, tour.
// Uso: cambiar ROOT a la carpeta de la web (p. ej. ../sitio-2026-12-03) y ejecutar con node.
const {chromium}=require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const SP=__dirname,ROOT=SP+'/full';
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.mp4':'video/mp4','.ico':'image/x-icon','.webmanifest':'application/manifest+json','.mp3':'audio/mpeg'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p='/index.html';const f=path.join(ROOT,p);fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(8768);
(async()=>{const b=await chromium.launch();
for(const [name,vp] of [['mobile',{width:390,height:844}],['desktop',{width:1280,height:900}]]){
 const pg=await b.newPage({viewport:vp});const errs=[],miss=[];
 pg.on('pageerror',e=>errs.push('PAGEERROR '+e.message));
 pg.on('console',m=>{if(m.type()==='error'&&!/net::ERR|Failed to load resource/.test(m.text()))errs.push('CONSOLE '+m.text().slice(0,150))});
 pg.on('response',r=>{if(r.status()>=400&&r.url().includes('localhost:8768')&&!/api\//.test(r.url()))miss.push(r.status()+' '+r.url().replace('http://localhost:8768',''))});
 await pg.route(/api\/prices/,r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({data:[{s:'BTC',p:51234.5,d1:-13.2},{s:'ETH',p:1552.3,d1:-9.1},{s:'SOL',p:118.42,d1:-10.5}]})}));
 await pg.route(/coingecko|yahoo|googleapis|gstatic|tradingview|api\/quotes|api\/wallie/,r=>r.abort());
 await pg.goto('http://localhost:8768/',{waitUntil:'load'});await pg.waitForTimeout(1800);
 const o={};
 o.title=await pg.title();
 o.favicon=await pg.evaluate(()=>[...document.querySelectorAll('link[rel=icon]')].map(l=>l.getAttribute('href').slice(0,30)));
 o.news=await pg.locator('.card.news').count();
 o.chips=await pg.evaluate(()=>[...document.querySelectorAll('.tg-x')].map(x=>x.textContent));
 o.h2=await pg.evaluate(()=>[...document.querySelectorAll('.card.news h2')].map(x=>x.textContent.slice(0,45)));
 o.topv=await pg.locator('#topv > figure').count()+' fig; more='+await pg.locator('#topv .tvi').count();
 o.headBanner=await pg.evaluate(()=>{const e=document.querySelector('.lead #head');return e?getComputedStyle(e).backgroundImage.slice(0,50):'none'});
 o.tts=await pg.evaluate(()=>typeof TTS!=='undefined'?TTS:'n/a');
 o.officialTab=await pg.evaluate(()=>[...document.querySelectorAll('button,a')].filter(x=>/Official|Oficial/.test(x.textContent)&&x.offsetParent).length);
 o.liquidity=await pg.evaluate(()=>/liquidation map|mapa de liquid/i.test(document.body.innerText));
 o.finviz=await pg.evaluate(()=>/finviz\.com\/calendar/.test(document.documentElement.outerHTML));
 console.log(name,JSON.stringify(o,null,1));
 // Official tab click
 const ot=pg.locator('button,a').filter({hasText:/^\W*(Official|Oficial)\W*$/}).filter({visible:true}).first();
 if(await ot.count()){await ot.click();await pg.waitForTimeout(600);console.log(name,'official cards:',await pg.locator('.card').count(),'| orgchips:',await pg.locator('.og').count());await pg.screenshot({path:SP+'/t3_'+name+'_official.png'})}
 // tour
 const tour=pg.locator('button').filter({hasText:/How to use|Cómo usar/}).filter({visible:true}).first();
 if(await tour.count()){await tour.click();await pg.waitForTimeout(700);console.log(name,'tour img:',await pg.locator('#tour .demo img').count(),'src:',await pg.locator('#tour .demo img').first().getAttribute('src').catch(()=>null));await pg.screenshot({path:SP+'/t3_'+name+'_tour.png'});await pg.keyboard.press('Escape')}
 await pg.evaluate(()=>scrollTo(0,0));await pg.waitForTimeout(200);await pg.screenshot({path:SP+'/t3_'+name+'_top.png'});
 console.log(name,'ERRORS:',errs.length?errs:'none','| MISSING:',miss.length?miss:'none');
 await pg.close()}
await b.close();srv.close()})();
