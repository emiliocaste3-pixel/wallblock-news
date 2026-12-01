const {chromium}=require('playwright');
const base='http://localhost:8767/index.html';
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang){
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
 // Markets window (crypto)
 let p=await mk({width:1280,height:900});
 await p.evaluate(()=>{const b=[...document.querySelectorAll('[data-go="markets"],.wb4-nav [data-go]')].find(x=>/Markets/i.test(x.textContent));if(b)b.click()});await p.waitForTimeout(600);
 await p.keyboard.press('Escape');
 await p.evaluate(()=>{const s=[...document.querySelectorAll('.sec2')].find(x=>/Crypto/.test(x.textContent));if(s)s.click()});await p.waitForTimeout(900);
 await p.screenshot({path:'shots/f_markets_crypto.png'});
 await p.keyboard.press('Escape');
 // dashboard crop: featured video + panels
 await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);
 await p.evaluate(()=>document.querySelector('.fv2').scrollIntoView({block:'start'}));await p.waitForTimeout(600);
 await p.screenshot({path:'shots/f_dash_desktop.png'});
 console.log('featured video grid cols:',await p.$eval('.fv2',e=>getComputedStyle(e).gridTemplateColumns));
 await p.context().close();
 // Spanish
 p=await mk({width:1280,height:900},'es');
 await p.screenshot({path:'shots/f_es_top.png'});
 await p.evaluate(()=>document.querySelector('.pn2').scrollIntoView({block:'center'}));await p.waitForTimeout(600);
 await p.screenshot({path:'shots/f_es_panels.png'});
 console.log('ES panels:',(await p.$$eval('.pn2 .pc',e=>e.map(x=>x.innerText.replace(/\s+/g,' ').slice(0,90)))).join('\n   '));
 await p.context().close();
 // mobile home + dash
 p=await mk({width:390,height:844});
 await p.screenshot({path:'shots/f_mobile_top.png'});
 await p.evaluate(()=>document.querySelector('.fv2').scrollIntoView({block:'start'}));await p.waitForTimeout(600);
 await p.screenshot({path:'shots/f_mobile_dash.png'});
 await p.context().close();
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('FAIL',e);process.exit(1)});
