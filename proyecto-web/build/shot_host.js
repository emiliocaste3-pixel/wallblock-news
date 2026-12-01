const {chromium}=require('playwright');
const base=process.argv[2]||'http://localhost:8766/index.html';
const tag=process.argv[3]||'host';
(async()=>{
 const browser=await chromium.launch();const errs=[];
 for(const [name,vp] of [['desktop',{width:1280,height:900}],['mobile',{width:390,height:844}]]){
  const ctx=await browser.newContext({viewport:vp,deviceScaleFactor:1});
  const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push(name+' pageerror: '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push(name+' console: '+m.text())});
  p.on('requestfailed',r=>{if(!/fonts\.g|\/_blob\//.test(r.url()))errs.push(name+' reqfail: '+r.url().slice(-70))});
  p.on('response',r=>{if(r.status()>=400)errs.push(name+' HTTP '+r.status()+' '+r.url().slice(-70))});
  await p.route('**/fonts.g**',r=>r.abort());
  await p.goto(base,{waitUntil:'load'});await p.waitForTimeout(2500);
  await p.screenshot({path:'shots/'+tag+'_'+name+'.png',fullPage:false});
  if(name==='desktop')await p.screenshot({path:'shots/'+tag+'_'+name+'_full.png',fullPage:true});
  await ctx.close();
 }
 console.log('ERRORS:',errs.length?errs.slice(0,20):'none');
 await browser.close();
})().catch(e=>{console.error('FAIL',e);process.exit(1)});
