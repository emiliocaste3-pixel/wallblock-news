const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const browser=await chromium.launch();const errs=[];
 async function mk(vp,lang,owner){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push('pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push('console: '+m.text())});
  await p.route('**/fonts.g**',r=>r.abort());
  if(owner)await p.addInitScript(OWNER);
  if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2200);
  return p;
 }
 const shotW=async(p,f)=>{await p.evaluate(()=>document.querySelector('.lqw').scrollIntoView({block:'start'}));await p.waitForTimeout(500);await (await p.$('.lqw')).screenshot({path:'shots/'+f})};
 // desktop
 let p=await mk({width:1280,height:900});
 console.log('has lqw:',!!(await p.$('#lqw')),'| assets:',(await p.$$eval('[data-lqa]',b=>b.map(x=>x.textContent.trim()))).join(' | '),'| venues:',(await p.$$eval('[data-lqm]',b=>b.map(x=>x.textContent))).join(' | '));
 await shotW(p,'lq2_btc_binance.png');
 console.log('tiles:',(await p.$$eval('.lqt',e=>e.map(x=>x.innerText.replace(/\s+/g,' ')))).join(' || '));
 console.log('svg:',await p.$$eval('.lqs',e=>e.length),'hit rects:',await p.$$eval('.lqhit',e=>e.length));
 // hover tooltip
 const hit=await p.$('.lqhit[data-i="3"]');const bb=await hit.boundingBox();await p.mouse.move(bb.x+bb.width*0.5,bb.y+bb.height/2);await p.waitForTimeout(200);
 console.log('tooltip:',await p.$eval('#lqtip',e=>e.hidden?"hidden":e.innerText.replace(/\s+/g," ")));
 await p.screenshot({path:'shots/lq2_tip.png',clip:{x:0,y:0,width:1280,height:900}});
 // asset switch
 await p.click('[data-lqa="BTC"]');
 await p.click('[data-lqm="1"]');await p.waitForTimeout(300);await shotW(p,'lq2_btc_all.png');
 await p.click('[data-lqa="ETH"]');await p.waitForTimeout(300);await shotW(p,'lq2_eth.png');
 console.log('ETH selected venue:',await p.$eval('[data-lqm].on',e=>e.textContent),'| first tile:',await p.$eval('.lqt',e=>e.innerText.replace(/\s+/g," ")));
 await p.click('[data-lqa="SOL"]');await p.waitForTimeout(300);await shotW(p,'lq2_sol.png');
 console.log('SOL venues:',(await p.$$eval('[data-lqm]',b=>b.map(x=>x.textContent))).join(' | '));
 await p.click('[data-lqm="5"]');await p.waitForTimeout(300);await shotW(p,'lq2_sol_okx.png');
 console.log('SOL okx tiles:',(await p.$$eval('.lqt',e=>e.map(x=>x.innerText.replace(/\s+/g,' ')))).join(' || '));
 // toggles
 await p.uncheck('[data-lqc]');await p.uncheck('[data-lqk]');await p.waitForTimeout(200);
 console.log('after untoggle: polylines',await p.$$eval('.lqs polyline',e=>e.length),'kl labels',await p.$$eval('.lqs .kl',e=>e.length));
 await p.check('[data-lqc]');await p.check('[data-lqk]');
 // table view
 await p.click('[data-lqv="table"]');await p.waitForTimeout(300);await shotW(p,'lq2_table.png');
 console.log('table rows:',await p.$$eval('.lqr',e=>e.length),'| chart present:',!!(await p.$('.lqs')));
 await p.click('[data-lqv="map"]');await p.waitForTimeout(300);
 // survives a dash re-render
 await p.evaluate(()=>{document.querySelector('.sec2').click()});await p.waitForTimeout(900);
 console.log('after section click: selected asset/venue:',await p.$eval('[data-lqa].on',e=>e.textContent.trim()),await p.$eval('[data-lqm].on',e=>e.textContent));
 console.log('ERRORS desktop:',errs.length?errs:'none');
 await p.context().close();
 // mobile
 const e0=errs.length;
 p=await mk({width:390,height:844});
 await p.evaluate(()=>document.querySelector('.lqw').scrollIntoView({block:'start'}));await p.waitForTimeout(500);
 await p.screenshot({path:'shots/lq2_mobile.png'});
 await (await p.$('.lqw')).screenshot({path:'shots/lq2_mobile_full.png'});
 console.log('mobile overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),'| lqw width:',await p.$eval('.lqw',e=>e.getBoundingClientRect().width),'| errors:',errs.slice(e0).length?errs.slice(e0):'none');
 await p.click('[data-lqv="table"]');await p.waitForTimeout(300);await (await p.$('.lqw')).screenshot({path:'shots/lq2_mobile_table.png'});
 console.log('mobile overflow-x (table):',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 await p.context().close();
 // Spanish
 const e1=errs.length;
 p=await mk({width:1280,height:900},'es');
 await shotW(p,'lq2_es.png');
 console.log('ES heading:',await p.$eval('.lqw',e=>e.previousElementSibling.textContent.trim()),'| tiles:',(await p.$$eval('.lqt',e=>e.map(x=>x.innerText.replace(/\s+/g,' ')))).join(' || '));
 console.log('ES errors:',errs.slice(e1).length?errs.slice(e1):'none');
 await p.context().close();
 // other languages: just no errors + heading
 for(const l of ['fr','it','pt','zh','ko']){const e=errs.length;const q=await mk({width:1100,height:800},l);console.log(l,'heading:',await q.$eval('.lqw',e=>e.previousElementSibling.textContent.trim()),'| errors:',errs.slice(e).length?errs.slice(e):'none');await q.context().close()}
 // owner editor
 const e2=errs.length;
 p=await mk({width:1280,height:900},null,true);
 await p.click('#edit');await p.waitForTimeout(300);
 console.log('EDITOR tabs:',(await p.$$eval('#edt button',b=>b.map(x=>x.textContent))).join(' | '));
 await p.click('#edt [data-t="Liquidity"]');await p.waitForTimeout(300);
 await p.screenshot({path:'shots/lq2_editor.png'});
 const ta=await p.$('#lq_0');
 await ta.fill('Price\tSize\n63.000,5\t30,5\n62100\t12\n60000\t18.2\n59000\t25\n58500\t40.1\n57000\t15\n');
 await p.fill('[data-k="liquidity.markets.0.price"]','60500');
 await p.click('[data-a="lqapply"][data-i="0"]');await p.waitForTimeout(400);
 console.log('levels after apply:',JSON.stringify(await p.evaluate(()=>S.liquidity.markets[0].levels)),'| price:',await p.evaluate(()=>S.liquidity.markets[0].price+' ('+typeof S.liquidity.markets[0].price+')'));
 console.log('toast:',await p.textContent('#toast'));
 await p.fill('[data-k="liquidity.markets.0.asof"]','Nov 28, 2026, test');
 console.log('asof twins:',JSON.stringify(await p.evaluate(()=>[S.liquidity.markets[0].asof_es,S.liquidity.markets[0].asof_ko])));
 await p.fill('[data-k="liquidity.markets.0.totals.short"]','999');
 console.log('totals type:',await p.evaluate(()=>typeof S.liquidity.markets[0].totals.short));
 await p.fill('[data-k="liquidity.markets.0.asset"]','BTC');
 // add + two-step delete
 await p.click('[data-a="lqadd"]');await p.waitForTimeout(200);
 const n1=await p.evaluate(()=>S.liquidity.markets.length);
 const dels=await p.$$('[data-a="lqdel"]');await dels[dels.length-1].click();await p.waitForTimeout(200);
 const n2=await p.evaluate(()=>S.liquidity.markets.length);
 const dels2=await p.$$('[data-a="lqdel"]');await dels2[dels2.length-1].click();await p.waitForTimeout(200);
 const n3=await p.evaluate(()=>S.liquidity.markets.length);
 console.log('markets after add / 1st delete press / 2nd press:',n1,n2,n3);
 await p.click('#edclose');await p.waitForTimeout(300);
 await shotW(p,'lq2_after_edit.png');
 console.log('public first tile after edit:',await p.$eval('.lqt',e=>e.innerText.replace(/\s+/g," ")));
 await p.click('#edit');await p.waitForTimeout(200);await p.click('#save');await p.waitForTimeout(500);
 console.log('saved liquidity markets:',await p.evaluate(()=>JSON.parse(window.__pub['content.json'].content).liquidity.markets.length),'| status:',await p.textContent('#stat'));
 console.log('ERRORS owner:',errs.slice(e2).length?errs.slice(e2):'none');
 await browser.close();
})().catch(e=>{console.error('TEST FAIL',e);process.exit(1)});
