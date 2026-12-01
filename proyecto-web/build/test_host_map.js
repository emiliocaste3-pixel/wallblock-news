const {chromium}=require('playwright');
const base=process.argv[2]||'http://localhost:8767/index.html';
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function open(vp,lang){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});
  const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push('console: '+m.text())});
  p.on('response',r=>{if(r.status()>=400&&!/fonts\.g|\/_blob\//.test(r.url()))errs.push('HTTP '+r.status()+' '+r.url().slice(-60))});
  await p.route('**/fonts.g**',r=>r.abort());
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto(base,{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 // ---- desktop ----
 let p=await open({width:1280,height:900});
 await p.evaluate(()=>document.getElementById('bmount').scrollIntoView({block:'start'}));await p.waitForTimeout(2200);
 const box=await p.$('#bmount');
 await box.screenshot({path:'shots/hm_crypto_desktop.png'});
 console.log('src crypto:',await p.textContent('#bsrc'),'| legend:',await p.textContent('#blgl'),await p.textContent('#blgr'));
 console.log('tf buttons:',(await p.$$eval('#btf button',b=>b.map(x=>x.textContent+':'+(x.disabled?'off':'on')))).join(' '));
 await p.click('#bds [data-ds=stocks]');await p.waitForTimeout(1400);await box.screenshot({path:'shots/hm_stocks_desktop.png'});
 console.log('src stocks:',await p.textContent('#bsrc'),'| legend:',await p.textContent('#blgl'));
 await p.click('#bds [data-ds=metals]');await p.waitForTimeout(1400);await box.screenshot({path:'shots/hm_metals_desktop.png'});
 console.log('src metals:',await p.textContent('#bsrc'));
 // click a bubble => info panel
 await p.click('#bds [data-ds=crypto]');await p.waitForTimeout(1200);
 const cv=await p.$('#bcv');const cb=await cv.boundingBox();
 let found=false;
 for(let fy=0.2;fy<=0.8&&!found;fy+=0.08){for(let fx=0.15;fx<=0.85&&!found;fx+=0.07){await p.mouse.click(cb.x+cb.width*fx,cb.y+cb.height*fy);await p.waitForTimeout(60);found=await p.$eval('#binfo',e=>e.classList.contains('on'))}}
 console.log('info on:',await p.$eval('#binfo',e=>e.classList.contains('on')),'|',(await p.textContent('#binfo')).replace(/\s+/g,' ').slice(0,120));
 // full screen toggle
 await p.click('#bfull');await p.waitForTimeout(900);
 console.log('fullscreen on:',await p.$eval('#bov',e=>e.classList.contains('on')),'| fixed:',await p.$eval('#bov',e=>getComputedStyle(e).position));
 await p.screenshot({path:'shots/hm_full_desktop.png'});
 await p.click('#bclose');await p.waitForTimeout(700);
 console.log('back inline:',await p.$eval('#bov',e=>!e.classList.contains('on')&&e.classList.contains('inl')),'| position:',await p.$eval('#bov',e=>getComputedStyle(e).position));
 // re-render dash (section click) keeps the map
 await p.evaluate(()=>{document.querySelector('.sec2').click()});await p.waitForTimeout(1200);await p.evaluate(()=>document.getElementById('bmount').scrollIntoView({block:'start'}));await p.waitForTimeout(900);
 console.log('after section click, map still mounted:',await p.evaluate(()=>document.getElementById('bmount').contains(document.getElementById('bov'))));
 console.log('ERRORS desktop:',errs.length?errs:'none');
 await p.context().close();
 // ---- mobile ----
 const e0=errs.length;
 p=await open({width:390,height:844});
 await p.evaluate(()=>document.getElementById('bmount').scrollIntoView({block:'start'}));await p.waitForTimeout(2200);
 await p.screenshot({path:'shots/hm_crypto_mobile.png'});
 await p.click('#bds [data-ds=stocks]');await p.waitForTimeout(1400);await p.screenshot({path:'shots/hm_stocks_mobile.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 console.log('mobile errors:',errs.slice(e0).length?errs.slice(e0):'none');
 await p.context().close();
 // ---- Spanish ----
 const e1=errs.length;
 p=await open({width:1280,height:900},'es');
 await p.evaluate(()=>document.getElementById('bmount').scrollIntoView({block:'start'}));await p.waitForTimeout(2000);
 console.log('ES labels:',(await p.$$eval('#bds button',b=>b.map(x=>x.textContent.trim()))).join(' | '),'| full:',await p.textContent('#bfull'),'| sub:',(await p.textContent('#bsubc')).slice(0,70),'| src:',await p.textContent('#bsrc'));
 await (await p.$('#bmount')).screenshot({path:'shots/hm_es_desktop.png'});
 console.log('ES errors:',errs.slice(e1).length?errs.slice(e1):'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
