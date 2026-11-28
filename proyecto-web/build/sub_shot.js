const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,owner,patch){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(patch)await p.route('**/content.json',async r=>{const res=await r.fetch();const j=await res.json();patch(j);r.fulfill({response:res,body:JSON.stringify(j)})});
  if(owner)await p.addInitScript(OWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 // 1) visitor, no link -> hidden
 let p=await mk({width:1280,height:900});
 console.log('visitor, no link: sgn present =',!!(await p.$('.sgn')));
 await p.context().close();
 // 2) visitor with link
 p=await mk({width:1280,height:900},null,false,j=>{j.signup={url:'https://example.com/join',privacy:'https://example.com/privacy'}});
 console.log('visitor, link: sgn =',!!(await p.$('.sgn')),'| href =',await p.$eval('.sgn .sbtn',e=>e.getAttribute('href')+' target='+e.target+' rel='+e.rel),'| privacy =',await p.$eval('.sfine a',e=>e.getAttribute('href')));
 console.log('plans:',(await p.$$eval('.spl',e=>e.map(x=>x.innerText.replace(/\s+/g,' ')))).join(' || '));
 await p.evaluate(()=>document.querySelector('.sgn').scrollIntoView({block:'center'}));await p.waitForTimeout(400);
 await p.screenshot({path:'shots/sgn_desktop.png'});
 await p.context().close();
 // 2b) invalid (http / javascript) link stays hidden
 p=await mk({width:1280,height:900},null,false,j=>{j.signup={url:'javascript:alert(1)',privacy:''}});
 console.log('javascript: link hidden =',!(await p.$('.sgn')));
 await p.context().close();
 // 3) mobile + ES
 p=await mk({width:390,height:844},'es',false,j=>{j.signup={url:'https://example.com/join',privacy:''}});
 await p.evaluate(()=>document.querySelector('.sgn').scrollIntoView({block:'center'}));await p.waitForTimeout(400);
 await p.screenshot({path:'shots/sgn_mobile_es.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),'| ES:',await p.$eval('.sgn',e=>e.innerText.replace(/\s+/g,' ')));
 await p.context().close();
 // 4) owner, no link -> setup card -> opens editor on Signup tab
 p=await mk({width:1280,height:900},null,true);
 console.log('owner, no link: card =',!!(await p.$('.sgn.own')));
 await p.evaluate(()=>document.querySelector('.sgn').scrollIntoView({block:'center'}));await p.waitForTimeout(300);
 await p.screenshot({path:'shots/sgn_owner.png'});
 await p.click('[data-sgn="setup"]');await p.waitForTimeout(400);
 console.log('editor open on tab:',await p.$eval('#edt .on',e=>e.textContent),'| fields:',await p.$$eval('#edb [data-k]',e=>e.map(x=>x.getAttribute('data-k'))));
 await p.fill('[data-k="signup.url"]','https://example.com/subscribe');
 await p.click('#edclose');await p.waitForTimeout(400);
 console.log('after setting link: public card =',await p.$eval('.sgn',e=>e.className+' | '+e.querySelector('.sbtn').getAttribute('href')));
 await p.click('#edit');await p.waitForTimeout(200);await p.click('#save');await p.waitForTimeout(500);
 console.log('saved signup:',await p.evaluate(()=>JSON.stringify(JSON.parse(window.__pub['content.json'].content).signup)));
 // 5) plans view: Premium has no price
 await p.click('#edclose');await p.waitForTimeout(200);
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
