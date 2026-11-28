const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,1000,'d'],[900,900,'t'],[390,844,'m']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();
  const errs=[];
  pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});
  await pg.waitForTimeout(1500);
  const q=await pg.$('#qrrow');
  if(q){await q.scrollIntoViewIfNeeded();await pg.waitForTimeout(400);await q.screenshot({path:'brand/tg_'+tag+'.png'})}
  const info=await pg.evaluate(()=>({cards:document.querySelectorAll('#qrrow .qrc').length,tg:[...document.querySelectorAll('#qrrow a')].map(a=>a.getAttribute('href')),hscroll:document.documentElement.scrollWidth>innerWidth}));
  console.log(tag,JSON.stringify(info),'errors',errs);
  await ctx.close();
 }
 await b.close();
})();
