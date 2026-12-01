// Screenshots of the compact Fear & Greed + CME FedWatch block, the front page and the calendar tiles.
// Usage: node build/fed_shot.js <outdir>   (local server on :8767)
const {chromium}=require('playwright');
const out=process.argv[2]||'/tmp';
(async()=>{
 const b=await chromium.launch();
 for(const [name,w,h,lang] of [['d',1360,900,'en'],['m',390,844,'es']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  await pg.screenshot({path:out+'/front_'+name+'.png'});
  const fg=await pg.$('.fgw');
  if(fg){await fg.scrollIntoViewIfNeeded();await pg.waitForTimeout(300);const bx=await fg.boundingBox();console.log(name,'fgw box',Math.round(bx.width)+'x'+Math.round(bx.height));
   const h2=await pg.$('h2.dh:has(+ .fgw)');await pg.screenshot({path:out+'/fg_'+name+'.png',clip:{x:Math.max(0,bx.x-8),y:Math.max(0,bx.y-50),width:Math.min(w,bx.width+16),height:bx.height+60}})}
  else console.log(name,'NO .fgw');
  if(name==='d'){const ev=await pg.$('.ev2 .dt');if(ev){await ev.scrollIntoViewIfNeeded();const eb=await ev.boundingBox();await pg.screenshot({path:out+'/cal_d.png',clip:{x:Math.max(0,eb.x-300),y:Math.max(0,eb.y-30),width:640,height:150}})}else console.log('no .ev2 .dt')}
  console.log(name,lang,'errors',errs,'text',(await pg.evaluate(()=>{var e=document.querySelector('.fgw');return e?e.innerText.replace(/\s+/g,' ').slice(0,420):''})));
  await ctx.close();
 }
 await b.close();
})();
