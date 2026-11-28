const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const p of ['navy','neon']){
  for(const [w,h,tag] of [[1360,900,'d'],[390,844,'m']]){
   const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});
   await ctx.addInitScript(v=>{try{localStorage.setItem('pal',v)}catch(e){}},p);
   const pg=await ctx.newPage();
   const errs=[];pg.on('pageerror',e=>errs.push(e.message));
   await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});
   await pg.waitForTimeout(1500);
   const dp=await pg.evaluate(()=>document.documentElement.getAttribute('data-p'));
   await pg.screenshot({path:`brand/theme_${p}_${tag}_top.png`});
   await pg.evaluate(()=>window.scrollTo(0,1500));await pg.waitForTimeout(500);
   await pg.screenshot({path:`brand/theme_${p}_${tag}_mid.png`});
   console.log(p,tag,'data-p=',dp,'errors:',errs.length,errs.slice(0,2));
   await ctx.close();
  }
 }
 await b.close();
})();
