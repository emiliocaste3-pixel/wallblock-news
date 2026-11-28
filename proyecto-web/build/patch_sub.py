# Email sign-up section (runs after patch_vid.py, edits build/host_index_final.html in place).
# The page cannot store visitors' details (public viewers can't write to the artifact store and fetch/forms to other sites are blocked),
# so the section links to an email service the owner sets in Edit site -> Signup. Visitors see it only when a link is set.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:90]); s=s.replace(old,new)

CSS=r'''
/* ---- email sign-up ---- */
.sgn{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:18px 28px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px 22px;box-shadow:0 18px 40px -26px rgba(0,0,0,.7);position:relative;overflow:hidden}
.sgn::before{content:"";position:absolute;inset:0 auto 0 0;width:4px;background:var(--accent)}
.sgn .sl{display:flex;gap:16px;align-items:flex-start;min-width:0}
.sgn .sl img{width:64px;height:64px;border-radius:50%;flex:0 0 auto;border:2px solid var(--accent);background:var(--bg)}
.sgn .sbadge{display:inline-block;font:800 .64rem system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--accent);background:color-mix(in srgb,var(--accent) 14%,transparent);border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);border-radius:999px;padding:3px 10px;margin-bottom:8px}
.sgn h3{margin:0 0 6px;font:800 1.2rem/1.25 "Poppins","Poppins Fallback",system-ui,sans-serif}
.sgn p{margin:0;color:var(--muted);font-size:.9rem;line-height:1.55}
.sgn .splans{display:grid;gap:8px;margin-top:14px}
.sgn .spl{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;font-size:.88rem;line-height:1.4;padding:9px 12px;border-radius:10px;border:1px solid color-mix(in srgb,var(--up) 45%,var(--line));background:color-mix(in srgb,var(--up) 8%,transparent)}
.sgn .spl b{font-weight:800}.sgn .spl b::before{content:"✓ ";color:var(--up)}
.sgn .spl.nx{border-color:var(--line);background:transparent;color:var(--muted)}
.sgn .spl.nx b{color:var(--text)}.sgn .spl.nx b::before{content:"◷ ";color:var(--muted)}
.sgn .spl em{font-style:normal;font:800 .62rem system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:2px 8px}
.sgn .sr2{display:flex;flex-direction:column;gap:10px;align-items:stretch;min-width:0}
.sgn .sbtn{display:flex;align-items:center;justify-content:center;gap:8px;text-decoration:none;font-weight:800;font-size:1rem;padding:13px 18px;border-radius:12px;background:var(--accent);color:#1b1500;border:0;box-shadow:0 10px 26px -12px var(--accent)}
.sgn .sf1{display:grid;gap:4px;font-size:.74rem;font-weight:700;letter-spacing:.04em;color:var(--muted)}
.sgn .sf1 input{font:inherit;font-size:.95rem;font-weight:500;letter-spacing:0;color:var(--text);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:11px 12px;min-width:0;width:100%}
.sgn .sf1 input:focus{outline:2px solid var(--accent);outline-offset:1px}
.sgn .sbtn[aria-disabled="true"]{opacity:.55;cursor:not-allowed;box-shadow:none}
.sgn .sbtn:hover{filter:brightness(1.06)}.sgn .sbtn:focus-visible{outline:2px solid var(--text);outline-offset:3px}
.sgn .sfine{font-size:.76rem;color:var(--muted);line-height:1.45;text-align:center}
.sgn .sfine a{color:inherit;text-underline-offset:3px}
.sgn.own{border-style:dashed}
.sgn.own .sbtn{background:transparent;color:var(--text);border:1px solid var(--accent);box-shadow:none;cursor:pointer;font-family:inherit}
@media(max-width:700px){.sgn{grid-template-columns:minmax(0,1fr);padding:18px 16px}.sgn .sl img{width:52px;height:52px}}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

# dash hook: after the liquidity map
rep('h+=(window.WB_lq?window.WB_lq():"");','h+=(window.WB_lq?window.WB_lq():"");\n h+=(window.WB_sub?window.WB_sub():"");')
# editor tab
rep('"Heat map","Liquidity","Links"','"Heat map","Liquidity","Signup","Links"')
rep('if(edTab==="Liquidity"){h=lqTab()}','if(edTab==="Liquidity"){h=lqTab()}\nif(edTab==="Signup"){h=subTab()}')

JS=r'''
/* ===== Email sign-up section ===== */
var SGT={
en:{sec:"Free email updates",badge:"Free",h:"Breaking news in your inbox",p:"Leave your name and email and get market information and breaking news, free.",p1l:"Free",p1t:"Information and breaking news by email",p2l:"Premium",p2s:"Paid · coming soon",p2t:"Breaking news on Telegram",ln:"Name",le:"Email",fine2:"Opens our sign-up page in a new tab with your details filled in. Unsubscribe at any time.",btn:"Subscribe free",fine:"Opens our sign-up page in a new tab. Unsubscribe at any time.",priv:"Privacy policy",setT:"Sign-up is not connected yet",setP:"Visitors do not see this section until you add your sign-up link. This page cannot store visitors’ details itself, so the link should go to an email service that does (for example Brevo, MailerLite, Buttondown or a Google Form). Only you see this card.",setB:"Add sign-up link"},
es:{sec:"Avisos gratis por email",badge:"Gratis",h:"Noticias de última hora en tu correo",p:"Déjanos tu nombre y tu email y recibe información y noticias de última hora, gratis.",p1l:"Gratis",p1t:"Información y noticias de última hora por email",p2l:"Premium",p2s:"De pago · próximamente",p2t:"Noticias de última hora por Telegram",ln:"Nombre",le:"Email",fine2:"Abre nuestra página de registro en una pestaña nueva con tus datos ya escritos. Puedes darte de baja cuando quieras.",btn:"Suscríbete gratis",fine:"Abre nuestra página de registro en una pestaña nueva. Puedes darte de baja cuando quieras.",priv:"Política de privacidad",setT:"El registro aún no está conectado",setP:"Los visitantes no verán esta sección hasta que añadas tu enlace de registro. Esta página no puede guardar los datos de los visitantes, así que el enlace debe llevar a un servicio de email que sí lo haga (por ejemplo Brevo, MailerLite, Buttondown o un formulario de Google). Solo tú ves esta tarjeta.",setB:"Añadir enlace de registro"},
fr:{sec:"Alertes gratuites par e-mail",badge:"Gratuit",h:"Les dernières infos dans votre boîte mail",p:"Laissez votre nom et votre e-mail et recevez gratuitement informations et actualités de dernière minute.",p1l:"Gratuit",p1t:"Informations et actualités de dernière minute par e-mail",p2l:"Premium",p2s:"Payant · bientôt",p2t:"Actualités de dernière minute sur Telegram",ln:"Nom",le:"E-mail",fine2:"Ouvre notre page d’inscription dans un nouvel onglet avec vos informations déjà remplies. Désabonnement possible à tout moment.",btn:"S’abonner gratuitement",fine:"Ouvre notre page d’inscription dans un nouvel onglet. Désabonnement possible à tout moment.",priv:"Politique de confidentialité",setT:"L’inscription n’est pas encore connectée",setP:"Les visiteurs ne voient pas cette section tant que vous n’ajoutez pas votre lien d’inscription. Cette page ne peut pas enregistrer les données des visiteurs ; le lien doit donc mener à un service d’e-mailing qui le fait (par exemple Brevo, MailerLite, Buttondown ou un Google Form). Vous seul voyez cette carte.",setB:"Ajouter le lien d’inscription"},
it:{sec:"Aggiornamenti gratis via email",badge:"Gratis",h:"Le ultime notizie nella tua casella",p:"Lascia il tuo nome e la tua email e ricevi gratis informazioni e notizie dell’ultima ora.",p1l:"Gratis",p1t:"Informazioni e notizie dell’ultima ora via email",p2l:"Premium",p2s:"A pagamento · in arrivo",p2t:"Notizie dell’ultima ora su Telegram",ln:"Nome",le:"Email",fine2:"Apre la nostra pagina di iscrizione in una nuova scheda con i tuoi dati già inseriti. Puoi annullare l’iscrizione in qualsiasi momento.",btn:"Iscriviti gratis",fine:"Apre la nostra pagina di iscrizione in una nuova scheda. Puoi annullare l’iscrizione in qualsiasi momento.",priv:"Informativa sulla privacy",setT:"L’iscrizione non è ancora collegata",setP:"I visitatori non vedono questa sezione finché non aggiungi il link di iscrizione. Questa pagina non può salvare i dati dei visitatori, quindi il link deve portare a un servizio email che lo faccia (ad esempio Brevo, MailerLite, Buttondown o un Modulo Google). Solo tu vedi questa scheda.",setB:"Aggiungi link di iscrizione"},
pt:{sec:"Avisos grátis por email",badge:"Grátis",h:"Notícias de última hora no seu email",p:"Deixe o seu nome e email e receba, grátis, informação e notícias de última hora.",p1l:"Grátis",p1t:"Informação e notícias de última hora por email",p2l:"Premium",p2s:"Pago · em breve",p2t:"Notícias de última hora no Telegram",ln:"Nome",le:"Email",fine2:"Abre a nossa página de inscrição num novo separador com os seus dados já preenchidos. Pode cancelar a subscrição quando quiser.",btn:"Subscrever grátis",fine:"Abre a nossa página de inscrição num novo separador. Pode cancelar a subscrição quando quiser.",priv:"Política de privacidade",setT:"A inscrição ainda não está ligada",setP:"Os visitantes não veem esta secção até adicionar o seu link de inscrição. Esta página não consegue guardar os dados dos visitantes, por isso o link deve levar a um serviço de email que o faça (por exemplo Brevo, MailerLite, Buttondown ou um Formulário Google). Só você vê este cartão.",setB:"Adicionar link de inscrição"},
zh:{sec:"免费邮件更新",badge:"免费",h:"突发新闻直达你的邮箱",p:"留下姓名和邮箱，免费接收市场资讯和突发新闻。",p1l:"免费",p1t:"通过邮件获取资讯和突发新闻",p2l:"Premium",p2s:"付费 · 即将推出",p2t:"通过 Telegram 获取突发新闻",ln:"姓名",le:"邮箱",fine2:"将在新标签页打开我们的注册页面，并自动填入你的信息。可随时退订。",btn:"免费订阅",fine:"将在新标签页打开我们的注册页面。可随时退订。",priv:"隐私政策",setT:"订阅功能尚未连接",setP:"在你添加订阅链接之前，访客看不到此板块。本页面无法自行保存访客信息，因此链接应指向能保存信息的邮件服务（例如 Brevo、MailerLite、Buttondown 或 Google 表单）。只有你能看到这张卡片。",setB:"添加订阅链接"},
ko:{sec:"무료 이메일 소식",badge:"무료",h:"속보를 메일로 받아보세요",p:"이름과 이메일을 남기면 시장 정보와 속보를 무료로 받아볼 수 있습니다.",p1l:"무료",p1t:"이메일로 받는 정보와 속보",p2l:"프리미엄",p2s:"유료 · 곧 출시",p2t:"텔레그램으로 받는 속보",ln:"이름",le:"이메일",fine2:"입력하신 정보가 채워진 가입 페이지가 새 탭에서 열립니다. 언제든 구독을 취소할 수 있습니다.",btn:"무료 구독",fine:"새 탭에서 가입 페이지가 열립니다. 언제든 구독을 취소할 수 있습니다.",priv:"개인정보 처리방침",setT:"가입 기능이 아직 연결되지 않았습니다",setP:"가입 링크를 추가하기 전에는 방문자에게 이 섹션이 보이지 않습니다. 이 페이지는 방문자 정보를 직접 저장할 수 없으므로, 링크는 이를 저장하는 이메일 서비스(예: Brevo, MailerLite, Buttondown, Google 설문)로 연결해야 합니다. 이 카드는 본인에게만 보입니다.",setB:"가입 링크 추가"}};
function sgt(k){var d=SGT[typeof LANG!=="undefined"?LANG:"en"]||SGT.en;return d[k]||SGT.en[k]}
function sgUrl(u){u=String(u||"").trim();return /^https:\/\/[^\s"'<>]+$/i.test(u)?u:""}
window.WB_sub=function(){var g=S.signup||{},u=sgUrl(g.url),own=typeof canEdit!=="undefined"&&canEdit;if(!u&&!own)return "";
 var pv=sgUrl(g.privacy),tpl=/\{(name|email)\}/.test(u||""),left='<div class="sl"><img src="assets/avatar-wallie.webp" alt="" width="64" height="64" loading="lazy"><div><span class="sbadge">'+esc(sgt("badge"))+'</span><h3>'+esc(u?sgt("h"):sgt("setT"))+'</h3><p>'+esc(u?sgt("p"):sgt("setP"))+'</p>'+(u?'<div class="splans"><div class="spl"><b>'+esc(sgt("p1l"))+'</b><span>'+esc(sgt("p1t"))+'</span></div><div class="spl nx"><b>'+esc(sgt("p2l"))+'</b><em>'+esc(sgt("p2s"))+'</em><span>'+esc(sgt("p2t"))+'</span></div></div>':'')+'</div></div>',right;
 if(u){var fields=tpl?'<label class="sf1" for="sgn_name"><span>'+esc(sgt("ln"))+'</span><input id="sgn_name" type="text" autocomplete="name" maxlength="80"></label><label class="sf1" for="sgn_email"><span>'+esc(sgt("le"))+'</span><input id="sgn_email" type="email" inputmode="email" autocomplete="email" maxlength="120"></label>':'';
  right='<div class="sr2">'+fields+'<a class="sbtn" id="sgn_go" href="'+esc(tpl?"#":u)+'" target="_blank" rel="noopener noreferrer"'+(tpl?' aria-disabled="true" data-tpl="'+esc(u)+'"':'')+'>✉ '+esc(sgt("btn"))+' ↗</a><p class="sfine">'+esc(sgt(tpl?"fine2":"fine"))+(pv?' <a href="'+esc(pv)+'" target="_blank" rel="noopener noreferrer">'+esc(sgt("priv"))+'</a>':'')+'</p></div>'}
 else right='<div class="sr2"><button type="button" class="sbtn" data-sgn="setup">⚙ '+esc(sgt("setB"))+'</button></div>';
 return '<h2 class="dh">✉️ '+esc(sgt("sec"))+'</h2><section class="sgn'+(u?'':' own')+'" aria-label="'+esc(sgt("sec"))+'">'+left+right+'</section>'};
/* the button is a real link (the viewer blocks scripted navigation); its address is rebuilt as the visitor types */
function sgnSync(){var a=$("sgn_go");if(!a||!a.dataset.tpl)return;var n=($("sgn_name")||{}).value||"",m=(($("sgn_email")||{}).value||"").trim(),ok=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m);
 a.setAttribute("aria-disabled",ok?"false":"true");a.setAttribute("href",ok?a.dataset.tpl.replace(/\{name\}/g,encodeURIComponent(n.trim())).replace(/\{email\}/g,encodeURIComponent(m)):"#")}
document.addEventListener("input",function(e){if(e.target&&(e.target.id==="sgn_name"||e.target.id==="sgn_email"))sgnSync()});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("#sgn_go");if(a&&a.getAttribute("aria-disabled")==="true"){e.preventDefault();var m=$("sgn_email");if(m)m.focus()}});
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-sgn]");if(!b)return;edTab="Signup";var ed=$("edit");if(ed)ed.click()});
function subTab(){S.signup=S.signup||{url:"",privacy:""};var g=S.signup,u=sgUrl(g.url);
 return '<p class="hint">Free email sign-up on the home page (information and breaking news by email; Premium with breaking news on Telegram is shown as coming soon). This page cannot store visitors’ details, so the button opens a sign-up page that lives on an email service (Brevo, MailerLite, Buttondown, Mailchimp or a Google Form all have free plans). Create the form there asking for name and email, turn on double opt-in and an unsubscribe link, then paste its link below. In Brevo: Marketing → Forms → Sign-up → Create → Share → copy the form URL (full steps in guia-registro-email.md in the repository). Until a link is set, visitors do not see the section and only you see a setup card.</p><div class="row">'
  +inp("signup.url","Sign-up page link (must start with https://)",g.url||"")+(g.url&&!u?'<p class="hint" style="color:var(--down);margin:4px 0 0">This link is not valid, so the section stays hidden. It must start with https://</p>':'')
  +'<p class="hint" style="margin:6px 0 0">Optional: if your service can prefill the form from the link, put {name} and {email} where they go, for example https://forms.example.com/join?name={name}&amp;email={email}. The home page then shows name and email boxes and fills them in on the sign-up page. With a plain link, visitors type their details there. Brevo’s hosted form does not document prefilling, so use the plain link for Brevo.</p>'
  +inp("signup.privacy","Privacy policy link (optional, shown under the button)",g.privacy||"")
  +'<p class="hint" style="margin:8px 0 0">Tip: add a consent checkbox that is not pre-ticked and name the person or company that runs the list. Collect only what you need.</p></div>'}
(function(){try{if(typeof renderAll==="function"){var _raS=renderAll;renderAll=function(){var r=_raS.apply(this,arguments);return r}}}catch(e){}})();
'''

# plans: an empty price field means "paid plan, price not announced yet" (nothing is invented)
rep('<div class="pr">\'+esc(p.price)+\'<small style="font-size:.8rem;color:var(--muted)"> /month</small></div><p class="in">','<div class="pr">\'+(String(p.price||"").trim()?esc(p.price)+\'<small style="font-size:.8rem;color:var(--muted)"> /month</small>\':\'<span style="font-size:1.1rem">Paid plan</span><small style="font-size:.8rem;color:var(--muted)"> · price to be announced</small>\')+\'</div><p class="in">')
rep('<div class="pr">\'+esc(p.price)+\'<small style="font-size:.8rem;color:var(--muted)"> /month at launch</small></div>','<div class="pr">\'+(String(p.price||"").trim()?esc(p.price)+\'<small style="font-size:.8rem;color:var(--muted)"> /month at launch</small>\':\'<span style="font-size:1.1rem">Paid plan</span><small style="font-size:.8rem;color:var(--muted)"> · price to be announced</small>\')+\'</div>')
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('signup patch OK',len(s))
