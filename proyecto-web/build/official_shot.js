// Screenshots of the Official tab and the home strip with the real content (desktop English, phone Spanish).
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();const errs=[];
 for(const [w,h,tag,lang] of [[1360,1000,'d','en'],[390,844,'m','es']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(tag+': '+e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{var e=document.getElementById('ofhome');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-100)});await pg.waitForTimeout(400);
  await pg.screenshot({path:'/tmp/off_home_'+tag+'.png'});
  await pg.click('#ofhome .ofall');await pg.waitForTimeout(800);
  await pg.screenshot({path:'/tmp/off_tab_'+tag+'.png'});
  const n=await pg.$$eval('#list .card.news',e=>e.length);
  await pg.click('.ofc [data-ofo="CFTC"]');await pg.waitForTimeout(500);
  console.log(tag,lang,'official cards:',n,'CFTC filter:',await pg.$$eval('#list .card.news',e=>e.length),'next releases:',await pg.$$eval('.ofn li',e=>e.map(x=>x.textContent.slice(0,60))));
  await ctx.close();
 }
 console.log('errors',errs);await b.close();
})();
