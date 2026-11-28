// Top story photo slot: hidden for visitors without photo; dashed upload slot for the owner; shows the photo big once uploaded.
const {chromium}=require('playwright');
const OWNER=()=>{window.claude={use:async n=>{if(n==='user')return {canEdit:async()=>true,isOwner:()=>true,id:async()=>'u1'};if(n==='artifact')return {publish:async o=>{window.__pub=o}};if(n==='assets')return {upload:async f=>({url:'fotos/btc.jpg'})};return null}}};
(async()=>{
 const b=await chromium.launch();const errs=[];
 // visitor, no photo
 let ctx=await b.newContext({viewport:{width:1360,height:900}});let pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
 console.log('visitor slot hidden:',await pg.evaluate(()=>document.getElementById('topph').hidden));
 console.log('video width:',await pg.evaluate(()=>Math.round(document.querySelector('#topv .tvc').getBoundingClientRect().width)));
 await ctx.close();
 // visitor with a photo on the first story
 ctx=await b.newContext({viewport:{width:1360,height:900}});await ctx.route('**/content.json',async r=>{const resp=await r.fetch();const j=await resp.json();j.news[0].image='fotos/btc.jpg';await r.fulfill({response:resp,json:j})});
 pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
 console.log('with photo: shown',!(await pg.evaluate(()=>document.getElementById('topph').hidden)),'size',JSON.stringify(await pg.evaluate(()=>{var r=document.querySelector('#topph img').getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height)}})));
 await pg.screenshot({path:'/tmp/hero_d.png'});await ctx.close();
 // owner without photo
 ctx=await b.newContext({viewport:{width:1360,height:900}});await ctx.addInitScript(OWNER);pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'load'});await pg.waitForTimeout(2500);
 console.log('owner slot visible:',!(await pg.evaluate(()=>document.getElementById('topph').hidden)),'text:',(await pg.innerText('#topph')).replace(/\n/g,' | ').slice(0,90));
 await pg.setInputFiles('#topph input[data-nimg="0"]',{name:'x.png',mimeType:'image/png',buffer:Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==','base64')});await pg.waitForTimeout(900);
 console.log('after upload image:',await pg.evaluate(()=>S.news[0].image),'| photo shown:',!!(await pg.$('#topph img')));
 await pg.screenshot({path:'/tmp/hero_owner.png'});
 console.log('errors',errs);await b.close();
})();
