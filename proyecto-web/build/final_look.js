const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch();
 for(const [name,vp] of [['d',{width:1280,height:900}],['m',{width:390,height:844}]]){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  await p.route('**/fonts.g**',r=>r.abort());
  await p.route('**/content.json',async r=>{const res=await r.fetch();const j=await res.json();j.signup={url:'https://example.com/join?name={name}&email={email}',privacy:''};r.fulfill({response:res,body:JSON.stringify(j)})});
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2500);
  await p.screenshot({path:'shots/final_top_'+name+'.png'});
  await p.evaluate(()=>document.querySelector('#list').scrollIntoView({block:'start'}));await p.waitForTimeout(600);
  await p.screenshot({path:'shots/final_news_'+name+'.png'});
  await ctx.close();
 }
 await browser.close();
})();
