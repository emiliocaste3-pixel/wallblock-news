const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,1000,'d'],[390,844,'m']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});
  await ctx.route('**/content.json',async r=>{const resp=await r.fetch();const j=await resp.json();j.site.socials.forEach(x=>{if(x.label==='X')x.url='https://x.com/example'});await r.fulfill({response:resp,json:j})});
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  const q=await pg.$('#qrrow');if(q){await q.scrollIntoViewIfNeeded();await pg.waitForTimeout(400);await q.screenshot({path:`brand/soc_qr_${tag}.png`})}
  const f=await pg.$('#sitefoot');if(f){await f.scrollIntoViewIfNeeded();await pg.waitForTimeout(400);await f.screenshot({path:`brand/soc_foot_${tag}.png`})}
  console.log(tag,'icons in footer:',await pg.evaluate(()=>document.querySelectorAll('.soc2 a svg').length),'pills:',await pg.evaluate(()=>[...document.querySelectorAll('.soc2 a')].map(a=>a.getAttribute('aria-label'))),'errors',errs);
  await ctx.close();
 }
 await b.close();
})();
