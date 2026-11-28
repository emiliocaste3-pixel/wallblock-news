const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();const pg=await (await b.newContext({viewport:{width:1360,height:900}})).newPage();
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1500);
 const r=await pg.evaluate(()=>S.news.map((x,i)=>{var p=topicPhoto(x);return (i+1)+' | '+(p?p.src.replace('fotos/','').replace('.jpg',''):'--')+' | '+x.title.slice(0,78)}));
 console.log(r.join('\n'));await b.close();
})();
