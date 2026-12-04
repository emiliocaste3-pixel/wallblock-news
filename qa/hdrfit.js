const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch(); const langs=['en','es','fr','it','pt','zh','ko']; const widths=[1024,1180,1280,1366,1600]; const bad=[];
  for(const w of widths){ const ctx=await b.newContext({viewport:{width:w,height:900}}); const p=await ctx.newPage();
    await p.goto('http://127.0.0.1:8100/'); await p.waitForFunction(()=>!document.documentElement.classList.contains('wb-loading'),null,{timeout:15000}).catch(()=>{});
    for(const l of langs){
      await p.evaluate(l=>{const ls=document.getElementById('langsel'); ls.value=l; ls.dispatchEvent(new Event('change',{bubbles:true}))},l); await p.waitForTimeout(350);
      const r=await p.evaluate(()=>{const c=document.querySelector('header.top .ctl'),n=document.querySelector('.wb4-nav'),h=document.querySelector('header.top'),
        pg=document.documentElement; return {ctlClip:c.scrollWidth-c.clientWidth, navClip:n.scrollWidth-n.clientWidth, hdrClip:h.scrollWidth-h.clientWidth, pageX:pg.scrollWidth-pg.clientWidth, hdrH:Math.round(h.getBoundingClientRect().height)}});
      if(r.ctlClip>0||r.navClip>0||r.hdrClip>0||r.pageX>0) bad.push([w,l,r]);
    }
    await ctx.close(); }
  console.log(bad.length?('OVERFLOW '+JSON.stringify(bad)):'header fits: 7 languages x 5 widths OK'); await b.close();
})();
