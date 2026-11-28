import json, copy
H=json.load(open('host-site/content.json',encoding='utf8'))      # Hostinger site (design he likes)
B=json.load(open('build/content.json',encoding='utf8'))          # refreshed data prepared earlier
L=['en','es','fr','it','pt','zh','ko']
def loc(o,key,vals):
    assert len(vals)==7,key
    for l,v in zip(L,vals): o[key if l=='en' else key+'_'+l]=v

# ---- big blocks that come straight from the refreshed data ----
H['headline']=B['headline']
H['news']=B['news']            # 18 stories, 19-27 Nov, 7 languages
H['cal']=B['cal']              # 93 events
for k in list(B):
    if k.startswith('footer'): H[k]=B[k]
H['bubbles']=B['bubbles']; H['stocks']=B['stocks']; H['metals']=B['metals']

# ---- videos: only Breaking News stays ----
keep=[v for v in H['videos'] if v['url'].endswith('fb00e42a2dad6f964a7d11fee82aab74.mp4')]
assert len(keep)==1
keep[0]['pin']=True
keep[0]['url']='assets/breaking-news-v2.mp4'   # same intro, with the owner replacing the stock actor
H['videos']=keep
# ---- second video: the team in the studio (vertical, 8 s) ----
H['videos'].append({
 "title":"WallBlock News · Meet the team","text":"Wallie, Bullish and Bearish in the WallBlock News studio.",
 "title_es":"WallBlock News · Conoce al equipo","text_es":"Wallie, Bullish y Bearish en el estudio de WallBlock News.",
 "title_fr":"WallBlock News · Découvrez l’équipe","text_fr":"Wallie, Bullish et Bearish dans le studio de WallBlock News.",
 "title_it":"WallBlock News · Conosci il team","text_it":"Wallie, Bullish e Bearish nello studio di WallBlock News.",
 "title_pt":"WallBlock News · Conheça a equipa","text_pt":"Wallie, Bullish e Bearish no estúdio da WallBlock News.",
 "title_zh":"WallBlock News · 认识团队","text_zh":"Wallie、Bullish 和 Bearish 在 WallBlock News 演播室。",
 "title_ko":"WallBlock News · 팀을 소개합니다","text_ko":"WallBlock News 스튜디오의 Wallie, Bullish, Bearish.",
 "url":"assets/wallblock-equipo.mp4","portrait":True})

# ---- price bar ----
def item(name,value,pct,group,link): return {"name":name,"value":value,"pct":pct,"link":link,"group":group}
TV='https://www.tradingview.com/symbols/'
NEW=[
 item("S&P 500","7,297.49 (close)",1.60,"Indices",TV+"SPX/"),
 item("Nasdaq","24,129.50 (close)",2.31,"Indices",TV+"NASDAQ-IXIC/"),
 item("Dow Jones","50,774.94 (close)",1.18,"Indices",TV+"DJ-DJI/"),
 item("Russell 2000","2,750.30 (close)",1.71,"Indices",TV+"RUSSELL-RUT/"),
 item("STOXX 600","643.85 (close)",1.08,"Indices",TV+"STOXX-SXXP/"),
 item("DAX","25,441.24 (close)",0.90,"Indices",TV+"XETR-DAX/"),
 item("Nikkei 225","58,711.11 (Fri close)",2.11,"Asia",TV+"TVC-NI225/"),
 item("Hang Seng","22,694.77 (Fri close)",2.11,"Asia",TV+"TVC-HSI/"),
 item("Kospi","4,915.68 (Fri close)",4.34,"Asia",TV+"KRX-KOSPI/"),
 item("Bitcoin","$59,279 (Sat 7:18 am ET)",-1.17,"Crypto",TV+"BTCUSD/"),
 item("Ether","$1,650 (Sat 7:18 am ET)",-0.79,"Crypto",TV+"ETHUSD/"),
 item("Gold","$3,644.05 (spot, 4:40 pm ET)",2.16,"Commodities",TV+"XAUUSD/"),
 item("Brent","$95.44 (Fri settle)",-1.2,"Commodities",TV+"UKOIL/"),
 item("WTI Oil","$83.08 (Fri settle)",-0.72,"Commodities",TV+"USOIL/"),
 item("Nvidia","$150.49 (close)",0.80,"Stocks",TV+"NASDAQ-NVDA/"),
 item("AMD","$424.54 (close)",4.56,"Stocks",TV+"NASDAQ-AMD/"),
 item("Anthropic (ANT)","$91.88 (close)",10.98,"Stocks",TV+"NASDAQ-ANT/"),
]
# keep each existing item's own link when the name matches (his links stay)
old={i['name']:i for i in H['index']}
for n in NEW:
    if n['name'] in old and old[n['name']].get('link'): n['link']=old[n['name']]['link']
