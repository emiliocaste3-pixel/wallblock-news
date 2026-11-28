const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:390,height:900},isMobile:true,hasTouch:true});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
 const info=await pg.evaluate(()=>{var w=document.getElementById('lqw');var r=w.getBoundingClientRect();return {h:Math.round(r.height),w:Math.round(r.width),svg:!!w.querySelector('svg.lqs'),svgH:w.querySelector('svg.lqs')?Math.round(w.querySelector('svg.lqs').getBoundingClientRect().height):0}});
 console.log(JSON.stringify(info),'errors',errs);
 const el=await pg.$('#lqw');await el.scrollIntoViewIfNeeded();await pg.waitForTimeout(600);
 await el.screenshot({path:'/tmp/lq_m_el.png'});
 await b.close();
})();
