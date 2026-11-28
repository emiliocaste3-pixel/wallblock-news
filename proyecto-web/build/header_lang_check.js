// Header nav with the longest labels (fr, it, pt, es) at the widths where nav and controls share a row.
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const lang of ['fr','it','pt','es','zh','ko']){
  for(const w of [1600,1700,1920]){
   const ctx=await b.newContext({viewport:{width:w,height:800}});
   await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
   const pg=await ctx.newPage();
   await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1000);
   const r=await pg.evaluate(()=>{var n=document.querySelector('.wb4-nav'),ctl=document.querySelector('header.top .ctl'),bs=[...n.querySelectorAll('button')].map(x=>x.getBoundingClientRect());
    var nr=n.getBoundingClientRect(),cr=ctl.getBoundingClientRect(),same=Math.abs(nr.top-cr.top)<20;
    return {same:same,overlap:same&&bs[bs.length-1].right>cr.left-4,labels:[...n.querySelectorAll('button')].map(x=>x.textContent)}});
   if(r.overlap||w===1600)console.log(lang,w,JSON.stringify(r));
   await ctx.close();
  }
 }
 console.log('done');await b.close();
})();
