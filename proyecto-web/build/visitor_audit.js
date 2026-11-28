// Visitor-mode audit (no owner): internal buttons, test texts, empty links, bottom-bar overlap, data blocks with source.
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [w,h,tag] of [[1360,900,'desktop'],[390,844,'phone']]){
  const ctx=await b.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700});
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1800);
  const r=await pg.evaluate(()=>{
   const vis=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return s.display!=='none'&&s.visibility!=='hidden'&&r.width>0&&r.height>0&&!e.closest('[hidden]')};
   const all=[...document.querySelectorAll('button,a,label,.tab,#edit,#qadd,.frc')].filter(vis);
   const internal=all.filter(e=>/Edit site|Make first|✏️|＋ Add|Upload|Photo/i.test(e.textContent)).map(e=>e.textContent.trim().slice(0,30));
   const body=document.body.innerText;
   const bad=['New story','Lorem','TODO','undefined','NaN','null','[object'].filter(t=>body.indexOf(t)>=0);
   const emptyLinks=[...document.querySelectorAll('a[href]')].filter(a=>vis(a)&&(a.getAttribute('href')===''||a.getAttribute('href')==='#')&&!a.dataset.go&&!a.closest('#tabs')).map(a=>a.textContent.trim().slice(0,30));
   const nav=document.getElementById('bnav'),nr=nav&&nav.getBoundingClientRect();
   const last=document.querySelector('#sitefoot'),lr=last&&last.getBoundingClientRect();
   const docH=document.documentElement.scrollHeight;
   return {internalButtonsVisible:internal,testTexts:bad,emptyLinks:emptyLinks.slice(0,6),bottomBarVisible:!!(nr&&nr.height>0&&getComputedStyle(nav).display!=='none'),footerBottomGapToPageEnd:lr?Math.round(docH-(lr.bottom+scrollY)):null,disclaimerVisible:/Not financial advice/i.test(body),maxContentWidth:Math.round(Math.max(...[...document.querySelectorAll('.wrap')].map(e=>e.getBoundingClientRect().width)))};
  });
  console.log(tag,JSON.stringify(r),'errors',errs);
  await ctx.close();
 }
 await b.close();
})();
