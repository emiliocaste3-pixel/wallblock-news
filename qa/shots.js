const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch(); const out=process.argv[2]||'shots';
  const jobs=[['desk-dark-en',1350,940,1,'gold','en'],['desk-blue-es',1350,940,1,'blue','es'],['mob-dark-en',390,844,2,'gold','en'],['mob-blue-es',390,844,2,'blue','es'],['tab-dark-en',820,1100,1,'gold','en']];
  for(const [n,w,h,dpr,theme,lang] of jobs){
    const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,isMobile:w<700,hasTouch:w<700});
    const p=await ctx.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e).slice(0,160))); p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,160))});
    await p.goto('http://127.0.0.1:8100/'); await p.waitForFunction(()=>!document.documentElement.classList.contains('wb-loading'),null,{timeout:15000}).catch(()=>{});
    await p.evaluate(([t,l])=>{try{localStorage.setItem('theme',t)}catch(e){}; const th=document.getElementById('theme'); if(th){th.value=t;th.dispatchEvent(new Event('change',{bubbles:true}))}; const ls=document.getElementById('langsel'); if(ls){ls.value=l;ls.dispatchEvent(new Event('change',{bubbles:true}))}},[theme,lang]);
    await p.waitForTimeout(700);
    await p.screenshot({path:`${out}/${n}.png`}); 
    if(w>=1024){ await p.evaluate(()=>window.scrollTo(0,900)); await p.waitForTimeout(400); await p.screenshot({path:`${out}/${n}-scroll.png`}) }
    console.log(n,'errors:',errs.length?errs:'none'); await ctx.close();
  }
  await b.close();
})();
