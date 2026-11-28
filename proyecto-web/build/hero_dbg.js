const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1360,height:900}});
 await ctx.route('**/content.json',async r=>{const resp=await r.fetch();const j=await resp.json();j.news[0].image='fotos/btc.jpg';await r.fulfill({response:resp,json:j})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(2000);
 console.log(JSON.stringify(await pg.evaluate(()=>({img:S.news[0].image,safe:safeUrl(S.news[0].image),hidden:document.getElementById('topph')&&document.getElementById('topph').hidden,html:(document.getElementById('topph')||{}).innerHTML&&document.getElementById('topph').innerHTML.slice(0,160),canEdit:canEdit}))));
 console.log(errs);await b.close();
})();
