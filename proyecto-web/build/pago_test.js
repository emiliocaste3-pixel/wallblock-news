const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await (await b.newContext({viewport:{width:1100,height:900}})).newPage();
p.on('pageerror',e=>errs.push(e.message));await p.route('**/fonts.g**',r=>r.abort());
await p.goto('http://localhost:8767/pago.html?plan=premium',{waitUntil:'load'});await p.waitForTimeout(1500);
console.log('pago rows:',await p.$$eval('.plan .row',e=>e.map(r=>r.innerText.replace(/\s+/g,' '))));
console.log('summary:',await p.$eval('#sPlan',e=>e.textContent),'|',await p.$eval('#sPrice',e=>e.textContent));
await p.click('input[value="pro"]');await p.waitForTimeout(200);
console.log('after choosing Pro:',await p.$eval('#sPlan',e=>e.textContent),'|',await p.$eval('#sPrice',e=>e.textContent));
console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
