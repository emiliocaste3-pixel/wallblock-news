const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1});
 const pg=await ctx.newPage();
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});
 await pg.waitForTimeout(1500);
 await pg.evaluate(()=>{var e=document.getElementById('wb4latest');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-70)});
 await pg.waitForTimeout(500);
 await pg.screenshot({path:'brand/feed_m2.png'});
 await pg.evaluate(()=>{var e=document.getElementById('topv');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-70)});
 await pg.waitForTimeout(500);
 await pg.screenshot({path:'brand/feed_m3.png'});
 await b.close();
})();
