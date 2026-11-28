const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 let p=await mk({width:1280,height:900});
 console.log('featured figs:',await p.$$eval('.fvc',e=>e.map(x=>x.className+' | '+x.innerText.trim()+' | poster='+x.querySelector('video').getAttribute('poster'))));
 await p.evaluate(()=>document.querySelector('.fv2').scrollIntoView({block:'center'}));await p.waitForTimeout(600);
 console.log('sizes:',await p.$$eval('.fvc video',e=>e.map(v=>Math.round(v.getBoundingClientRect().width)+'x'+Math.round(v.getBoundingClientRect().height))));
 await p.screenshot({path:'shots/vid_home.png'});
 // videos tab
 await p.evaluate(()=>{const b=[...document.querySelectorAll('.tabs .tab,.tab')].find(x=>x.textContent.trim().endsWith('Videos'));b&&b.click()});await p.waitForTimeout(700);
 console.log('video cards:',await p.$$eval('#list .card',e=>e.length),await p.$$eval('#list .card video',e=>e.map(v=>v.className+' '+Math.round(v.getBoundingClientRect().width)+'x'+Math.round(v.getBoundingClientRect().height))));
 await p.screenshot({path:'shots/vid_tab.png'});
 await p.context().close();
 p=await mk({width:390,height:844});
 await p.evaluate(()=>document.querySelector('.fv2').scrollIntoView({block:'center'}));await p.waitForTimeout(600);
 await p.screenshot({path:'shots/vid_mobile.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 await p.context().close();
 p=await mk({width:1280,height:900},'es');
 console.log('ES captions:',await p.$$eval('.fvc figcaption',e=>e.map(x=>x.textContent)));
 await p.context().close();
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
