const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,patch){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(patch)await p.route('**/content.json',async r=>{const res=await r.fetch();const j=await res.json();patch(j);r.fulfill({response:res,body:JSON.stringify(j)})});
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2300);
  return p;
 }
 let p=await mk({width:1280,height:900});
 console.log('topv videos:',await p.$$eval('#topv .tvc',e=>e.map(f=>f.className+' | '+f.innerText.trim()+' | '+f.querySelector('video').getAttribute('src')+' | poster='+f.querySelector('video').getAttribute('poster'))));
 console.log('hero hidden:',await p.$eval('#herov',e=>getComputedStyle(e).display),'| bk2 height:',await p.$eval('#bk2',e=>Math.round(e.getBoundingClientRect().height)));
 console.log('order (top→bottom):',await p.evaluate(()=>['header.top','#bk2','#topv','.lead','#dash2'].map(s=>{const e=document.querySelector(s);return s+':'+Math.round(e.getBoundingClientRect().top)}).join(' ')));
 await p.screenshot({path:'shots/top_d.png'});
 // plans
 await p.evaluate(()=>{cat="Plans";tabs();list()});await p.waitForTimeout(500);
 console.log('plans cards:',await p.$$eval('.pc',e=>e.map(c=>c.innerText.replace(/\s+/g,' ').slice(0,170))));
 console.log('compare rows:',await p.$$eval('.cmp tbody tr',e=>e.map(r=>r.innerText.replace(/\s+/g,' '))));
 console.log('faq:',await p.$$eval('.faq summary',e=>e.map(x=>x.textContent)));
 console.log('note:',await p.$eval('#list .note',e=>e.textContent));
 console.log('any $ price in plans view:',await p.$eval('#list',e=>/\$\s?\d{2}\.\d\d/.test(e.innerText)));
 await p.locator('#list').screenshot({path:'shots/plans_d.png'});
 // Pro CTA with no signup link -> toast
 await p.click('[data-proemail]');await p.waitForTimeout(500);
 console.log('toast without link:',await p.textContent('#toast'));
 // Premium -> checkout view
 await p.evaluate(()=>{cat="Plans";tabs();list()});await p.waitForTimeout(300);
 await p.click('[data-pay]');await p.waitForTimeout(400);
 console.log('checkout view:',await p.$eval('#list',e=>e.innerText.replace(/\s+/g,' ').slice(0,420)),'| has pago link:',await p.$eval('#list',e=>!!e.querySelector('a[href*="pago.html"]')));
 await p.context().close();
 // with signup link: Pro CTA scrolls to the signup section
 p=await mk({width:1280,height:900},null,j=>{j.signup={url:'https://example.com/join',privacy:''}});
 await p.evaluate(()=>{cat="Plans";tabs();list()});await p.waitForTimeout(400);
 await p.click('[data-proemail]');await p.waitForTimeout(1200);
 console.log('after Pro CTA: category =',await p.evaluate(()=>cat),'| signup in view =',await p.evaluate(()=>{const r=document.querySelector('.sgn').getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}));
 await p.context().close();
 // Spanish
 p=await mk({width:1280,height:900},'es');
 await p.evaluate(()=>{cat="Plans";tabs();list()});await p.waitForTimeout(500);
 console.log('ES plans:',await p.$$eval('.pc',e=>e.map(c=>c.innerText.replace(/\s+/g,' ').slice(0,150))));
 console.log('ES note:',await p.$eval('#list .note',e=>e.textContent));
 console.log('ES topv captions:',await p.$$eval('#topv figcaption',e=>e.map(x=>x.textContent)));
 await p.context().close();
 // mobile
 p=await mk({width:390,height:844});
 await p.screenshot({path:'shots/top_m.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),'| topv layout:',await p.$eval('#topv',e=>getComputedStyle(e).display));
 await p.context().close();
 // pago.html
 p=await mk({width:1100,height:900});
 await p.goto('http://localhost:8767/pago.html?plan=premium',{waitUntil:'load'});await p.waitForTimeout(1200);
 console.log('pago text:',await p.evaluate(()=>document.body.innerText.replace(/\s+/g,' ').slice(0,700)));
 console.log('pago $ prices:',await p.evaluate(()=>document.body.innerText.match(/\$\d+\.\d\d/g)));
 await p.screenshot({path:'shots/pago.png'});
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
