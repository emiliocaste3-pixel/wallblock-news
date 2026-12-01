# Publish prep: start from the content the owner last saved from the editor and apply ONLY what the owner asked me for in chat
# and that does not overwrite anything they typed: the video next to Breaking News (the avatars' presentation, with voice).
import json
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
base=json.load(open(D+'build/user_content_v181.json',encoding='utf8'))
base['heroVideo']='assets/wallblock-intro-es.mp4'; base['heroVideo_es']='assets/wallblock-intro-es.mp4'
# footer: the day's key news, written automatically (every figure is from the sources named in the stories)
F={
'footer':"Top stories, Sat Nov 28: the US disabled another ship at its Iran blockade as Hormuz tensions flare (Brent $95.44, +3.1% on the week, OPEC+ meets this weekend); Taiwan’s KMT held Taipei in local elections; Zelensky urged Washington to press Putin. Wall Street closed its half-day session on Friday up 1.60% (S&P 500, 7,297.49). Each story names its sources and date, and each price block shows its own source and time. Figures differ slightly between sources. Not financial advice.",
'footer_es':"Noticias clave del sábado 28 nov: EE. UU. inutilizó otro barco en su bloqueo a Irán y sube la tensión en Ormuz (Brent a 95,44 $, +3,1 % en la semana; la OPEP+ se reúne este fin de semana); el KMT mantuvo Taipéi en las elecciones locales de Taiwán; Zelenski pidió a Washington más presión sobre Putin. Wall Street cerró el viernes su sesión de media jornada con el S&P 500 en 7.297,49 (+1,60 %). Cada noticia indica sus fuentes y su fecha, y cada bloque de precios muestra su propia fuente y hora. Las cifras difieren ligeramente entre fuentes. No es asesoramiento financiero.",
'footer_fr':"À la une, samedi 28 nov. : les États-Unis ont neutralisé un nouveau navire à leur blocus de l’Iran, tension accrue à Ormuz (Brent à 95,44 $, +3,1 % sur la semaine ; l’OPEP+ se réunit ce week-end) ; le KMT conserve Taipei aux élections locales taïwanaises ; Zelensky demande à Washington de faire pression sur Poutine. Wall Street a terminé vendredi sa demi-séance en hausse de 1,60 % (S&P 500, 7 297,49). Chaque article cite ses sources et sa date, et chaque bloc de prix indique sa propre source et son heure. Les chiffres diffèrent légèrement selon les sources. Ceci n’est pas un conseil financier.",
'footer_it':"In primo piano, sabato 28 nov: gli Usa hanno messo fuori uso un’altra nave al blocco dell’Iran e sale la tensione a Hormuz (Brent a 95,44 $, +3,1% sulla settimana; l’OPEC+ si riunisce questo fine settimana); il KMT tiene Taipei alle elezioni locali di Taiwan; Zelensky chiede a Washington più pressione su Putin. Wall Street ha chiuso venerdì la mezza seduta in rialzo dell’1,60% (S&P 500, 7.297,49). Ogni notizia indica fonti e data e ogni blocco di prezzi mostra la propria fonte e ora. Le cifre differiscono leggermente tra le fonti. Non è consulenza finanziaria.",
'footer_pt':"Em destaque, sábado, 28 nov.: os EUA inutilizaram mais um navio no bloqueio ao Irão e a tensão sobe em Ormuz (Brent a 95,44 $, +3,1% na semana; a OPEP+ reúne-se este fim de semana); o KMT manteve Taipé nas eleições locais de Taiwan; Zelensky pediu a Washington mais pressão sobre Putin. Wall Street fechou na sexta-feira a meia sessão em alta de 1,60% (S&P 500, 7.297,49). Cada notícia indica as suas fontes e data, e cada bloco de preços mostra a sua própria fonte e hora. Os valores diferem ligeiramente entre fontes. Não é aconselhamento financeiro.",
'footer_zh':"11月28日（周六）要闻：美国在对伊朗的封锁中再迫停一艘船只，霍尔木兹海峡局势紧张（布伦特原油95.44美元，本周上涨3.1%，欧佩克+本周末开会）；国民党在台湾地方选举中守住台北；泽连斯基呼吁美国对普京施压。华尔街周五半日交易收涨1.60%（标普500指数7,297.49点）。每条新闻均注明来源和日期，每个价格板块均显示自己的来源和时间。各来源数据略有差异。不构成投资建议。",
'footer_ko':"11월 28일(토) 주요 뉴스: 미국이 이란 봉쇄를 뚫으려던 선박을 또 무력화하며 호르무즈 긴장이 고조됐습니다(브렌트유 95.44달러, 주간 +3.1%, OPEC+ 이번 주말 회의). 국민당이 대만 지방선거에서 타이베이를 지켰고, 젤렌스키는 미국에 푸틴 압박을 촉구했습니다. 월가는 금요일 반일장을 1.60% 상승으로 마감했습니다(S&P 500, 7,297.49). 각 기사에는 출처와 날짜가, 각 가격 블록에는 자체 출처와 시각이 표시됩니다. 출처마다 수치가 조금씩 다릅니다. 투자 조언이 아닙니다."}
base.update(F)

