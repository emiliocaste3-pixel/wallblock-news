// Checks the enlarge buttons: top strip videos, videos of the day, news photos; Esc / backdrop / close button.
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const errs=[];
 for(const [w,h,tag,mobile] of [[1360,900,'d',false],[390,844,'m',true]]){
  const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:mobile,hasTouch:mobile});
  const pg=await ctx.newPage();
  pg.on('pageerror',e=>errs.push(tag+': '+e.message));
  await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});
  await pg.waitForTimeout(1600);
  const n=await pg.$$eval('.vbx',e=>e.length);
  console.log(tag,'enlarge buttons:',n);
  await pg.click('#topv .tvc .vbx');
  await pg.waitForTimeout(600);
  const open=await pg.evaluate(()=>{var b=document.getElementById('bigbox');var v=b&&b.querySelector('video');return {shown:b&&!b.hidden,video:!!v,src:v&&v.getAttribute('src'),w:v&&Math.round(v.getBoundingClientRect().width),h:v&&Math.round(v.getBoundingClientRect().height)}});
  console.log(tag,'opened:',JSON.stringify(open));
  await pg.keyboard.press('Escape');
  await pg.waitForTimeout(200);
  console.log(tag,'closed with Esc:',await pg.evaluate(()=>document.getElementById('bigbox').hidden));
  await pg.click('#topv .tvc:nth-child(2) .vbx');
  await pg.waitForTimeout(300);
  await pg.click('#bigbox .bbx');
  console.log(tag,'closed with button:',await pg.evaluate(()=>document.getElementById('bigbox').hidden),'| page scroll restored:',await pg.evaluate(()=>document.documentElement.style.overflow===''));
  await ctx.close();
 }
 console.log('errors',errs);
 await b.close();
})();
