const {chromium}=require('playwright');
const PNG=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==','base64');
(async()=>{
 const browser=await chromium.launch();
 const errs=[];
 async function mk(vp,owner){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});
  const page=await ctx.newPage();
  page.on('pageerror',e=>errs.push('pageerror: '+e.message));
  page.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push('console: '+m.text())});
  await page.route('**/_blob/**',r=>r.fulfill({status:200,contentType:'image/png',body:PNG}));
  await page.route('**/fonts.g**',r=>r.abort());
  if(owner)await page.addInitScript(()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}});
  await page.goto('http://localhost:8765/index.html',{waitUntil:'load'});
  await page.waitForTimeout(1200);
  return page;
 }
 // ---- viewer, desktop ----
 let p=await mk({width:1280,height:900},false);
 const info=await p.evaluate(()=>({headline:document.getElementById('head').innerText.slice(0,160),tape:document.getElementById('tapein').innerText.slice(0,200),news0:S.news[0].title,newsN:S.news.length,videos:S.videos.map(v=>v.title),hero:S.heroVideo,asof:S.bubbles.asof,team:!!document.getElementById('team').innerHTML}));
 console.log('VIEWER',JSON.stringify(info,null,1));
 await p.screenshot({path:'shots/home_desktop.png'});
 await p.click('[data-bubbles]');await p.waitForTimeout(1500);
 const src1=await p.textContent('#bsrc');const tfdis=await p.$$eval('#btf button',b=>b.map(x=>x.textContent+':'+(x.disabled?'off':'on')));
 console.log('CRYPTO src:',src1,'| tf:',tfdis.join(' '));
 await p.screenshot({path:'shots/map_crypto_desktop.png'});
 await p.click('#bds [data-ds=stocks]');await p.waitForTimeout(1200);
 console.log('STOCKS src:',await p.textContent('#bsrc'),'| period:',await p.textContent('#bper'));
 await p.screenshot({path:'shots/map_stocks_desktop.png'});
 await p.click('#bds [data-ds=metals]');await p.waitForTimeout(1200);
 console.log('METALS src:',await p.textContent('#bsrc'),'| sub:',(await p.textContent('#bsubm')).slice(0,120));
 await p.screenshot({path:'shots/map_metals_desktop.png'});
 await p.click('#bclose');
 // chart modal for S&P 500
 await p.click('.t[data-i="0"]');await p.waitForTimeout(500);
 console.log('CHART text:',(await p.innerText('#tour')).replace(/\n/g,' | ').slice(0,260));
 await p.screenshot({path:'shots/chart_desktop.png'});
 await p.keyboard.press('Escape');
 // videos tab
 await p.evaluate(()=>{cat='Videos';tabs();list()});await p.waitForTimeout(500);
 console.log('VIDEOS cards:',await p.$$eval('#list .card',c=>c.length));
 console.log('ERRORS (viewer desktop):',errs.length?errs:'none');
 await p.context().close();
 // ---- viewer, mobile ----
 const e0=errs.length;
 p=await mk({width:390,height:844},false);
 await p.screenshot({path:'shots/home_mobile.png'});
 await p.click('[data-bubbles]');await p.waitForTimeout(1200);
 await p.screenshot({path:'shots/map_crypto_mobile.png'});
 await p.click('#bds [data-ds=stocks]');await p.waitForTimeout(1200);
 await p.screenshot({path:'shots/map_stocks_mobile.png'});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth);
 console.log('mobile no horizontal scroll:',ov,'| new errors:',errs.slice(e0));
 await p.context().close();
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
