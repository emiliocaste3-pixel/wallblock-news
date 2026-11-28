const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1360,height:1000},deviceScaleFactor:1});
 await ctx.addInitScript(()=>{try{localStorage.setItem('pal','neon')}catch(e){}});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1200);
 await pg.evaluate(()=>{var w=document.getElementById('lqw');var y=w.getBoundingClientRect().top+scrollY-170;scrollTo(0,y)});
 await pg.waitForTimeout(900);
 await pg.screenshot({path:'brand/lq_neon.png'});
 console.log('errors',errs);
 await b.close();
})();