# ---- video: the version with the QR and the new logo on the phone
for v in base.get('videos',[]):
    if str(v.get('url','')).endswith('breaking-news-v2.mp4'): v['url']='assets/breaking-news-v3.mp4'
# ---- TikTok profile in the social links
soc=base.setdefault('site',{}).setdefault('socials',[])
if not any('tiktok.com' in str(x.get('url','')) for x in soc): soc.append({'label':'TikTok','url':'https://www.tiktok.com/@wallblock.wallie'})
if not any(str(x.get('label','')).strip().lower()=='x' for x in soc): soc.append({'label':'X','url':''})
for x in soc:
    if str(x.get('label','')).strip().lower()=='x' and not str(x.get('url','')).strip(): x['url']='https://x.com/castellotperez'  # handle given by the owner on 28 Nov ("@castellot perez"); he can change it in Site info
# ---- public contact email of the site, given by the owner (30 Nov); he can change it in Site info -> Contact
if not str(base['site'].get('contact','')).strip(): base['site']['contact']='wallblocknews@gmail.com'
# ---- Telegram: the bot link is off for now (28-30 Nov, owner: it is a bot; a public chat is being opened). Re-add the new chat when he confirms.
soc[:]=[x for x in soc if 'emiwalliebot' not in str(x.get('url',''))]
# ---- Wallie AI is a Premium feature: take it out of Free/Pro and describe it in Premium (all languages)
import re
NEWLINE={'':"Wallie AI: ask questions and get answers on the subject, including how to use WallBlock*",
 '_es':"Wallie IA: hazle preguntas y te responde sobre la materia, incluido cómo usar WallBlock*",
 '_fr':"Wallie IA : posez vos questions et obtenez des réponses sur le sujet, y compris sur l’utilisation de WallBlock*",
 '_it':"Wallie IA: fai domande e ricevi risposte sull’argomento, compreso come usare WallBlock*",
 '_pt':"Wallie IA: faça perguntas e receba respostas sobre o assunto, incluindo como usar a WallBlock*",
 '_zh':"Wallie AI：提问并获得相关主题的解答，包括如何使用 WallBlock*",
 '_ko':"Wallie AI: 질문하면 해당 주제에 맞는 답변을 받을 수 있으며 WallBlock 사용법도 안내합니다*"}
AI=re.compile(r'ask wallie|wallblock chat|wallie ia|wallie ai',re.I)
for pl in base.get('plans',[]):
    for suf,newl in NEWLINE.items():
        k='features'+suf
        if k not in pl: continue
        lines=[l for l in str(pl[k]).split('\n') if l.strip()]
        keep=[l for l in lines if not AI.search(l)]
        if pl.get('name')=='Premium': keep=[newl]+keep
        pl[k]='\n'.join(keep)
P=base.get('pricing',{})
def rows_to_drop(rows): return [i for i,r in enumerate(rows) if 'wallblock chat' in str(r[1]).lower()]
drop=rows_to_drop(P.get('compare',[]))
for key in [k for k in P if k=='compare' or k.startswith('compare_')]:
    P[key]=[r for i,r in enumerate(P[key]) if i not in drop]
for r in P.get('compare',[]):
    if 'ask wallie' in str(r[1]).lower() and len(r)>=5: r[2],r[3],r[4]='no','no','soon'

# ---- data refresh (liquidations + news) of Nov 28 afternoon
import sys
sys.path.insert(0,D+'build')
import importlib, refresh_data
importlib.reload(refresh_data)
refresh_data.apply_liquidity(base)
print('news added:',refresh_data.apply_news(base))
import official_data
importlib.reload(official_data)
print('official items/calendar added:',official_data.apply_official(base))
import fed_data
importlib.reload(fed_data)
print('CME FedWatch block:',fed_data.apply_fedwatch(base))
json.dump(base,open(D+'site/content.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('merged -> site/content.json | plans kept as saved:',[(p['name'],p['price']) for p in base['plans']],'| news:',len(base['news']),'| markets:',len(base['liquidity']['markets']),'| bubbles:',len(base['bubbles']['coins']))
