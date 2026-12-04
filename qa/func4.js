const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch(); const langs=['en','es','fr','it','pt','zh','ko']; const widths=[[320,640,1],[360,740,1],[390,844,1],[768,1024,0],[1024,768,0],[1366,768,0],[1600,900,0]];
  const probs=[]; let checks=0; const SC=async(p,sel)=>{try{await p.click(sel,{timeout:4000});return true}catch(e){return false}}; const ok=(c,m)=>{checks++; if(!c)probs.push(m)};
  for(const [w,h,mob] of widths){
    const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:!!mob&&w<700,hasTouch:!!mob}); const p=await ctx.newPage(); const tag=`${w}px`;
    const errs=[],bad=[],ext=[];
    p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,140))}); p.on('pageerror',e=>errs.push('PAGEERROR '+String(e).slice(0,140)));
    p.on('response',r=>{if(r.status()>=400)bad.push(r.status()+' '+r.url().slice(0,90))}); p.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1')&&!r.url().startsWith('data:')&&!r.url().startsWith('blob:'))ext.push(r.url().slice(0,90))});
    await p.goto('http://127.0.0.1:8100/',{waitUntil:'networkidle'}); await p.waitForFunction(()=>!document.documentElement.classList.contains('wb-loading'),null,{timeout:15000}).catch(()=>{});
    for(const l of langs){
      await p.evaluate(l=>{const ls=document.getElementById('langsel'); ls.value=l; ls.dispatchEvent(new Event('change',{bubbles:true}))},l); await p.waitForTimeout(300);
      const r=await p.evaluate(()=>({ox:document.documentElement.scrollWidth-document.documentElement.clientWidth, latest:document.querySelectorAll('#wb4latest li').length, week:(()=>{const e=document.getElementById('wb4week');return e&&!e.hidden&&getComputedStyle(e).display!=='none'?e.querySelectorAll('li').length:0})(), nav:document.querySelectorAll('.wb4-nav button').length, navVis:getComputedStyle(document.querySelector('.wb4-nav')).display!=='none', cards:document.querySelectorAll('#list .card.news').length, firstTitle:(document.querySelector('#wb4latest .wb4-t')||{}).textContent}));
      ok(r.ox<=0,`${tag} ${l}: horizontal overflow ${r.ox}px`); ok(r.latest===6,`${tag} ${l}: Latest rows ${r.latest}`); ok(r.nav===4,`${tag} ${l}: nav buttons ${r.nav}`); ok(r.cards>0,`${tag} ${l}: no news cards`);
      ok(w<1024?!r.navVis:r.navVis,`${tag} ${l}: nav visibility wrong (${r.navVis})`); ok(w>=700?r.week>0:r.week===0,`${tag} ${l}: week widget ${r.week}`);
    }
    // every section tile and category tab clicks without errors
    await p.evaluate(()=>{const ls=document.getElementById('langsel'); ls.value='en'; ls.dispatchEvent(new Event('change',{bubbles:true}))}); await p.waitForTimeout(250);
    const n=await p.$$eval('.sec2',e=>e.length); for(let i=0;i<n;i++){ await p.evaluate(i=>{const e=document.querySelectorAll('.sec2')[i]; if(e)e.click()},i); await p.waitForTimeout(40) }
    ok(n>=8,`${tag}: only ${n} section tiles`);
    const nt=await p.$$eval('#tabs .tab',e=>e.length); for(let i=0;i<nt;i++){ await p.evaluate(i=>{const e=document.querySelectorAll('#tabs .tab')[i]; if(e)e.click()},i); await p.waitForTimeout(40) }
    await p.reload({waitUntil:'networkidle'}); await p.waitForFunction(()=>!document.documentElement.classList.contains('wb-loading'),null,{timeout:15000}).catch(()=>{}); await p.waitForTimeout(300);
    if(w>=1024){ // main menu really navigates
      await p.evaluate(()=>document.querySelector('#tabs .tab')&&document.querySelector('#tabs .tab').click());
      ok(await SC(p,'.wb4-nav button[data-go="Calendar"]'),`${tag}: could not click .wb4-nav button[data-go="Calendar"]`); await p.waitForTimeout(500); ok(await p.evaluate(()=>!!document.getElementById('cprev')||!!document.querySelector('.cal')),`${tag}: menu Calendar did not open the calendar`);
      ok(await p.evaluate(()=>document.querySelector('.wb4-nav button[aria-current="true"]')&&document.querySelector('.wb4-nav button[aria-current="true"]').dataset.go==='Calendar'),`${tag}: menu active state after Calendar`);
      ok(await SC(p,'.wb4-nav button[data-go="Videos"]'),`${tag}: could not click .wb4-nav button[data-go="Videos"]`); await p.waitForTimeout(500); ok(await p.evaluate(()=>/video/i.test(document.getElementById('list').innerHTML)),`${tag}: menu Videos`);
      ok(await SC(p,'.wb4-nav button[data-go="All"]'),`${tag}: could not click .wb4-nav button[data-go="All"]`); await p.waitForTimeout(500); ok(await p.evaluate(()=>document.querySelectorAll('#list .card.news').length>0),`${tag}: menu News shows cards`);
    }
    // Latest row opens that story (deep link + flash), "See all" goes to the feed, week widget opens the calendar
    await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(200);
    ok(await SC(p,'#wb4latest li:nth-child(2) a'),`${tag}: could not click #wb4latest li:nth-child(2) a`); await p.waitForTimeout(900);
    ok(await p.evaluate(()=>/^#n-/.test(location.hash)&&!!document.querySelector('.card.news.wb3-flash')),`${tag}: Latest row did not open its story`);
    ok(await SC(p,'#wb4latest .wb4-all'),`${tag}: could not click #wb4latest .wb4-all`); await p.waitForTimeout(700); ok(await p.evaluate(()=>{const r=document.getElementById('feed').getBoundingClientRect();return r.top<window.innerHeight*0.6}),`${tag}: See all did not reach the feed`);
    if(w>=700){ await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(200); ok(await SC(p,'#wb4week li:first-child a'),`${tag}: could not click #wb4week li:first-child a`); await p.waitForTimeout(600); ok(await p.evaluate(()=>!!document.getElementById('cprev')||!!document.querySelector('.cal')),`${tag}: week widget did not open the calendar`) }
    ok(errs.length===0,`${tag}: console errors ${JSON.stringify(errs.slice(0,3))}`); ok(bad.length===0,`${tag}: bad responses ${JSON.stringify(bad.slice(0,3))}`); ok(ext.length===0,`${tag}: external requests ${JSON.stringify(ext.slice(0,3))}`);
    await ctx.close();
  }
  console.log(`${checks} checks, ${probs.length} problems`); probs.forEach(x=>console.log('  PROBLEM',x)); await b.close();
})();
