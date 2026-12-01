// Tests: CME FedWatch editor fields, 7-language labels, and the owner's photo draft (restore after a reload).
// Usage: node build/fed_test.js   (local server on :8767)
const {chromium}=require('playwright');
const base='http://localhost:8767/index.html';
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const b=await chromium.launch();const errs=[];
 const ctx=await b.newContext({viewport:{width:1280,height:900}});
 await ctx.addInitScript(OWNER);
 const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push('pageerror: '+e.message));
 await p.goto(base,{waitUntil:'load'});await p.waitForTimeout(2200);
 // 1) editor
 await p.click('#edit');await p.waitForTimeout(300);
 await p.evaluate(()=>{edTab="Fear & Greed";edRender()});await p.waitForTimeout(300);
 const fields=await p.$$eval('#ed [data-k^="fedWatch"]',e=>e.length);
 console.log('fedWatch editor fields:',fields);
 await p.fill('[data-k="fedWatch.p.up25.now"]','98,5');
 await p.fill('[data-k="fedWatch.asof"]','Nov 28, test');
 await p.fill('[data-k="fedWatch.p.up50.now"]','1.5');
 await p.waitForTimeout(300);
 const r=await p.evaluate(()=>({up25:S.fedWatch.p.up25.now,up50:S.fedWatch.p.up50.now,asofEs:S.fedWatch.asof_es,labels:[...document.querySelectorAll('.fwl')].map(e=>e.innerText.replace(/\s+/g,' ')),dirty,stat:document.getElementById('stat').textContent}));
 console.log('after edit:',JSON.stringify(r));
 // blank "now" hides the row
 await p.fill('[data-k="fedWatch.p.up50.now"]','');await p.waitForTimeout(200);
 console.log('rows after clearing 50bp:',await p.$$eval('.fwl',e=>e.length));
 // 2) labels in the 7 languages
 for(const l of ['en','es','fr','it','pt','zh','ko']){
  const pg=await ctx.newPage();await pg.addInitScript(x=>{try{localStorage.setItem('site_lang',x)}catch(e){}},l);
  await pg.goto(base,{waitUntil:'load'});await pg.waitForTimeout(1500);
  const t=await pg.evaluate(()=>{var e=document.querySelector('.fgw');return e?[...e.querySelectorAll('h3,.fwh .m,.fwl')].map(x=>x.innerText.replace(/\s+/g,' ').trim()).join(' | '):'NO BLOCK'});
  console.log(l,':',t.slice(0,330));await pg.close();
 }
 // 3) photo draft: add an image reference, mark dirty, reload, expect the restore bar
 const q=await ctx.newPage();await q.goto(base,{waitUntil:'load'});await q.waitForTimeout(2200);
 await q.evaluate(()=>{S.news[1].image="/_blob/00000000000000000000000000000001";S.news[1].image_alt="test";setDirty(true)});
 console.log('draft stored:',await q.evaluate(()=>localStorage.getItem('wb_draft_imgs')!==null));
 await q.reload({waitUntil:'load'});await q.waitForTimeout(3500);
 const bar=await q.$('.draftbar');console.log('restore bar shown:',!!bar,bar?await bar.innerText():'');
 if(bar){await q.click('.draftbar .tab.pri');await q.waitForTimeout(300);console.log('after restore:',await q.evaluate(()=>({img:S.news[1].image,dirty,bar:!!document.querySelector('.draftbar')})))}
 await q.evaluate(()=>{try{localStorage.removeItem('wb_draft_imgs')}catch(e){}});
 console.log('errors',errs);
 await b.close();
})();
