# Plans: Free (the website), Pro (information and breaking news by email, free for now), Premium (paid, Telegram, no price yet).
# Top videos: Breaking News (pinned) + the avatars' presentation WITH voice (the Spanish intro) for every language.
import json
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
H=json.load(open(D+'build/host_content.json',encoding='utf8'))
L=['en','es','fr','it','pt','zh','ko']
def tw(d,key,vals):
    for l,v in zip(L,vals): d[key if l=='en' else key+'_'+l]=v

def plan(name,price,intro,feats):
    d={"name":name,"price":price}; tw(d,'intro',intro); tw(d,'features',feats); return d

FREE=plan("Free","$0",
 ["The website, always free","La web, siempre gratis","Le site, toujours gratuit","Il sito, sempre gratis","O site, sempre grátis","网站始终免费","웹사이트는 항상 무료"],
 ["News on US, Asian and crypto markets, updated daily\nPrice bar and daily-close charts\nEconomic calendar in US and European time\nVideos, search and favorites\nNo ads",
  "Noticias de los mercados de EE. UU., Asia y cripto, actualizadas a diario\nBarra de precios y gráficos de cierre diario\nCalendario económico en hora de EE. UU. y europea\nVídeos, buscador y favoritos\nSin anuncios",
  "Actualités des marchés américains, asiatiques et crypto, mises à jour chaque jour\nBarre des prix et graphiques de clôture quotidienne\nCalendrier économique à l’heure américaine et européenne\nVidéos, recherche et favoris\nSans publicité",
  "Notizie sui mercati USA, asiatici e crypto, aggiornate ogni giorno\nBarra dei prezzi e grafici di chiusura giornaliera\nCalendario economico in ora USA ed europea\nVideo, ricerca e preferiti\nNessuna pubblicità",
  "Notícias dos mercados dos EUA, da Ásia e cripto, atualizadas todos os dias\nBarra de preços e gráficos de fecho diário\nCalendário económico em hora dos EUA e europeia\nVídeos, pesquisa e favoritos\nSem anúncios",
  "美国、亚洲和加密货币市场新闻，每日更新\n价格栏和每日收盘图表\n美国和欧洲时间的经济日历\n视频、搜索和收藏\n无广告",
  "미국·아시아·암호화폐 시장 뉴스, 매일 업데이트\n가격 바와 일일 종가 차트\n미국·유럽 시간 경제 캘린더\n영상, 검색, 즐겨찾기\n광고 없음"])
PRO=plan("Pro","Free for now",
 ["Everything in Free, plus:","Todo lo del plan Free, más:","Tout Free, plus :","Tutto Free, più:","Tudo do plano Free, mais:","包含 Free 的全部内容，另加：","Free의 모든 기능에 더해:"],
 ["Information and breaking news by email","Información y noticias de última hora por email","Informations et actualités de dernière minute par e-mail","Informazioni e notizie dell’ultima ora via email","Informação e notícias de última hora por email","通过邮件获取资讯和突发新闻","이메일로 받는 정보와 속보"])
PREMIUM=plan("Premium","",
 ["Everything in Pro, plus:","Todo lo de Pro, más:","Tout Pro, plus :","Tutto Pro, più:","Tudo do Pro, mais:","包含 Pro 的全部内容，另加：","Pro의 모든 기능에 더해:"],
 ["Breaking news on Telegram*","Noticias de última hora por Telegram*","Actualités de dernière minute sur Telegram*","Notizie dell’ultima ora su Telegram*","Notícias de última hora no Telegram*","通过 Telegram 获取突发新闻*","텔레그램으로 받는 속보*"])
H['plans']=[FREE,PRO,PREMIUM]

P=H.get('pricing',{})
P['popular']='Pro'
tw(P,'subtitle',[
 "The website is free. Pro, with news by email, is free for now. Premium, with breaking news on Telegram, is coming soon.",
 "La web es gratis. Pro, con noticias por email, es gratis por ahora. Premium, con noticias de última hora por Telegram, llegará pronto.",
 "Le site est gratuit. Pro, avec les actualités par e-mail, est gratuit pour l’instant. Premium, avec les actualités de dernière minute sur Telegram, arrive bientôt.",
 "Il sito è gratuito. Pro, con le notizie via email, è gratis per ora. Premium, con le notizie dell’ultima ora su Telegram, arriverà presto.",
 "O site é grátis. O Pro, com notícias por email, é grátis por agora. O Premium, com notícias de última hora no Telegram, chega em breve.",
 "网站免费。带邮件新闻的 Pro 目前免费。带 Telegram 突发新闻的 Premium 即将推出。",
 "웹사이트는 무료입니다. 이메일 뉴스가 포함된 Pro는 현재 무료이며, 텔레그램 속보가 포함된 Premium은 곧 출시됩니다."])
P['compare']=[["Website","News, prices, economic calendar and videos","yes","yes","yes"],
              ["Website","Ads","None","None","None"],
              ["Alerts","Information and breaking news by email","no","Free for now","yes"],
              ["Alerts","Breaking news on Telegram","no","no","soon"]]
