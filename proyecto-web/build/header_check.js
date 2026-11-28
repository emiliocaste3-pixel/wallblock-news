// Header at several widths: nothing may overlap or be cut (the nav now has 5 items).
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const w of [1024,1280,1366,1440,1500,1599,1600,1920]){
  const ctx=await b.newContext({viewport:{width:w,height:800}});
  const pg=await ctx.newPage();
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1200);
  const r=await pg.evaluate(()=>{var n=document.querySelector('.wb4-nav'),ctl=document.querySelector('header.top .ctl'),bs=[...n.querySelectorAll('button')].map(x=>x.getBoundingClientRect());
   var overlap=false;var nr=n.getBoundingClientRect(),cr=ctl.getBoundingClientRect();
   var sameRow=Math.abs(nr.top-cr.top)<20;if(sameRow)overlap=bs[bs.length-1].right>cr.left-4;
   var clipped=[...n.querySelectorAll('button')].some(x=>x.scrollWidth>x.clientWidth+1);
   return {navTop:Math.round(nr.top),ctlTop:Math.round(cr.top),sameRow:sameRow,overlap:overlap,clipped:clipped,headerH:Math.round(document.querySelector('header.top').getBoundingClientRect().height)}});
  console.log(w,JSON.stringify(r));
  if(w===1366)await pg.screenshot({path:'/tmp/header_1366.png',clip:{x:0,y:0,width:1366,height:200}});
  await ctx.close();
 }
 await b.close();
})();
