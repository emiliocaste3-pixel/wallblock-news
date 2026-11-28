# "Official" section: reports, minutes, statements and rules from the Fed, the SEC, the CFTC (and any institution Emilio adds).
#  - a tab "Official" (and a header link on computers), a strip on the home page with one button per institution,
#  - an institution badge with a symbol on every story that has the field `org` (editor: News tab, "Institution"),
#  - "Next releases" taken from the calendar. The list of institutions is `orgs` in content.json (optional); default FED, SEC, CFTC.
# The symbols are plain geometric icons (bank, shield, chart), not the institutions' official seals.
# Runs after patch_tags.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:120]); s=s.replace(old,new)

# badge next to the story label (front rows and full cards) and editor field
rep("""+tagChip(x)+'<span class="frh">'""","""+tagChip(x)+orgChip(x)+'<span class="frh">'""")
rep("""'</span>'+tagChip(x)+' · '+esc(x.meta)""","""'</span>'+tagChip(x)+orgChip(x)+' · '+esc(x.meta)""")
rep("""+sel(P+"tag","Label above the headline",x.tag||"None",["None","Breaking","Exclusive","Analysis"])""",
    """+sel(P+"tag","Label above the headline",x.tag||"None",["None","Breaking","Exclusive","Analysis"])+sel(P+"org","Institution (shows the story in the Official section)",x.org||"None",["None"].concat(orgs().map(function(o){return o.id})))""")
# tab icon (TABI lives inside the Hostinger patch scope, so it is edited in place)
rep('"Plans":"tb_plans","Favorites":"tb_fav"};','"Plans":"tb_plans","Favorites":"tb_fav","Official":"tb_official"};')
# header link and the way the nav reaches a tab that has no bottom-bar button
rep("""var NAV=[["All","news"],["markets","markets"],["Calendar","calendar"],["Videos","videos"]];""",
    """var NAV=[["All","news"],["markets","markets"],["Calendar","calendar"],["Videos","videos"],["Official","official"]];""")
rep("""  week:{en:"Coming up",""","""  official:{en:"Official",es:"Oficial",fr:"Officiel",it:"Ufficiale",pt:"Oficial",zh:"官方",ko:"공식"},
  week:{en:"Coming up",""")
rep("""function goTo(g){var b=document.querySelector('#bnav button[data-go="'+g+'"]');if(b)b.click()}""",
    """function goTo(g){var b=document.querySelector('#bnav button[data-go="'+g+'"]');if(b)b.click();else if(g==="Official"&&typeof ofOpen==="function")ofOpen("All")}""")