CMP={'es':[["Web","Noticias, precios, calendario económico y vídeos"],["Web","Anuncios"],["Avisos","Información y noticias de última hora por email"],["Avisos","Noticias de última hora por Telegram"]],
 'fr':[["Site","Actualités, prix, calendrier économique et vidéos"],["Site","Publicités"],["Alertes","Informations et actualités de dernière minute par e-mail"],["Alertes","Actualités de dernière minute sur Telegram"]],
 'it':[["Sito","Notizie, prezzi, calendario economico e video"],["Sito","Pubblicità"],["Avvisi","Informazioni e notizie dell’ultima ora via email"],["Avvisi","Notizie dell’ultima ora su Telegram"]],
 'pt':[["Site","Notícias, preços, calendário económico e vídeos"],["Site","Anúncios"],["Alertas","Informação e notícias de última hora por email"],["Alertas","Notícias de última hora no Telegram"]],
 'zh':[["网站","新闻、价格、经济日历和视频"],["网站","广告"],["提醒","通过邮件获取资讯和突发新闻"],["提醒","通过 Telegram 获取突发新闻"]],
 'ko':[["웹사이트","뉴스, 가격, 경제 캘린더, 영상"],["웹사이트","광고"],["알림","이메일로 받는 정보와 속보"],["알림","텔레그램으로 받는 속보"]]}
for l,v in CMP.items(): P['compare_'+l]=v
FAQ={'en':[["Is the website free?","Yes. The website with news, prices, the economic calendar and videos is free."],
 ["What does Pro include, and what does it cost?","Pro adds information and breaking news by email. It is free for now."],
 ["What is Premium?","Premium will be a paid plan with breaking news on Telegram. The price has not been set yet and nothing can be bought today."],
 ["Is WallBlock investment advice?","No. WallBlock News and Wallie inform about the markets only. Nothing on the site is a recommendation to buy or sell."]],
 'es':[["¿La web es gratis?","Sí. La web con noticias, precios, calendario económico y vídeos es gratis."],
 ["¿Qué incluye Pro y cuánto cuesta?","Pro añade información y noticias de última hora por email. Por ahora es gratis."],
 ["¿Qué es Premium?","Premium será un plan de pago con noticias de última hora por Telegram. El precio aún no está fijado y hoy no se puede comprar nada."],
 ["¿WallBlock es asesoramiento de inversión?","No. WallBlock News y Wallie solo informan sobre los mercados. Nada en la web es una recomendación de compra o venta."]],
 'fr':[["Le site est-il gratuit ?","Oui. Le site avec actualités, prix, calendrier économique et vidéos est gratuit."],
 ["Que comprend Pro, et combien coûte-t-il ?","Pro ajoute les informations et actualités de dernière minute par e-mail. Il est gratuit pour l’instant."],
 ["Qu’est-ce que Premium ?","Premium sera une offre payante avec les actualités de dernière minute sur Telegram. Le prix n’est pas encore fixé et rien ne peut être acheté aujourd’hui."],
 ["WallBlock est-il un conseil en investissement ?","Non. WallBlock News et Wallie informent uniquement sur les marchés. Rien sur le site n’est une recommandation d’achat ou de vente."]],
 'it':[["Il sito è gratuito?","Sì. Il sito con notizie, prezzi, calendario economico e video è gratuito."],
 ["Cosa include Pro e quanto costa?","Pro aggiunge informazioni e notizie dell’ultima ora via email. Per ora è gratis."],
 ["Cos’è Premium?","Premium sarà un piano a pagamento con le notizie dell’ultima ora su Telegram. Il prezzo non è ancora stato fissato e oggi non si può acquistare nulla."],
 ["WallBlock è una consulenza di investimento?","No. WallBlock News e Wallie informano soltanto sui mercati. Nulla sul sito è una raccomandazione di acquisto o vendita."]],
 'pt':[["O site é grátis?","Sim. O site com notícias, preços, calendário económico e vídeos é grátis."],
 ["O que inclui o Pro e quanto custa?","O Pro acrescenta informação e notícias de última hora por email. Por agora é grátis."],
 ["O que é o Premium?","O Premium será um plano pago com notícias de última hora no Telegram. O preço ainda não está definido e hoje não é possível comprar nada."],
 ["A WallBlock é aconselhamento de investimento?","Não. A WallBlock News e o Wallie apenas informam sobre os mercados. Nada no site é uma recomendação de compra ou venda."]],
 'zh':[["网站是免费的吗？","是的。包含新闻、价格、经济日历和视频的网站免费。"],
 ["Pro 包含什么，价格是多少？","Pro 增加通过邮件获取的资讯和突发新闻，目前免费。"],
 ["Premium 是什么？","Premium 将是通过 Telegram 提供突发新闻的付费方案。价格尚未确定，目前无法购买。"],
 ["WallBlock 是投资建议吗？","不是。WallBlock News 和 Wallie 仅提供市场信息，网站上的任何内容都不是买卖建议。"]],
 'ko':[["웹사이트는 무료인가요?","네. 뉴스, 가격, 경제 캘린더, 영상이 있는 웹사이트는 무료입니다."],
 ["Pro에는 무엇이 포함되고 가격은 얼마인가요?","Pro는 이메일로 받는 정보와 속보를 추가합니다. 현재는 무료입니다."],
 ["Premium은 무엇인가요?","Premium은 텔레그램으로 속보를 받는 유료 요금제가 될 예정입니다. 가격은 아직 정해지지 않았고 현재는 구매할 수 없습니다."],
 ["WallBlock은 투자 조언인가요?","아닙니다. WallBlock News와 Wallie는 시장 정보만 제공합니다. 사이트의 어떤 내용도 매수나 매도 권유가 아닙니다."]]}
P['faq']=FAQ['en']
for l in L[1:]: P['faq_'+l]=FAQ[l]
H['pricing']=P

# top of the page: the avatars' presentation (Spanish intro, with voice) next to the Breaking News video, for every language
H['heroVideo']='assets/wallblock-intro-es.mp4'
H['heroVideo_es']='assets/wallblock-intro-es.mp4'
H.setdefault('signup',{"url":"","privacy":""})
json.dump(H,open(D+'build/host_content.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print([(p['name'],p['price']) for p in H['plans']],'| hero:',H['heroVideo'])
