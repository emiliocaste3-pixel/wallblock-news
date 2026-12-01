const {chromium}=require('playwright');
const base='http://localhost:8767/index.html';
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,owner,lang){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});
  const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push('console: '+m.text())});
  p.on('response',r=>{if(r.status()>=400&&!/fonts\.g|\/_blob\//.test(r.url()))errs.push('HTTP '+r.status()+' '+r.url().slice(-60))});
  await p.route('**/fonts.g**',r=>r.abort());
  if(owner)await p.addInitScript(OWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto(base,{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 // ---------- viewer: every tab ----------
 let p=await mk({width:1280,height:900},false);
 for(const c of ['Calendar','Videos','Plans','Ask Wallie','WallBlock Chat','Favorites','Crypto','ETFs']){
  await p.evaluate(x=>{cat=x;KW=null;tabs();list()},c).catch(async()=>{});
 }
 // use the real tab buttons instead (cat may be scoped)
 const tabNames=await p.$$eval('#tabs button',b=>b.map(x=>x.textContent.trim()));
 console.log('TABS:',tabNames.join(' | '));
 for(const t of ['Calendar','Videos','Plans','Crypto']){
  const b=await p.$(`#tabs button:has-text("${t}")`);if(!b){console.log('no tab',t);continue}
  await b.click();await p.waitForTimeout(500);
  const n=await p.$$eval('#list > *',e=>e.length);console.log('tab',t,'-> children',n);
 }
 await p.evaluate(()=>window.scrollTo(0,0));
 // ---------- Markets window ----------
 await p.click('nav a:has-text("Markets"), #nav2 a:has-text("Markets"), [data-go="markets"]').catch(()=>{});await p.waitForTimeout(700);
 await p.screenshot({path:'shots/h_markets.png'});
 // ---------- chart popup ----------
 await p.keyboard.press('Escape');
 await p.evaluate(()=>{const t=document.querySelector('#tick .t[data-i]');if(t)t.click()});await p.waitForTimeout(500);
 console.log('chart popup:',(await p.innerText('#tour').catch(()=>'')).replace(/\n+/g,' | ').slice(0,200));
 await p.screenshot({path:'shots/h_chart.png'});
 console.log('ERRORS viewer:',errs.length?errs.slice(0,8):'none');
 await p.context().close();
 // ---------- owner: editor ----------
 const e0=errs.length;
 p=await mk({width:1280,height:900},true);
 console.log('edit btn:',await p.isVisible('#edit'));
 await p.click('#edit');await p.waitForTimeout(300);
 console.log('EDITOR tabs:',(await p.$$eval('#edt button',b=>b.map(x=>x.textContent))).join(' | '));
 await p.click('#edt [data-t="News"]');await p.waitForTimeout(300);
 const before=await p.evaluate(()=>S.news.slice(0,4).map(n=>n.title.slice(0,28)));
 const dn=await p.$('#edb [data-a="down"][data-c="news"][data-i="0"]');await dn.scrollIntoViewIfNeeded();await dn.click();await p.waitForTimeout(400);
 const after=await p.evaluate(()=>S.news.slice(0,4).map(n=>n.title.slice(0,28)));
 console.log('drag before:',JSON.stringify(before));console.log('drag after :',JSON.stringify(after));
 await p.click('#edt [data-t="Heat map"]');await p.waitForTimeout(300);
 await p.screenshot({path:'shots/h_editor_heat.png'});
 const ta=await p.$('#hm_stocks');let txt=await ta.inputValue();
 txt=txt.replace(/^TSLA,Tesla,400,5\.22,1\.79$/m,'TSLA,Tesla,410.5,-3.1,1.79');await ta.fill(txt);
 await p.click('[data-a="hmapply"][data-c="stocks"]');await p.waitForTimeout(400);
 console.log('TSLA:',JSON.stringify(await p.evaluate(()=>S.stocks.coins.find(c=>c.s==='TSLA'))));
 await p.fill('[data-k="stocks.asof"]','Nov 28, 2026, test');
 console.log('asof twins:',JSON.stringify(await p.evaluate(()=>[S.stocks.asof_es,S.stocks.asof_ko])));
 await p.fill('[data-k="metals.coins.0.p"]','3700.5');
 await p.click('#edt [data-t="Videos"]');await p.waitForTimeout(300);
 console.log('top video field:',await p.inputValue('[data-k="heroVideo"]'));
 await p.click('#save');await p.waitForTimeout(500);
 const saved=await p.evaluate(()=>{const j=JSON.parse(window.__pub['content.json'].content);return {news0:j.news[0].title.slice(0,28),stocks:j.stocks.coins.length,tsla:j.stocks.coins.find(c=>c.s==='TSLA').d1,gold:j.metals.coins[0].p,videos:j.videos.length,panels:j.panels.items.length,heat:!!j.heatCrypto}});
 console.log('SAVED:',JSON.stringify(saved),'| status:',await p.textContent('#stat'));
 await p.click('#edclose');await p.waitForTimeout(300);
 // map reflects edit
 await p.evaluate(()=>document.getElementById('bmount').scrollIntoView({block:'start'}));await p.waitForTimeout(1500);
 await p.click('#bds [data-ds=stocks]');await p.waitForTimeout(1200);
 console.log('map src after edit:',await p.textContent('#bsrc'));
 console.log('ERRORS owner:',errs.slice(e0).length?errs.slice(e0):'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
