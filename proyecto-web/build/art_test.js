const {chromium}=require('playwright');
const SLOWOWNER=()=>{window.claude={use:async n=>{await new Promise(r=>setTimeout(r,1800));if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};if(n==='assets')return {upload:async f=>({id:'a1',url:'assets/avatar-wallie.webp',sizeBytes:f.size,contentType:f.type})};return null}}};
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,owner){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource|media|codec/i.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(owner)await p.addInitScript(SLOWOWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 let p=await mk({width:1280,height:900});
 console.log('top news:',(await p.$$eval('#list .card.news h2',e=>e.slice(0,4).map(x=>x.textContent.slice(0,60)))));
 console.log('videos heading:',await p.$eval('#dash2 .dh:nth-of-type(2)',e=>e.textContent).catch(()=>'n/a'));
 console.log('shelf:',await p.$$eval('.fvc',e=>e.map(f=>f.className+' '+Math.round(f.getBoundingClientRect().width)+'x'+Math.round(f.getBoundingClientRect().height))));
 await p.locator('.fv2').scrollIntoViewIfNeeded();await p.waitForTimeout(600);await p.locator('.fv2').screenshot({path:'shots/art_shelf.png'});
 // Geopolitics section
 await p.evaluate(()=>{[...document.querySelectorAll('.sec2')].find(b=>/Geopolitics/i.test(b.textContent)).click()});await p.waitForTimeout(700);
 console.log('Geopolitics filter ->',await p.$$eval('#list .card.news h2',e=>e.length),'stories; first:',await p.$eval('#list .card.news h2',e=>e.textContent.slice(0,70)));
 console.log('plans premium price shown?',await p.evaluate(()=>{const s=document.body.innerText;return /49\.99/.test(s)}));
 await p.context().close();
 // mobile shelf
 p=await mk({width:390,height:844});
 await p.locator('.fv2').scrollIntoViewIfNeeded();await p.waitForTimeout(600);await p.locator('.fv2').screenshot({path:'shots/art_shelf_m.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 await p.context().close();
 // owner, slow capability resolve
 p=await mk({width:1280,height:900},null,true);
 await p.waitForTimeout(6000);
 console.log('owner after slow resolve: qadd visible =',await p.$eval('#qadd',e=>!e.hidden),'| signup setup card =',!!(await p.$('.sgn.own')),'| upload label =',!!(await p.$('.fvb label[for=vup2]')));
 await p.waitForTimeout(3800);await p.click('[data-qa="story"]');await p.waitForTimeout(500);
 console.log('editor tab:',await p.$eval('#edt .on',e=>e.textContent),'| first story title:',await p.inputValue('[data-k="news.0.title"]'));
 await p.fill('[data-k="news.0.title"]','Test article');
 await p.fill('[data-k="news.0.text"]','Short summary.');
 await p.fill('[data-k="news.0.url"]','https://example.com/source');
 await p.fill('[data-k="news.0.body"]','First paragraph.\n\nSecond paragraph.');
 await p.setInputFiles('[data-nimg="0"]',{name:'pic.jpg',mimeType:'image/jpeg',buffer:Buffer.from('x')});await p.waitForTimeout(500);
 console.log('image after upload:',await p.evaluate(()=>S.news[0].image));
 await p.fill('[data-k="news.0.image_alt"]','Wallie');
 await p.click('#edclose');await p.waitForTimeout(400);
 console.log('public card:',await p.$eval('#list .card.news',e=>({img:!!e.querySelector('img.nimg'),details:!!e.querySelector('details.nbody'),paras:e.querySelectorAll('.nbt p').length,src:e.querySelector('.nsrc')&&e.querySelector('.nsrc').getAttribute('href')})));
 await p.locator('#list .card.news').first().screenshot({path:'shots/art_card.png'});
 await p.click('#edit');await p.waitForTimeout(200);await p.click('#save');await p.waitForTimeout(500);
 console.log('saved first story:',await p.evaluate(()=>{const n=JSON.parse(window.__pub['content.json'].content).news[0];return JSON.stringify({t:n.title,u:n.url,b:n.body&&n.body.length,i:n.image})}));
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
