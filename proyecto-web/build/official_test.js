// Checks the Official section: tab, home strip, institution chips on stories, filtering, editor field. Uses sample org tags injected in memory.
const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};return null}}};
(async()=>{
 const b=await chromium.launch();const errs=[];
 for(const [w,h,tag,lang] of [[1360,900,'d','en'],[390,844,'m','es']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  await ctx.route('**/content.json',async r=>{const resp=await r.fetch();const j=await resp.json();j.news[2].org='FED';j.news[3].org='SEC';j.news[4].org='CFTC';j.news[5].org='FTC';j.news[6].org='FOMC';await r.fulfill({response:resp,json:j})});
  const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(tag+': '+e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1600);
  const info=await pg.evaluate(()=>({tab:!![...document.querySelectorAll('#tabs button')].find(b=>b.dataset.c==='Official'),tabText:(([...document.querySelectorAll('#tabs button')].find(b=>b.dataset.c==='Official')||{}).textContent||'').trim(),home:!!document.getElementById('ofhome'),homeBtns:[...document.querySelectorAll('#ofhome [data-ofh]')].map(x=>x.textContent),homeItems:document.querySelectorAll('#ofhome li').length,rowChips:[...document.querySelectorAll('.fr .og')].map(x=>x.textContent),nav:[...document.querySelectorAll('.wb4-nav button')].map(x=>x.textContent)}));
  console.log(tag,lang,JSON.stringify(info));
  await pg.click('#ofhome [data-ofh="SEC"]');await pg.waitForTimeout(700);
  const sec=await pg.evaluate(()=>({cat:cat,cards:[...document.querySelectorAll('#list .card.news h2')].map(x=>x.textContent.slice(0,30)),chips:[...document.querySelectorAll('.ofc button')].map(x=>x.textContent+':'+x.getAttribute('aria-pressed')),next:document.querySelectorAll('.ofn li').length,links:[...document.querySelectorAll('.ofl a')].map(a=>a.getAttribute('href'))}));
  console.log(tag,'SEC view:',JSON.stringify(sec));
  await pg.click('.ofc [data-ofo="All"]');await pg.waitForTimeout(500);
  console.log(tag,'All official cards:',await pg.$$eval('#list .card.news',e=>e.length));
  if(tag==='d'){await pg.screenshot({path:'/tmp/official_d.png'});await pg.evaluate(()=>{cat='All';tabs();list();window.scrollTo(0,0)});await pg.waitForTimeout(400);await pg.evaluate(()=>{var e=document.getElementById('ofhome');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-120)});await pg.waitForTimeout(400);await pg.screenshot({path:'/tmp/official_home_d.png'})}
  else{await pg.screenshot({path:'/tmp/official_m.png'})}
  await ctx.close();
 }
 // editor field (owner)
 const ctx=await b.newContext({viewport:{width:1280,height:900}});await ctx.addInitScript(OWNER);const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push('owner: '+e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'load'});await pg.waitForTimeout(2200);
 await pg.click('#edit');await pg.waitForTimeout(300);await pg.click('#edt [data-t="News"]');await pg.waitForTimeout(400);
 const opts=await pg.$$eval('#edb select[data-k="news.0.org"] option',o=>o.map(x=>x.textContent));
 console.log('editor institution options:',JSON.stringify(opts));
 await pg.selectOption('#edb select[data-k="news.0.org"]','SEC');await pg.waitForTimeout(300);
 console.log('story 0 org after pick:',await pg.evaluate(()=>S.news[0].org));
 console.log('errors',errs);await b.close();
})();