CSS='''
/* ---- Official section ---- */
.og{display:inline-flex;align-items:center;gap:5px;font:800 .62rem/1 system-ui,sans-serif;letter-spacing:.08em;border-radius:6px;padding:4px 7px;margin-left:8px;vertical-align:middle;color:var(--oc,var(--accent));border:1px solid color-mix(in srgb,var(--oc,var(--accent)) 55%,transparent);background:color-mix(in srgb,var(--oc,var(--accent)) 12%,transparent);white-space:nowrap}
.og svg{width:11px;height:11px;fill:currentColor;flex:0 0 auto}
.frx>.og{align-self:flex-start;margin:0}
.ofh{margin:0 0 16px}
.ofh h2{margin:0 0 4px;font:800 1.3rem/1.2 "Poppins","Poppins Fallback",system-ui,sans-serif}
.ofh p.sub{margin:0 0 12px;color:var(--muted);font-size:.92rem}
.ofc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.ofc button{display:inline-flex;align-items:center;gap:7px;border-radius:999px;padding:8px 15px;border:1px solid var(--line);background:var(--card);color:var(--text);font:700 .84rem system-ui,sans-serif;cursor:pointer}
.ofc button svg{width:15px;height:15px;fill:var(--oc,var(--accent))}
.ofc button[aria-pressed="true"]{border-color:var(--oc,var(--accent));background:color-mix(in srgb,var(--oc,var(--accent)) 16%,var(--card))}
.ofl{display:flex;flex-wrap:wrap;gap:6px 16px;margin:0 0 14px}
.ofl a{font:600 .8rem system-ui,sans-serif;color:var(--muted);text-decoration:none;border-bottom:1px dotted var(--muted)}
.ofl a:hover{color:var(--accent);border-color:var(--accent)}
.ofn{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:10px 14px}
.ofn h3{margin:0 0 6px;font:800 .7rem system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.ofn ul{list-style:none;margin:0;padding:0}
.ofn li{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;padding:6px 0;font-size:.88rem}
.ofn li+li{border-top:1px solid var(--line)}
.ofn li b{font-weight:700}
.ofn li span{color:var(--muted);font-size:.8rem}
.ofhome{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--accent);border-radius:var(--rs,14px);min-width:0;margin-top:14px}
.ofhome .oh{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 16px 8px}
.ofhome .oh h2{margin:0;font-size:.74rem;letter-spacing:.13em;text-transform:uppercase;font-weight:800}
.ofhome .oh button.ofall{background:none;border:0;color:var(--accent);font:700 .8rem system-ui,sans-serif;cursor:pointer;padding:6px 0}
.ofhome .ob{display:flex;flex-wrap:wrap;gap:8px;padding:0 16px 10px}
.ofhome .ob button{display:inline-flex;align-items:center;gap:7px;border-radius:999px;padding:7px 14px;border:1px solid color-mix(in srgb,var(--oc) 55%,var(--line));background:color-mix(in srgb,var(--oc) 10%,var(--card));color:var(--text);font:800 .8rem system-ui,sans-serif;letter-spacing:.04em;cursor:pointer}
.ofhome .ob button svg{width:15px;height:15px;fill:var(--oc)}
.ofhome ul{list-style:none;margin:0;padding:0 0 4px}
.ofhome li{border-top:1px solid var(--line)}
.ofhome li a{display:block;padding:10px 16px;text-decoration:none;color:var(--text);font-weight:700;font-size:.92rem;line-height:1.3}
.ofhome li a:hover{text-decoration:underline;text-underline-offset:3px}
@media (min-width:1280px) and (max-width:1599px){header.top{flex-wrap:wrap;row-gap:4px}.wb4-nav{order:3;flex:1 0 100%;justify-content:flex-start;padding:0;border-top:1px solid var(--line);margin-top:6px}.wb4-nav button{padding:11px 12px;font-size:.93rem}}
.ofhome li a small{display:block;margin-top:4px;font:600 .66rem ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== Official section: Fed, SEC, CFTC ===== */
var ORGS_DEF=[{id:"FED",name:"Federal Reserve",url:"https://www.federalreserve.gov",c:"#5ab0ff",g:"bank"},{id:"FOMC",name:"Federal Open Market Committee",url:"https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm",c:"#9b8cff",g:"doc"},{id:"SEC",name:"U.S. Securities and Exchange Commission",url:"https://www.sec.gov",c:"#ffd166",g:"shield"},{id:"CFTC",name:"Commodity Futures Trading Commission",url:"https://www.cftc.gov",c:"#ff8a5c",g:"chart"},{id:"FTC",name:"Federal Trade Commission",url:"https://www.ftc.gov",c:"#3fd1c0",g:"scale"}];
var OFG={bank:"M12 3 2 8v2h20V8L12 3ZM4 12v7H2v2h20v-2h-2v-7h-2v7h-3v-7h-2v7h-2v-7H9v7H6v-7H4Z",shield:"M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5l-8-3Zm-1.2 13.6-3.4-3.4 1.4-1.4 2 2 4.6-4.6 1.4 1.4-6 6Z",chart:"M3 3v18h18v-2H5V3H3Zm4 11h3v4H7v-4Zm5-5h3v9h-3V9Zm5 3h3v6h-3v-6Z",doc:"M6 2h9l5 5v15H6V2Zm8 1.5V8h4.5L14 3.5ZM8 12h8v1.6H8V12Zm0 3.4h8V17H8v-1.6Z",scale:"M11 3h2v2h5l3 8a3.5 3.5 0 0 1-7 0l2.6-7H13v12h4v2H7v-2h4V6H8.4L11 13a3.5 3.5 0 0 1-7 0L7 5h4V3Z"};
var OFS="All";
var OFT={en:{t:"Official",sub:"Statements, minutes, reports and rules from the institutions that move markets.",all:"All",site:"Official site",next:"Next releases",none:"No official items yet.",nonext:"Nothing scheduled in the calendar.",spain:"Spain",seeall:"See all",home:"Official"},
es:{t:"Oficial",sub:"Comunicados, actas, informes y normas de las instituciones que mueven los mercados.",all:"Todas",site:"Web oficial",next:"Próximas publicaciones",none:"Aún no hay noticias oficiales.",nonext:"Nada programado en el calendario.",spain:"hora de España",seeall:"Ver todo",home:"Oficial"},
fr:{t:"Officiel",sub:"Communiqués, procès-verbaux, rapports et règles des institutions qui font bouger les marchés.",all:"Toutes",site:"Site officiel",next:"Prochaines publications",none:"Aucune actualité officielle pour le moment.",nonext:"Rien de programmé dans le calendrier.",spain:"heure d’Espagne",seeall:"Tout voir",home:"Officiel"},
it:{t:"Ufficiale",sub:"Comunicati, verbali, rapporti e norme delle istituzioni che muovono i mercati.",all:"Tutte",site:"Sito ufficiale",next:"Prossime pubblicazioni",none:"Ancora nessuna notizia ufficiale.",nonext:"Niente in calendario.",spain:"ora di Spagna",seeall:"Vedi tutto",home:"Ufficiale"},
pt:{t:"Oficial",sub:"Comunicados, atas, relatórios e regras das instituições que movem os mercados.",all:"Todas",site:"Site oficial",next:"Próximas publicações",none:"Ainda não há notícias oficiais.",nonext:"Nada agendado no calendário.",spain:"hora de Espanha",seeall:"Ver tudo",home:"Oficial"},
zh:{t:"官方",sub:"影响市场的机构发布的声明、会议纪要、报告和规则。",all:"全部",site:"官方网站",next:"即将发布",none:"暂无官方动态。",nonext:"日历中暂无安排。",spain:"西班牙时间",seeall:"查看全部",home:"官方"},
ko:{t:"공식",sub:"시장을 움직이는 기관의 성명, 의사록, 보고서, 규정.",all:"전체",site:"공식 사이트",next:"예정된 발표",none:"아직 공식 소식이 없습니다.",nonext:"일정에 예정된 항목이 없습니다.",spain:"스페인 시간",seeall:"모두 보기",home:"공식"}};
function oft(k){var d=OFT[typeof LANG!=="undefined"?LANG:"en"]||OFT.en;return d[k]||OFT.en[k]}
try{DICT.Official="Oficial";I18N.fr.d.Official="Officiel";I18N.it.d.Official="Ufficiale";I18N.pt.d.Official="Oficial";I18N.zh.d.Official="官方";I18N.ko.d.Official="공식"}catch(e){}
function orgs(){return(typeof S!=="undefined"&&S&&Array.isArray(S.orgs)&&S.orgs.length)?S.orgs:ORGS_DEF}
function orgOf(id){var a=orgs();for(var i=0;i<a.length;i++)if(a[i].id===id)return a[i];return null}
function orgIcon(o){var d=OFG[o.g]||OFG.doc;return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="'+d+'"/></svg>'}
function orgChip(x){var o=x&&x.org&&orgOf(x.org);if(!o)return"";return '<span class="og" style="--oc:'+esc(o.c||"#b48cff")+'" data-notr title="'+esc(o.name||o.id)+'">'+orgIcon(o)+esc(o.id)+'</span>'}
var _catsO=cats;cats=function(){var c=_catsO.apply(this,arguments),i=c.indexOf("Videos");c.splice(i<0?c.length:i+1,0,"Official");return c};
function ofOpen(id){OFS=id||"All";KW=null;cat="Official";tabs();list();try{navOn()}catch(e){}var f=document.getElementById("feed");if(f)f.scrollIntoView({behavior:"smooth",block:"start"})}
function ofNext(){var cal=(typeof S!=="undefined"&&S&&S.cal)||[],t=isoToday(),re=/FOMC|Federal Reserve|\bFed\b|Beige|minutes|\bSEC\b|CFTC|Commitments of Traders/i;
 return cal.filter(function(e){return e&&e.date>=t&&re.test((e.title||"")+" "+(e.text||""))}).sort(function(a,b){return a.date<b.date?-1:a.date>b.date?1:0}).slice(0,5)}
function isoToday(){var d=new Date(),m=d.getMonth()+1,k=d.getDate();return d.getFullYear()+"-"+(m<10?"0":"")+m+"-"+(k<10?"0":"")+k}
var _listO=list;list=function(){
 if(cat!=="Official")return _listO.apply(this,arguments);
 var saved=cat;cat="All";try{_listO.apply(this,arguments)}finally{cat=saved}
 var el=$("list");if(!el)return;var left=0;
 el.querySelectorAll(".card.news").forEach(function(c){var st=c.querySelector(".star"),x=st&&S.news[+st.dataset.i];if(!x||!x.org||(OFS!=="All"&&x.org!==OFS))c.remove();else left++});
 var os=orgs(),chips='<button type="button" data-ofo="All" aria-pressed="'+(OFS==="All")+'">'+esc(oft("all"))+'</button>'+os.map(function(o){return '<button type="button" data-ofo="'+esc(o.id)+'" style="--oc:'+esc(o.c||"#b48cff")+'" aria-pressed="'+(OFS===o.id)+'">'+orgIcon(o)+esc(o.id)+'</button>'}).join("");
 var links=os.map(function(o){return '<a href="'+esc(o.url||"#")+'" target="_blank" rel="noopener noreferrer">'+esc(o.id)+' · '+esc(oft("site"))+' ↗</a>'}).join("");
 var nx=ofNext(),nxh=nx.length?'<ul>'+nx.map(function(e){var sp=typeof spainTime==="function"?spainTime(e.date,e.time):"";return '<li><b>'+esc(LG(e,"title"))+'</b><span>'+esc(niceDate(e.date))+(e.time?' · '+esc(e.time):'')+(sp?' · '+esc(sp)+' ('+esc(oft("spain"))+')':'')+'</span></li>'}).join("")+'</ul>':'<span style="color:var(--muted);font-size:.86rem">'+esc(oft("nonext"))+'</span>';
 var head='<section class="ofh" data-notr><h2>'+esc(oft("t"))+'</h2><p class="sub">'+esc(oft("sub"))+'</p><div class="ofc">'+chips+'</div><div class="ofl">'+links+'</div><div class="ofn"><h3>'+esc(oft("next"))+'</h3>'+nxh+'</div></section>';
 el.insertAdjacentHTML("afterbegin",head);
 if(!left)el.insertAdjacentHTML("beforeend",'<div class="empty" data-notr>'+esc(oft("none"))+'</div>');
 el.querySelectorAll("[data-ofo]").forEach(function(b){b.onclick=function(){OFS=b.dataset.ofo;list()}})};
function ofHomeSync(){var host=document.getElementById("wb4latest");if(!host||typeof S==="undefined"||!S||!S.news)return;
 var el=document.getElementById("ofhome");if(!el){el=document.createElement("section");el.id="ofhome";el.className="ofhome";host.insertAdjacentElement("afterend",el)}
 var os=orgs(),items=[];S.news.forEach(function(x,i){if(x.org&&orgOf(x.org)&&items.length<3)items.push([x,i])});
 var btn=os.map(function(o){return '<button type="button" data-ofh="'+esc(o.id)+'" style="--oc:'+esc(o.c||"#b48cff")+'" title="'+esc(o.name||o.id)+'">'+orgIcon(o)+esc(o.id)+'</button>'}).join("");
 var li=items.map(function(p){var x=p[0],d=String(x.meta||"").split(" · ")[0],sl=typeof slugOf==="function"?slugOf(p[1]):"";return '<li><a href="#n-'+esc(sl)+'">'+esc(LG(x,"title"))+'<small>'+esc(d)+' • '+esc(x.org)+'</small></a></li>'}).join("");
 var sig=(typeof LANG!=="undefined"?LANG:"en")+"|"+btn.length+"|"+li;if(el.dataset.sig===sig)return;el.dataset.sig=sig;
 el.setAttribute("aria-label",oft("t"));
 el.innerHTML='<div class="oh" data-notr><h2>'+esc(oft("home"))+' · '+esc(os.map(function(o){return o.id}).join(", "))+'</h2><button type="button" class="ofall">'+esc(oft("seeall"))+' →</button></div><div class="ob" data-notr>'+btn+'</div>'+(li?'<ul>'+li+'</ul>':'');
 el.querySelector(".ofall").onclick=function(){ofOpen("All")};
 el.querySelectorAll("[data-ofh]").forEach(function(b){b.onclick=function(){ofOpen(b.dataset.ofh)}})}
(function(){try{if(typeof renderAll==="function"){var _raO=renderAll;renderAll=function(){var r=_raO.apply(this,arguments);try{ofHomeSync()}catch(e){}return r}}}catch(e){}
 var n=0,t=setInterval(function(){n++;try{ofHomeSync()}catch(e){}if(n>30||document.getElementById("ofhome"))clearInterval(t)},200)})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('official patch OK',len(s))
