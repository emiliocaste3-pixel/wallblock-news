const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['d',1280,900],['m1',1100,800],['m',390,844]]){
 const p=await (await b.newContext({viewport:{width:w,height:h}})).newPage();await p.route('**/fonts.g**',r=>r.abort());
 await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2300);
 await p.screenshot({path:'shots/hdr_'+n+'.png',clip:{x:0,y:0,width:w,height:Math.min(h,260)}});
 if(n==='d'){await p.evaluate(()=>window.scrollTo(0,document.documentElement.scrollHeight));await p.waitForTimeout(700);await p.screenshot({path:'shots/bottom2.png'});}
 console.log(n,'overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),'logo:',await p.$eval('header.top img',e=>Math.round(e.getBoundingClientRect().width)));await p.context().close()}
await b.close()})();
