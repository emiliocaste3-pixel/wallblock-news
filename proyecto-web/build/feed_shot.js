const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag,pal] of [[1360,1000,'d','navy'],[390,844,'m','navy'],[1360,1000,'dn','neon'],[900,900,'t','navy']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});
  await ctx.addInitScript(v=>{try{localStorage.setItem('pal',v)}catch(e){}},pal);
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1600);
  await pg.screenshot({path:`brand/feed_${tag}.png`});
  const info=await pg.evaluate(()=>({rows:document.querySelectorAll('.fr').length,feat:document.querySelectorAll('.fr.feat').length,topvParent:document.getElementById('topv')&&document.getElementById('topv').parentElement.className,tvc:document.querySelectorAll('#topv .tvc').length,hscroll:document.documentElement.scrollWidth>innerWidth}));
  console.log(tag,JSON.stringify(info),'errors',errs);
  await ctx.close();
 }
 await b.close();
})();
