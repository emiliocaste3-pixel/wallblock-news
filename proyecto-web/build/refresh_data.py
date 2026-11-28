# Data refresh of Sat Nov 28, 2026 (afternoon): liquidation maps + news. Imported by merge_user.py (idempotent).
# Every figure comes from the sources named in each item; nothing is estimated by me.
L7=['en','es','fr','it','pt','zh','ko']
def asof(hhmm):
    return ["Nov 28, 2026, %s UTC"%hhmm,"28 nov 2026, %s UTC"%hhmm,"28 nov. 2026, %s UTC"%hhmm,"28 nov 2026, %s UTC"%hhmm,"28 nov 2026, %s UTC"%hhmm,"2026年11月28日 %s（UTC）"%hhmm,"2026년 11월 28일 %s(UTC)"%hhmm]

LQ=[
 dict(asset="BTC",venue="Binance",price=59276,hhmm="14:58",source="AlertaChart · Binance BTCUSDT, 21-day open-interest model (largest 0.25% bands within 15%)",
  levels=[[64833,25.27],[64981,47.61],[65426,26.13],[65722,43.13],[66315,31.76],[66463,27.58],[66908,29.05],[67204,32.08],
          [57127,32.71],[56831,22.68],[56683,16.55],[56535,18.54],[56090,20.29],[55497,23.36],[54312,15.58],[53571,15.17]],
  totals={"short":67.03,"long":188.26,"range":"±5%"}),
 dict(asset="BTC",venue="All exchanges",price=59411,hhmm="14:39",source="chartsgg · BTC perpetuals, all exchanges (largest levels within about ±13%)",
  levels=[[66986,154.00],[66540,175.93],[65055,231.77],[62975,174.76],[62827,178.80],[62233,154.37],
          [58074,194.13],[56737,152.97],[55252,173.85],[54806,171.41],[54658,157.00],[53915,170.13]],totals=None),
 dict(asset="ETH",venue="Binance",price=1644,hhmm="13:20",source="AlertaChart · Binance ETHUSDT, 21-day open-interest model (largest 0.25% bands within 15%)",
  levels=[[1786,12.34],[1848,17.85],[1852,10.72],[1856,11.59],[1868,28.05],[1872,25.00],[1881,13.20],[1889,21.89],
          [1614,9.35],[1605,12.79],[1601,8.47],[1597,14.50],[1589,6.71],[1572,7.36],[1560,12.79],[1515,7.11]],
  totals={"short":30.20,"long":110.57,"range":"±5%"}),
]
def apply_liquidity(base):
    mk=base.setdefault('liquidity',{}).setdefault('markets',[])
    # blank placeholders created by the "Add market" button and never filled in
    mk[:]=[m for m in mk if (m.get('levels') or m.get('price'))]
    for u in LQ:
        tgt=None
        for m in mk:
            if m.get('asset')==u['asset'] and m.get('venue')==u['venue']: tgt=m; break
        if tgt is None:
            tgt={"id":(u['asset']+'-'+u['venue']).lower().replace(' ','-')}; mk.append(tgt)
        tgt.update(asset=u['asset'],venue=u['venue'],price=u['price'],source=u['source'],levels=u['levels'])
        for l,v in zip(L7,asof(u['hhmm'])): tgt['asof' if l=='en' else 'asof_'+l]=v
        if u['totals']: tgt['totals']=u['totals']
        else: tgt.pop('totals',None)

def item(cat,meta,title,text,title_es,text_es):
    return {"cat":cat,"meta":meta,"title":title,"text":text,"title_es":title_es,"text_es":text_es}
