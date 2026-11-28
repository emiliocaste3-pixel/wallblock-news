# Wallie AI (Ask Wallie and WallBlock Chat) becomes a Premium feature + updated "How to use" steps.
# Runs after patch_top.py and edits build/host_index_final.html in place. The owner (Edit site) can still test the chat.
import re
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:110]); s=s.replace(old,new)
def rep_line(prefix,new):
    global s
    m=re.findall(r'^'+re.escape(prefix)+r'[^\n]*\n',s,re.M); assert len(m)==1,(prefix,len(m)); s=s.replace(m[0],new+'\n')

rep_line('function wallieLeft(){','function wallieLeft(){if(canEdit||plan>=2)return Infinity;return 0}')
rep_line('function trialLeft(){','function trialLeft(){if(canEdit||plan>=2)return Infinity;return 0}')
rep_line('function lockWallie(){','function lockWallie(){wlock()}')
rep_line('function lockTrial(){','function lockTrial(){wlock()}')

JS=r'''
/* ===== Wallie AI is a Premium feature; how-to-use steps ===== */
var WLK={
en:{h:"Wallie AI is part of Premium",p:"Wallie is our AI agent: ask it about the news and the markets and it answers on the subject, including how things work and how to use WallBlock. Premium is coming soon. Meanwhile the news, prices, calendar and videos stay free.",b1:"See Premium",b2:"Back to the news",b3:"Get free email updates"},
es:{h:"Wallie IA forma parte de Premium",p:"Wallie es nuestro agente de IA: pregúntale sobre las noticias y los mercados y te responde sobre la materia, incluido cómo funcionan las cosas y cómo usar WallBlock. Premium llegará pronto. Mientras tanto, las noticias, los precios, el calendario y los vídeos siguen siendo gratis.",b1:"Ver Premium",b2:"Volver a las noticias",b3:"Recibe avisos gratis por email"},
fr:{h:"Wallie IA fait partie de Premium",p:"Wallie est notre agent IA : posez-lui des questions sur l’actualité et les marchés, il répond sur le sujet, y compris sur le fonctionnement des choses et l’utilisation de WallBlock. Premium arrive bientôt. En attendant, l’actualité, les prix, le calendrier et les vidéos restent gratuits.",b1:"Voir Premium",b2:"Retour aux actualités",b3:"Recevoir les alertes gratuites par e-mail"},
it:{h:"Wallie IA fa parte di Premium",p:"Wallie è il nostro agente IA: fagli domande su notizie e mercati e risponde sull’argomento, compreso come funzionano le cose e come usare WallBlock. Premium arriverà presto. Nel frattempo notizie, prezzi, calendario e video restano gratuiti.",b1:"Vedi Premium",b2:"Torna alle notizie",b3:"Ricevi gli avvisi gratuiti via email"},
pt:{h:"O Wallie IA faz parte do Premium",p:"O Wallie é o nosso agente de IA: faça-lhe perguntas sobre as notícias e os mercados e ele responde sobre o assunto, incluindo como as coisas funcionam e como usar a WallBlock. O Premium chega em breve. Entretanto, as notícias, os preços, o calendário e os vídeos continuam grátis.",b1:"Ver Premium",b2:"Voltar às notícias",b3:"Receber avisos grátis por email"},
zh:{h:"Wallie AI 属于 Premium",p:"Wallie 是我们的 AI 智能体：向它询问新闻和市场相关问题，它会就相关主题作答，包括事物如何运作以及如何使用 WallBlock。Premium 即将推出。在此期间，新闻、价格、日历和视频仍然免费。",b1:"查看 Premium",b2:"返回新闻",b3:"免费接收邮件提醒"},
ko:{h:"Wallie AI는 Premium에 포함됩니다",p:"Wallie는 저희 AI 에이전트입니다. 뉴스와 시장에 대해 물어보면 해당 주제에 맞게 답하며, 작동 원리와 WallBlock 사용법도 알려 드립니다. Premium은 곧 출시됩니다. 그동안 뉴스, 가격, 캘린더, 영상은 계속 무료입니다.",b1:"Premium 보기",b2:"뉴스로 돌아가기",b3:"무료 이메일 알림 받기"}};
function wlk(k){var d=WLK[typeof LANG!=="undefined"?LANG:"en"]||WLK.en;return d[k]||WLK.en[k]}
function wlock(){$("list").innerHTML='<div class="card" style="text-align:center"><img src="'+WALLIE+'" alt="" style="width:120px;height:120px;object-fit:cover;object-position:50% 30%;border-radius:50%;border:3px solid var(--accent)"><h2 style="margin-top:10px">'+esc(wlk("h"))+'</h2><p>'+esc(wlk("p"))+'</p><div class="acts" style="justify-content:center;margin-top:10px"><button class="tab pri" id="wl1">'+esc(wlk("b1"))+'</button><button class="tab" id="wl3">'+esc(wlk("b3"))+'</button><button class="tab" id="wl2">'+esc(wlk("b2"))+'</button></div></div>';
 $("wl1").onclick=function(){cat="Plans";tabs();list()};$("wl2").onclick=function(){cat="All";tabs();list()};$("wl3").onclick=function(){goSignup()}}
(function(){
 var S6={en:["Meet Wallie, our AI","Wallie is the AI agent in WallBlock Premium (coming soon). Ask it about the news and the markets and it answers on the subject, including how things work and how to use the site."],
  es:["Conoce a Wallie, nuestra IA","Wallie es el agente de IA de WallBlock Premium (próximamente). Pregúntale sobre las noticias y los mercados y te responde sobre la materia, incluido cómo funcionan las cosas y cómo usar la web."],
  fr:["Découvrez Wallie, notre IA","Wallie est l’agent IA de WallBlock Premium (bientôt). Posez-lui des questions sur l’actualité et les marchés : il répond sur le sujet, y compris sur le fonctionnement des choses et l’utilisation du site."],
  it:["Conosci Wallie, la nostra IA","Wallie è l’agente IA di WallBlock Premium (in arrivo). Fagli domande su notizie e mercati: risponde sull’argomento, compreso come funzionano le cose e come usare il sito."],
  pt:["Conheça o Wallie, a nossa IA","O Wallie é o agente de IA do WallBlock Premium (em breve). Faça-lhe perguntas sobre as notícias e os mercados e ele responde sobre o assunto, incluindo como as coisas funcionam e como usar o site."],
  zh:["认识 Wallie，我们的 AI","Wallie 是 WallBlock Premium 的 AI 智能体（即将推出）。向它询问新闻和市场相关问题，它会就相关主题作答，包括事物如何运作以及如何使用本站。"],
  ko:["AI Wallie를 만나보세요","Wallie는 WallBlock Premium의 AI 에이전트입니다(곧 출시). 뉴스와 시장에 대해 물어보면 해당 주제에 맞게 답하며, 작동 원리와 사이트 사용법도 알려 드립니다."]};
 var S7={en:["Get alerts","Free email alerts with information and breaking news. Premium (coming soon) adds breaking news on Telegram."],
  es:["Recibe avisos","Avisos gratis por email con información y noticias de última hora. Premium (próximamente) añade las noticias de última hora por Telegram."],
  fr:["Recevez des alertes","Alertes gratuites par e-mail avec informations et actualités de dernière minute. Premium (bientôt) ajoute les actualités de dernière minute sur Telegram."],
  it:["Ricevi avvisi","Avvisi gratuiti via email con informazioni e notizie dell’ultima ora. Premium (in arrivo) aggiunge le notizie dell’ultima ora su Telegram."],
  pt:["Receba avisos","Avisos grátis por email com informação e notícias de última hora. O Premium (em breve) acrescenta as notícias de última hora no Telegram."],
  zh:["接收提醒","免费邮件提醒，含资讯和突发新闻。Premium（即将推出）增加 Telegram 突发新闻。"],
  ko:["알림 받기","정보와 속보를 담은 무료 이메일 알림. Premium(곧 출시)은 텔레그램 속보를 더합니다."]};
 try{STEPS[6]=["🤖"].concat(S6.en);STEPS[7]=["🔔"].concat(S7.en);STEPS_ES[6]=["🤖"].concat(S6.es);STEPS_ES[7]=["🔔"].concat(S7.es);
  ["fr","it","pt","zh","ko"].forEach(function(l){if(I18N[l]&&I18N[l].st){I18N[l].st[6]=S6[l];I18N[l].st[7]=S7[l]}})}catch(e){}
})();
'''
rep('</body></html>','<script>'+JS+'</script>\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('wallie premium patch OK',len(s))
