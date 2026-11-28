const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,900,'d'],[390,844,'m']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{var e=document.getElementById('wb4latest');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-90)});await pg.waitForTimeout(500);
  const r=await pg.evaluate(()=>{var t=document.querySelector('.fr.feat .frt').getBoundingClientRect();return {w:Math.round(t.width),h:Math.round(t.height)}});
  console.log(tag,'featured photo box',JSON.stringify(r));
  await pg.screenshot({path:'/tmp/feat_'+tag+'.png'});
  await ctx.close();
 }
 await b.close();
})();