NEWS=[
 item("US Politics","Nov 27–28, 2026 · Xinhua, CBS News, Al Jazeera, Khaleej Times",
  "Kuwait holds Iran responsible for a drone attack that killed two Italians",
  "Kuwait summoned Iran’s ambassador and called Tehran fully responsible for Thursday’s drone attack that killed two Italian technicians. Italy’s foreign minister said Kuwaiti investigators confirmed the drone was Iranian-made; Iran denies launching it and calls the incident a false flag.",
  "Kuwait responsabiliza a Irán de un ataque con dron que mató a dos italianos",
  "Kuwait convocó al embajador de Irán y responsabilizó a Teherán del ataque con dron del jueves que mató a dos técnicos italianos. El ministro de Exteriores italiano dijo que los investigadores kuwaitíes confirmaron que el dron era de fabricación iraní; Irán niega haberlo lanzado y lo califica de operación de falsa bandera."),
 item("US Politics","Nov 28, 2026 · Xinhua, Al Jazeera via The Indian Express",
  "Russia says it downed 1,246 Ukrainian drones as Kyiv offers a Black Sea ceasefire",
  "Russia’s defence ministry said it shot down 1,246 Ukrainian drones overnight; Moscow’s mayor said 123 were downed on the approach to the capital. Ukraine’s foreign minister said Kyiv has sent partners proposals for a Black Sea ceasefire to restore shipping and farm exports and awaits Russia’s reply.",
  "Rusia dice que derribó 1.246 drones ucranianos y Kiev ofrece un alto el fuego en el mar Negro",
  "El Ministerio de Defensa ruso dijo que derribó 1.246 drones ucranianos durante la noche; el alcalde de Moscú indicó que 123 cayeron en la aproximación a la capital. El ministro de Exteriores ucraniano dijo que Kiev envió a sus socios propuestas de alto el fuego en el mar Negro para restablecer la navegación y las exportaciones agrícolas y espera la respuesta de Rusia."),
 item("Macro","Nov 27–28, 2026 · Tickerline, One Turn",
  "EU leaders fail to agree the 2028–2034 budget and a €45 billion Ukraine loan",
  "EU leaders ended their summit without agreeing the bloc’s 2028–2034 budget or a €45 billion loan to cover Ukraine’s 2027 needs; Slovakia, Hungary and the Czech Republic did not back the loan. Leaders meet again in mid-December.",
  "Los líderes de la UE no logran acordar el presupuesto 2028-2034 ni un préstamo de 45.000 M€ para Ucrania",
  "Los líderes de la UE cerraron su cumbre sin acordar el presupuesto de 2028-2034 ni un préstamo de 45.000 millones de euros para cubrir las necesidades de Ucrania en 2027; Eslovaquia, Hungría y Chequia no lo respaldaron. Volverán a reunirse a mediados de diciembre."),
 item("Commodities","Nov 28, 2026 · The Indian Express (Al Jazeera), MarketWatch",
  "Saudi Arabia and the Houthis trade strikes while Brent holds near $95",
  "Saudi air defences destroyed a Houthi cruise missile fired at Riyadh and a ballistic missile aimed at the south, while the Houthis say Saudi strikes hit Sanaa. An overnight strike on Aramco’s Jazan refinery killed a worker; Brent settled at $95.44 on Friday.",
  "Arabia Saudí y los hutíes intercambian ataques mientras el Brent se mantiene cerca de 95 $",
  "Las defensas saudíes destruyeron un misil de crucero hutí lanzado contra Riad y un misil balístico dirigido al sur, mientras los hutíes dicen que ataques saudíes alcanzaron Saná. Un ataque nocturno contra la refinería de Aramco en Jazán mató a un trabajador; el Brent cerró el viernes en 95,44 $."),
 item("Macro","Nov 28, 2026 · Newsquawk, FXStreet, Market Sunrise",
  "Jobs report and OPEC+ headline the week before the Fed",
  "OPEC+ meets Sunday on 2027 oil quotas. Friday’s jobs report (+90,000 expected, unemployment 4.1%) is the last big data point before the Dec. 9 Fed meeting, where markets price a quarter-point hike at about 99%.",
  "El informe de empleo y la OPEP+ marcan la semana previa al Fed",
  "La OPEP+ se reúne el domingo para fijar las cuotas de petróleo de 2027. El informe de empleo del viernes (+90.000 previstos, paro del 4,1 %) es el último dato clave antes del Fed del 9 de diciembre, donde el mercado descuenta una subida de un cuarto de punto con cerca del 99 %."),
 item("Crypto","Nov 28, 2026 · Investing.com, CoinGlass, Farside",
  "Bitcoin slips below $60,000 as ETF outflows hit a record $5.78 billion in November",
  "Bitcoin traded around $59,100–59,700 on Saturday morning after falling from above $62,000. U.S. spot bitcoin ETFs lost another $389 million on Friday, their eighth straight session of outflows.",
  "Bitcoin cae por debajo de 60.000 $ y las salidas de ETF de noviembre marcan un récord de 5.780 M$",
  "Bitcoin cotizaba entre 59.100 y 59.700 $ el sábado por la mañana tras caer desde más de 62.000 $. Los ETF de bitcoin al contado de EE. UU. perdieron otros 389 M$ el viernes, su octava sesión seguida de salidas."),
 item("US Politics","Nov 26–28, 2026 · AP, Reuters, CNBC",
  "Trump sticks to tariffs as new levies target 14 trading partners",
  "The new round hits China, the EU, Japan, South Korea and Taiwan, among others; none is in effect yet. CNBC reports a 20% headline rate on Chinese goods, rising to 40% if the U.S.–China truce is not extended beyond January.",
  "Trump mantiene los aranceles y los nuevos gravámenes apuntan a 14 socios",
  "La nueva ronda afecta, entre otros, a China, la UE, Japón, Corea del Sur y Taiwán; ninguno está en vigor todavía. Según CNBC, incluye un 20 % general a los productos chinos, que subiría al 40 % si la tregua entre EE. UU. y China no se prorroga más allá de enero."),
 item("Asia","Nov 27, 2026 · CNBC, Bloomberg",
  "China’s industrial profits jump 20.1% in October, led by AI",
  "It is the fastest pace since May, above the 15.5% Bloomberg Economics expected. Gains came from AI-linked electronics and commodities, while consumer-facing industries kept losing money.",
  "Los beneficios industriales de China suben un 20,1 % en octubre, impulsados por la IA",
  "Es el ritmo más rápido desde mayo, por encima del 15,5 % que esperaba Bloomberg Economics. Las ganancias vinieron de la electrónica ligada a la IA y las materias primas, mientras las industrias de consumo siguieron en pérdidas."),
 item("Companies","Nov 27, 2026 · Yahoo Finance, The Motley Fool, CNBC",
  "Chip stocks lead Friday’s rally as Anthropic climbs back above its IPO price",
  "Micron rose about 7.6% to $646.95, SanDisk about 16% and AMD 4.6%. Anthropic (ANT) gained 10.98% to $91.88, back above its $83 IPO price.",
  "Los chips lideran el rebote del viernes y Anthropic vuelve a superar su precio de salida a bolsa",
  "Micron subió cerca de un 7,6 % hasta 646,95 $, SanDisk alrededor de un 16 % y AMD un 4,6 %. Anthropic (ANT) ganó un 10,98 % hasta 91,88 $, de nuevo por encima de su precio de salida de 83 $."),
]
def apply_news(base):
    news=base.setdefault('news',[])
    # drop blank placeholders created by the "Add a story" button
    news[:]=[n for n in news if (n.get('text') or n.get('body') or (n.get('title') or '').strip() not in ('','New story'))]
    have={n.get('title') for n in news}
    new=[x for x in NEWS if x['title'] not in have]
    news[:0]=new
    return len(new)
