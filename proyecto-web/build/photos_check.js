const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1360,height:900}});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
 const r=await pg.evaluate(()=>[...document.querySelectorAll('.fr')].map(f=>({t:f.querySelector('.frh').textContent.slice(0,38),img:(f.querySelector('.frt img')||{}).getAttribute&&f.querySelector('.frt img').getAttribute('src')})));
 console.log(JSON.stringify(r));console.log('errors',errs);await b.close();
})();
