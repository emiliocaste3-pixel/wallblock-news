const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 for(const [lang,w] of [['en',1360],['es',1360],['fr',1700],['ko',1700],['en',390]]){
  const ctx=await b.newContext({viewport:{width:w,height:800},isMobile:w<700,hasTouch:w<700});
  await ctx.addInitScript(l=>{try{localStorage.setItem('site_lang',l)}catch(e){}},lang);
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1200);
  const r=await pg.evaluate(()=>{var f=e=>e?getComputedStyle(e).fill:null;return {plans:document.getElementById('plansbtn').textContent.trim(),how:document.getElementById('how').textContent.trim(),themeOpt:document.getElementById('theme').selectedOptions[0].textContent,fill:f(document.querySelector('#plansbtn .ic')),fillTheme:f(document.querySelector('.tsel .tsi')),accent:getComputedStyle(document.documentElement).getPropertyValue('--accent').trim()}});
  console.log(lang,w,JSON.stringify(r),'errors',errs);
  if(lang==='en'&&w===1360)await pg.screenshot({path:'/tmp/icons_d.png',clip:{x:0,y:0,width:1360,height:130}});
  if(w===390)await pg.screenshot({path:'/tmp/icons_m.png',clip:{x:0,y:0,width:390,height:110}});
  await ctx.close();
 }
 await b.close();
})();
