// Renders the official Telegram paper-plane glyph (simple-icons, CC0) as a white PNG on transparent background.
const {chromium}=require('playwright');
const fs=require('fs');
const D=require('path').resolve(__dirname,'..')+'/';
(async()=>{
 const svg=fs.readFileSync(D+'icons_dl/package/icons/telegram.svg','utf8');
 const d=svg.match(/<path d="([^"]+)"/)[1];
 const b=await chromium.launch();
 const pg=await b.newPage({viewport:{width:400,height:400}});
 await pg.setContent('<html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="400" height="400"><path fill="#ffffff" d="'+d+'"/></svg></body></html>');
 await pg.screenshot({path:D+'brand/tg_plane.png',omitBackground:true});
 await b.close();
 console.log('plane rendered');
})();
