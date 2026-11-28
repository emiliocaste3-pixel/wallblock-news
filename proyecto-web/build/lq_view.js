const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,1000,'d'],[390,900,'m']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{var w=document.getElementById('lqw');window.scrollTo(0,w.getBoundingClientRect().top+scrollY-60)});await pg.waitForTimeout(700);
  await pg.screenshot({path:'/tmp/lq_'+tag+'.png'});
  console.log(tag,'errors',errs);await ctx.close();
 }
 await b.close();
})();
