const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();
 for(const [name,vp] of [['1280',{width:1280,height:300}],['1024',{width:1024,height:300}],['820',{width:820,height:300}],['390',{width:390,height:500}]]){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  await p.route('**/fonts.g**',r=>r.abort());await p.addInitScript(OWNER);
  await p.goto(process.argv[2]||'http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  await p.screenshot({path:'shots/ownerhdr_'+name+'.png'});
  const r=await p.evaluate(()=>{const e=document.getElementById('edit'),n=document.querySelector('.wb4-nav');if(!e||!n)return null;const a=e.getBoundingClientRect(),b=n.getBoundingClientRect();return {edit:[Math.round(a.left),Math.round(a.right),Math.round(a.top),Math.round(a.bottom)],nav:[Math.round(b.left),Math.round(b.right),Math.round(b.top),Math.round(b.bottom)],navPos:getComputedStyle(n).position,navDisp:getComputedStyle(n).display}});
  console.log(name,JSON.stringify(r));
  await ctx.close();
 }
 await browser.close();
})();
