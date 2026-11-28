const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,patch){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  await p.route('**/content.json',async r=>{const res=await r.fetch();const j=await res.json();patch(j);r.fulfill({response:res,body:JSON.stringify(j)})});
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2000);
  return p;
 }
 // plain link: no boxes
 let p=await mk({width:1280,height:900},null,j=>{j.signup={url:'https://example.com/join',privacy:''}});
 console.log('plain link -> boxes:',await p.$$eval('.sf1',e=>e.length),'| href:',await p.$eval('#sgn_go',e=>e.getAttribute('href')));
 await p.context().close();
 // template link: boxes, prefill
 p=await mk({width:1280,height:900},null,j=>{j.signup={url:'https://example.com/join?name={name}&email={email}',privacy:'https://example.com/p'}});
 console.log('template -> boxes:',await p.$$eval('.sf1',e=>e.length),'| disabled:',await p.$eval('#sgn_go',e=>e.getAttribute('aria-disabled')+' '+e.getAttribute('href')));
 await p.fill('#sgn_name','Ana García');await p.fill('#sgn_email','ana@');
 console.log('invalid email -> ',await p.$eval('#sgn_go',e=>e.getAttribute('aria-disabled')+' '+e.getAttribute('href')));
 await p.fill('#sgn_email','ana@example.com');
 console.log('valid email   -> ',await p.$eval('#sgn_go',e=>e.getAttribute('aria-disabled')+' '+e.getAttribute('href')));
 await p.locator('.sgn').scrollIntoViewIfNeeded();await p.waitForTimeout(400);await p.locator('.sgn').screenshot({path:'shots/sgn_tpl.png'});
 await p.context().close();
 // mobile ES
 p=await mk({width:390,height:844},'es',j=>{j.signup={url:'https://example.com/join?name={name}&email={email}',privacy:''}});
 await p.locator('.sgn').scrollIntoViewIfNeeded();await p.waitForTimeout(400);await p.locator('.sgn').screenshot({path:'shots/sgn_tpl_m.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),'| labels:',await p.$$eval('.sf1 span',e=>e.map(x=>x.textContent)));
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('FAIL',e);process.exit(1)});