H['index']=NEW

# ---- data panels ----
P=H['panels']
loc(P,'asof',["Latest data · 27–28 Nov","Últimos datos · 27–28 nov","Derniers chiffres · 27–28 nov.","Ultimi dati · 27–28 nov","Últimos dados · 27–28 nov","最新数据 · 11月27–28日","최신 데이터 · 11월 27–28일"])
by={it['title']:it for it in P['items']}
fed=by['Fed · December meeting']; fed['value']="99 %"; fed['bar']=99; fed['src']="CME FedWatch via Investing.com · 27 Nov"
y=by['US 10-year yield']; y['value']="4.94 %"; y.pop('bar',None)
loc(y,'sub',["Friday close","cierre del viernes","clôture de vendredi","chiusura di venerdì","fecho de sexta-feira","周五收盘","금요일 종가"]); y['src']="Yahoo Finance via Trade Pattern Lab · 27 Nov"
e=by['Spot bitcoin ETFs']; e['value']="−389 M$"; e['tone']="down"; e['bar']=78
loc(e,'sub',["net, Fri 27 Nov · 8th day of outflows","neto, vie 27 nov · 8.º día de salidas","net, ven. 27 nov. · 8e jour de sorties","netto, ven 27 nov · 8º giorno di deflussi","líquido, sex 27 nov · 8.º dia de saídas","净额，11月27日周五 · 连续第8天净流出","순유출, 11월 27일(금) · 8일 연속 순유출"])
e['rows']=[{"tone":"down","v":"−5.78 B$"}]
loc(e['rows'][0],'k',["Month to date","Mes en curso","Mois en cours","Mese in corso","Mês em curso","本月累计","이번 달 누계"])
e['rows'][0]['v']="−5.78 B$"; e['src']="Farside via Blockchainreporter · 27 Nov"
s=by['Stablecoins']; s['value']="−17.2 B$"; s['tone']="down"
loc(s,'sub',["total supply, last 30 days · −5.7 %","oferta total, últimos 30 días · −5,7 %","offre totale, 30 derniers jours · −5,7 %","offerta totale, ultimi 30 giorni · −5,7%","oferta total, últimos 30 dias · −5,7%","总供应量，近30天 · −5.7%","총 공급량, 최근 30일 · −5.7%"])
s['src']="DefiLlama via InsideBitcoins · 27 Nov"

# ---- Fear & Greed: own section (replaces the small gauge panel) ----
P['items']=[i for i in P['items'] if i['title']!='Crypto fear & greed']
fg={"value":9,"yesterday":9,"week":8,"month":46,"high":{"value":82,"date":"2026-08-27"},"low":{"value":5,"date":"2026-02-06"},"src":"CoinMarketCap"}
loc(fg,'asof',["Nov 28, 2026","28 nov 2026","28 nov. 2026","28 nov 2026","28 nov 2026","2026年11月28日","2026년 11월 28일"])
H['fearGreed']=fg

# ---- numbers formatted per language (decimal comma, M$ / Md$ / mld $) ----
loc(fed,'value',["99 %","99 %","99 %","99%","99%","99%","99%"])
loc(y,'value',["4.94 %","4,94 %","4,94 %","4,94%","4,94%","4.94%","4.94%"])
loc(e,'value',["−389 M$"]*7)
loc(e['rows'][0],'v',["−5.78 B$","−5.780 M$","−5,78 Md$","−5,78 mld $","−5.780 M$","−5.78 B$","−5.78 B$"])
loc(s,'value',["−17.2 B$","−17.200 M$","−17,2 Md$","−17,2 mld $","−17.200 M$","−17.2 B$","−17.2 B$"])

# ---- crypto list used by the Markets window ----
CR={c['s']:c for c in B['bubbles']['coins']}
items=[]
for sym,span in [("BTC",[3,2]),("ETH",[2,2]),("XRP",None),("BNB",None),("SOL",None),("HYPE",None),("DOGE",None),("TRX",None),("ADA",None),("AVAX",None)]:
    c=CR[sym]; it={"name":sym,"pct":c['d1'],"link":TV+sym+"USD/"}
    if span: it['span']=span
    items.append(it)
hc=H['heatCrypto']; hc['items']=items
hc['asof']="28 Nov · 24 h"; hc['asof_es']="28 nov · 24 h"; hc['src']="CoinLore (28 Nov, 7:18 am ET)"

json.dump(H,open('build/host_content.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('ok',len(json.dumps(H,ensure_ascii=False)),'news',len(H['news']),'cal',len(H['cal']),'index',len(H['index']),'videos',[v['title'] for v in H['videos']])
print('panel titles',[i['title'] for i in P['items']])
