// Lists every element showing a purple/violet colour (text, background, border, SVG fill/stroke) in each tab of the default Neon theme.
// Usage: node build/purple_scan.js   (local server on :8767)
const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1360,height:900}});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://localhost:8767/index.html',{waitUntil:'networkidle'});await pg.waitForTimeout(1200);
 const n=await pg.evaluate(()=>document.querySelectorAll('#tabs > *').length);
 const out={};
 for(let i=-1;i<n;i++){
  if(i>=0){await pg.evaluate(k=>document.querySelectorAll('#tabs > *')[k].click(),i);await pg.waitForTimeout(500)}
  const r=await pg.evaluate(()=>{
   const hits=[];
   const isP=c=>{const m=/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?/.exec(c);if(!m)return false;if(m[4]!==undefined&&+m[4]<.15)return false;let r=+m[1]/255,g=+m[2]/255,bl=+m[3]/255,mx=Math.max(r,g,bl),mn=Math.min(r,g,bl),d=mx-mn;if(d<.18||mx<.2)return false;let h;if(mx===r)h=((g-bl)/d+6)%6;else if(mx===g)h=(bl-r)/d+2;else h=(r-g)/d+4;h*=60;return h>=245&&h<=315};
   document.querySelectorAll('body *').forEach(e=>{
    const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return;
    const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')return;
    const w=[];
    if(isP(s.color)&&(e.childNodes.length&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())))w.push('color '+s.color);
    if(isP(s.backgroundColor))w.push('bg '+s.backgroundColor);
    if(/gradient/.test(s.backgroundImage)&&/rgb/.test(s.backgroundImage)){const m=s.backgroundImage.match(/rgba?\([^)]+\)/g)||[];if(m.some(isP))w.push('grad '+s.backgroundImage.slice(0,80))}
    ['borderTopColor','borderLeftColor'].forEach(k=>{if(parseFloat(s[k.replace('Color','Width')])>0&&isP(s[k]))w.push(k+' '+s[k])});
    if(e instanceof SVGElement){if(isP(s.fill)&&s.fill!=='none')w.push('fill '+s.fill);if(isP(s.stroke)&&s.stroke!=='none')w.push('stroke '+s.stroke)}
    if(w.length)hits.push((e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&e.className.baseVal===undefined&&e.className?'.'+String(e.className).trim().split(/\s+/).join('.'):''))+' | '+w.join('; ')+' | '+Math.round(r.width)+'x'+Math.round(r.height)+' @'+Math.round(r.left)+','+Math.round(r.top+scrollY));
   });
   return hits;
  });
  const name=i<0?'home':await pg.evaluate(k=>document.querySelectorAll('#tabs > *')[k].textContent.trim().slice(0,18),i);
  out[name]=r;
 }
 for(const k in out){console.log('== '+k+' ('+out[k].length+')');const seen={};out[k].forEach(l=>{const key=l.split(' @')[0];seen[key]=(seen[key]||0)+1;if(seen[key]<=2)console.log('  '+l)})}
 console.log('errors',errs);
 await b.close();
})();
