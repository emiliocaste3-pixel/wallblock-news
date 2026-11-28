const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch();const errs=[];
 for(const [name,vp,lang] of [['desktop',{width:1280,height:900},null],['mobile',{width:390,height:844},null],['es',{width:1280,height:900},'es']]){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push(name+' pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push(name+' console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  const has=await p.$('.fgw');
  if(!has){errs.push(name+': no .fgw');await ctx.close();continue}
  await p.evaluate(()=>document.querySelector('.fgw').scrollIntoView({block:'center'}));await p.waitForTimeout(500);
  await (await p.$('.fgw')).screenshot({path:'shots/fg_'+name+'.png'});
  if(name==='desktop')console.log('pills:',(await p.$$eval('.fgp',e=>e.map(x=>x.textContent))).join(' | '),'| gauge label:',await p.$eval('.fgg .lab',e=>e.textContent),'| number:',await p.$eval('.fgg .num',e=>e.textContent));
  if(name==='es')console.log('ES:',(await p.$$eval('.fgc h3, .fgr span',e=>e.map(x=>x.textContent.replace(/\s+/g,' ')))).join(' | '),'|',(await p.$$eval('.fgp',e=>e.map(x=>x.textContent))).join(' | '));
  if(name==='desktop')console.log('panels count:',await p.$$eval('.pn2 .pc',e=>e.length),'cols:',await p.$eval('.pn2',e=>getComputedStyle(e).gridTemplateColumns));
  await ctx.close();
 }
 console.log('ERRORS:',errs.length?errs:'none');
 await browser.close();
})().catch(e=>{console.error('FAIL',e);process.exit(1)});
