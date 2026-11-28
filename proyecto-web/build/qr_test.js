const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [n,w,h,lang] of [['d',1280,900,null],['t',900,800,null],['m',390,844,null],['es',1280,900,'es']]){
 const p=await (await b.newContext({viewport:{width:w,height:h}})).newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.route('**/fonts.g**',r=>r.abort());if(lang)await p.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
 await p.goto('http://localhost:8767/index.html',{waitUntil:'load'});await p.waitForTimeout(2400);
 const el=p.locator('#team');await el.scrollIntoViewIfNeeded();await p.waitForTimeout(700);
 await p.screenshot({path:'shots/qr_'+n+'.png',clip:{x:0,y:Math.max(0,(await el.boundingBox()).y-10),width:w,height:Math.min(330,h)}});
 console.log(n,'qr row text:',await p.$eval('#qrrow',e=>e.innerText.replace(/\s+/g,' ').slice(0,200)),'| imgs visible:',await p.$$eval('#qrrow img',e=>e.filter(i=>i.offsetWidth>0).length),'| overflow-x:',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1));
 if(n==='m'){await p.click('#qrinst');await p.waitForTimeout(400);console.log('install popup:',await p.$eval('#tour',e=>e.innerText.replace(/\s+/g,' ').slice(0,200)))}
 await p.context().close()}
console.log('ERRORS',errs.length?errs:'none');await b.close()})();
