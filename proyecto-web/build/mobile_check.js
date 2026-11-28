const {chromium,devices}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const sizes=[[390,844,'m390'],[360,740,'m360'],[430,932,'m430'],[1360,900,'d']];
 for(const [w,h,tag] of sizes){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();
  const errs=[];
  pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});
  await pg.waitForTimeout(1600);
  const info=await pg.evaluate(()=>{
    var tv=document.getElementById('topv');var r=tv?tv.getBoundingClientRect():null;
    var vids=[...document.querySelectorAll('#topv video')].map(v=>({poster:v.getAttribute('poster')||'',w:Math.round(v.getBoundingClientRect().width),h:Math.round(v.getBoundingClientRect().height)}));
    return {pal:document.documentElement.getAttribute('data-p'),bg:getComputedStyle(document.body).backgroundColor,theme:document.querySelector('meta[name=theme-color]').content,
      topvTop:r?Math.round(r.top):null,topvBottom:r?Math.round(r.bottom):null,vids:vids,hscroll:document.documentElement.scrollWidth>innerWidth,viewportH:innerHeight};
  });
  console.log(tag,JSON.stringify(info),'errors',errs);
  await pg.screenshot({path:'brand/mobile_'+tag+'.png'});
  await ctx.close();
 }
 // sub-page
 const ctx=await b.newContext({viewport:{width:390,height:844}});
 const pg=await ctx.newPage();
 await pg.goto('http://localhost:8767/registro.html',{waitUntil:'load'});
 await pg.waitForTimeout(800);
 await pg.screenshot({path:'brand/mobile_registro.png'});
 await b.close();
})();
