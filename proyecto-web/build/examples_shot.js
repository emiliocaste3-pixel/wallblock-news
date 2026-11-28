const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,1000,'d'],[390,900,'m']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1800);
  await pg.evaluate(()=>window.scrollTo(0,0));await pg.waitForTimeout(300);
  await pg.screenshot({path:'/tmp/ejemplo_'+tag+'.png'});
  await ctx.close();
 }
 await b.close();
})();
