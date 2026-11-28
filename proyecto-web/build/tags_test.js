// Checks the story labels (Breaking / Exclusive / Analysis) on the front page and in the full cards, in two languages.
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();const errs=[];
 for(const lang of ['en','es']){
  const ctx=await b.newContext({viewport:{width:1360,height:900}});
  await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await ctx.route('**/content.json',async r=>{const resp=await r.fetch();const j=await resp.json();j.news[0].tag='Breaking';j.news[1].tag='Exclusive';j.news[2].tag='Analysis';await r.fulfill({response:resp,json:j})});
  const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  const front=await pg.$$eval('.fr .tg',e=>e.map(x=>x.textContent));
  await pg.evaluate(()=>{cat='All';list()});await pg.waitForTimeout(300);
  const cards=await pg.$$eval('#list .card.news .tg',e=>e.slice(0,3).map(x=>x.textContent));
  console.log(lang,'front:',JSON.stringify(front),'cards:',JSON.stringify(cards));
  if(lang==='en'){await pg.evaluate(()=>window.scrollTo(0,420));await pg.waitForTimeout(400);await pg.screenshot({path:'/tmp/tags_en.png'})}
  await ctx.close();
 }
 console.log('errors',errs);await b.close();
})();
