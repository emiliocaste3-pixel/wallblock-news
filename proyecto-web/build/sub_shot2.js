const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();
 async function shot(vp,lang,owner,patch,file){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  await p.route('**/fonts.g**',r=>r.abort());
  if(patch)await p.route('**/content.json',async r=>{const res=await r.fetch();const j=await res.json();patch(j);r.fulfill({response:res,body:JSON.stringify(j)})});
  if(owner)await p.addInitScript(OWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2000);
  const el=p.locator('.sgn');await el.scrollIntoViewIfNeeded();await p.waitForTimeout(900);
  await el.screenshot({path:'shots/'+file});await ctx.close();
 }
 const link=j=>{j.signup={url:'https://example.com/join',privacy:'https://example.com/privacy'}};
 await shot({width:1280,height:900},null,false,link,'sgn_d.png');
 await shot({width:390,height:844},'es',false,link,'sgn_m.png');
 await shot({width:1280,height:900},null,true,null,'sgn_o.png');
 await browser.close();
})().catch(e=>{console.error('FAIL',e);process.exit(1)});
