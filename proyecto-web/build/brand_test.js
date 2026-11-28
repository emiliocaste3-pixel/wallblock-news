const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:async()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,owner){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(owner)await p.addInitScript(OWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2400);
  return p;
 }
 let p=await mk({width:1280,height:900});
 console.log('header img:',await p.$eval('header.top img',e=>e.getAttribute('src')+' '+Math.round(e.getBoundingClientRect().width)+'px natural='+e.naturalWidth));
 await p.screenshot({path:'shots/brand_top.png',clip:{x:0,y:0,width:1280,height:230}});
 console.log('video src:',await p.$$eval('#topv video',e=>e.map(v=>v.getAttribute('src')+' poster='+v.getAttribute('poster'))));
 console.log('tikcard:',await p.$eval('#tkcard',e=>e.innerText.replace(/\s+/g,' ')+' | img natural='+e.querySelector('img').naturalWidth+' | link='+e.querySelector('a').href));
 await p.locator('#tkcard').scrollIntoViewIfNeeded();await p.waitForTimeout(500);await p.locator('#tkcard').screenshot({path:'shots/brand_tk.png'});
 console.log('order bottom:',await p.evaluate(()=>['#foot','#tkcard','#sitefoot'].map(s=>s+':'+Math.round(document.querySelector(s).getBoundingClientRect().top+scrollY)).join(' ')));
 // Ask Wallie as visitor: locked
 await p.evaluate(()=>{cat="Ask Wallie";tabs();list()});await p.waitForTimeout(400);
 console.log('visitor Ask Wallie:',await p.$eval('#list',e=>e.innerText.replace(/\s+/g,' ').slice(0,260)));
 await p.evaluate(()=>{cat="WallBlock Chat";tabs();list()});await p.waitForTimeout(400);
 console.log('visitor WallBlock Chat locked:',await p.$eval('#list h2',e=>e.textContent));
 await p.locator('#list').screenshot({path:'shots/wallie_lock.png'});
 // tour (how to use) steps 7 and 8 in EN
 console.log('tour EN:',await p.evaluate(()=>[STEPS[6],STEPS[7]].map(x=>x[1]+': '+x[2])));
 await p.context().close();
 p=await mk({width:1280,height:900},'es');
 console.log('tour ES:',await p.evaluate(()=>[STEPS_ES[6],STEPS_ES[7]].map(x=>x[1]+': '+x[2])));
 await p.evaluate(()=>{cat="Ask Wallie";tabs();list()});await p.waitForTimeout(400);
 console.log('ES lock:',await p.$eval('#list h2',e=>e.textContent));
 await p.context().close();
 p=await mk({width:1280,height:900},'ko');
 console.log('tour KO:',await p.evaluate(()=>I18N.ko.st[6][0]+' | '+I18N.ko.st[7][0]));
 await p.context().close();
 // owner still has the chat
 p=await mk({width:1280,height:900},null,true);await p.waitForTimeout(1500);
 await p.evaluate(()=>{cat="Ask Wallie";tabs();list()});await p.waitForTimeout(500);
 console.log('owner Ask Wallie has chat input:',!!(await p.$('#cq')),'| badge:',await p.$eval('#list .badge',e=>e.textContent).catch(()=>'-'));
 await p.context().close();
 // mobile header
 p=await mk({width:390,height:844});
 await p.screenshot({path:'shots/brand_top_m.png',clip:{x:0,y:0,width:390,height:260}});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 // sub pages
 for(const pg of ['registro','pago','app','links']){const q=await mk({width:900,height:700});await q.goto('http://localhost:8767/'+pg+'.html',{waitUntil:'load'});await q.waitForTimeout(800);console.log(pg,'logo img:',await q.$eval('img.logo',e=>e.naturalWidth+'px natural, radius '+getComputedStyle(e).borderRadius).catch(()=>'MISSING'));if(pg==='registro')await q.screenshot({path:'shots/registro_logo.png',clip:{x:0,y:0,width:900,height:160}});await q.context().close()}
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
