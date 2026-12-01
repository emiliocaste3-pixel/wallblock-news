// Tests: footer "Questions and suggestions" form (7 languages), contact email, no Telegram bot left, QR cards.
// Usage: node build/contact_test.js <outdir>   (local server on :8767)
const {chromium}=require('playwright');
const out=process.argv[2]||'/tmp';
(async()=>{
 const b=await chromium.launch();const errs=[];
 for(const l of ['en','es','fr','it','pt','zh','ko']){
  const ctx=await b.newContext({viewport:{width:l==='es'?390:1280,height:900},isMobile:l==='es',hasTouch:l==='es'});
  await ctx.addInitScript(x=>{try{localStorage.setItem('site_lang',x)}catch(e){}},l);
  const p=await ctx.newPage();p.on('pageerror',e=>errs.push(l+' pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push(l+' console: '+m.text())});
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(1600);
  const btn=await p.$('#wb-feedback-open');
  if(!btn){console.log(l,'NO BUTTON');await ctx.close();continue}
  await btn.scrollIntoViewIfNeeded();
  if(l==='en'||l==='es')await p.screenshot({path:out+'/foot_'+l+'.png'});
  await btn.click();await p.waitForTimeout(300);
  const open=await p.evaluate(()=>{var d=document.getElementById('wb-feedback-dialog');return d&&d.open});
  await p.fill('#wb-feedback [name=email]','lector@example.com');
  await p.fill('#wb-feedback [name=message]','Hola, una pregunta sobre el calendario.');
  await p.click('#wb-feedback-submit');await p.waitForTimeout(200);
  const r=await p.evaluate(()=>({title:document.getElementById('wb-feedback-title').textContent,direct:document.getElementById('wb-feedback-direct').textContent.trim(),prev:document.getElementById('wb-feedback-preview').textContent.split('\n').slice(0,2).join(' / '),href:decodeURIComponent(document.getElementById('wb-send-draft').getAttribute('href')).slice(0,120),status:document.getElementById('wb-feedback-status').textContent}));
  console.log(l,'open',open,JSON.stringify(r));
  if(l==='en'||l==='es')await p.screenshot({path:out+'/dlg_'+l+'.png'});
  if(l==='en'){
   await p.keyboard.press('Escape');await p.waitForTimeout(200);
   const g=await p.evaluate(()=>({tg:/telegram|t\.me|emiwallie/i.test(document.querySelector('.qrr')?.innerHTML||'')+''+(document.querySelector('.soc2')?.innerHTML||''),qrc:document.querySelectorAll('.qrr .qrc').length,contact:[...document.querySelectorAll('#sitefoot a')].map(a=>a.textContent+'→'+a.getAttribute('href')),socials:[...document.querySelectorAll('.soc2 a')].map(a=>a.getAttribute('aria-label')||a.textContent.trim())}));
   console.log('en footer/QR/socials:',JSON.stringify(g));
  }
  await ctx.close();
 }
 console.log('errors',errs);
 await b.close();
})();
