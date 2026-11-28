# Official section, first fill (Sat Nov 28, 2026): items from Codex's report, checked against the primary documents.
# Imported by merge_user.py; idempotent (matches by title). Items go at the END of the news list so they do not take the
# front-page rows; they show in the Official tab and strip. Field `url` = the primary document; `org` = institution badge.
def it(org,cat,meta,t,x,tes,xes,url):
    return {"cat":cat,"org":org,"meta":meta,"title":t,"text":x,"title_es":tes,"text_es":xes,"url":url}
OFFICIAL=[
 it("FOMC","Macro","Nov 18, 2026 · Federal Reserve",
  "FOMC minutes: almost all officials see further rate hikes as likely appropriate",
  "Minutes of the Oct. 27–28 meeting, where the FOMC held rates at 3.75%–4.00% in a 10–2 vote, show most participants backed holding, some preferred a quarter-point hike and almost all judged further increases would likely be appropriate.",
  "Actas del FOMC: casi todos los miembros ven apropiadas nuevas subidas de tipos",
  "Las actas de la reunión del 27 y 28 de octubre, en la que el FOMC mantuvo los tipos en el 3,75 %–4,00 % con votación 10-2, muestran que la mayoría respaldó mantenerlos, algunos preferían subir 25 puntos básicos y casi todos consideran probable que nuevas subidas sean apropiadas.",
  "https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm"),
 it("FOMC","Macro","Nov 28, 2026 · Federal Reserve, Reuters",
  "Fed enters communications blackout ahead of the Dec. 8–9 FOMC meeting",
  "The blackout runs from 12:00 a.m. ET Nov. 28 to 11:59 p.m. ET Dec. 10, so officials stop commenting on policy. The FOMC meets Dec. 8–9 with new projections; Reuters says a quarter-point hike is expected.",
  "La Fed entra en periodo de silencio antes de la reunión del FOMC del 8 y 9 de diciembre",
  "El silencio va de las 00:00 ET del 28 de noviembre a las 23:59 ET del 10 de diciembre, y los miembros dejan de comentar la política monetaria. El FOMC se reúne el 8 y 9 de diciembre con nuevas proyecciones; Reuters indica que se espera una subida de 25 puntos básicos.",
  "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
 it("FED","Macro","Nov 25, 2026 · Federal Reserve, Reuters",
  "Beige Book: eight of 12 Fed districts report slight-to-moderate growth, four no change",
  "The Fed's November Beige Book (data through Nov. 16) shows eight of 12 districts with slight to moderate growth and four with no change. Prices rose moderately, with input costs outpacing selling prices; wages rose moderately and consumer spending was little changed.",
  "Libro Beige: ocho de los 12 distritos de la Fed crecen de forma leve a moderada y cuatro sin cambios",
  "El Libro Beige de noviembre de la Fed (datos hasta el 16 de noviembre) recoge crecimiento entre leve y moderado en ocho de los 12 distritos y sin cambios en cuatro. Los precios subieron moderadamente, con costes de insumos por encima de los precios de venta; los salarios subieron de forma moderada y el gasto del consumidor apenas varió.",
  "https://www.federalreserve.gov/monetarypolicy/beigebook202611-summary.htm"),
 it("FED","Macro","Nov 24, 2026 · Federal Reserve Board",
  "Fed Board keeps primary credit rate at 4% as eight Reserve Banks sought 4.25%",
  "Minutes of the Board's Oct. 19 and Oct. 28 meetings show no sentiment for changing the 4% primary credit rate, though directors of five Reserve Banks (Oct. 19) and eight (Oct. 28) voted for 4.25%. Interest on reserve balances stayed at 3.90%.",
  "La Fed mantiene la tasa de crédito primario en el 4 % mientras ocho bancos regionales pedían el 4,25 %",
  "Las actas de las reuniones de la Junta del 19 y el 28 de octubre muestran que no hubo intención de cambiar la tasa de crédito primario (4 %), aunque los directores de cinco bancos regionales (19 de octubre) y de ocho (28 de octubre) votaron por el 4,25 %. El interés sobre las reservas siguió en el 3,90 %.",
  "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261124a.htm"),
 it("CFTC","Crypto","Nov 23, 2026 · CFTC, CoinDesk",
  "CFTC staff: bitcoin, ether and stablecoins can count toward exchange and clearinghouse resources",
  "A staff advisory (Letter 26-31, not a rule) says SEFs, DCMs and DCOs may count bitcoin, ether and payment stablecoins toward 12-month operating-cost resources after haircuts of at least 20% (bitcoin, ether) or 2% (stablecoins). They do not count as cash for liquidity requirements.",
  "Personal de la CFTC: bitcoin, ether y stablecoins pueden computar como recursos financieros de mercados y cámaras",
  "Un aviso del personal (Carta 26-31, no es una norma) indica que los SEF, DCM y DCO pueden contar bitcoin, ether y stablecoins de pago para sus recursos de 12 meses de costes operativos, con recortes de al menos el 20 % (bitcoin y ether) o el 2 % (stablecoins). No computan como efectivo para los requisitos de liquidez.",
  "https://www.cftc.gov/PressRoom/PressReleases/9331-26"),
 it("SEC","Wall Street","Nov 25, 2026 · SEC",
  "SEC advisory committee to examine tokenized-stock Innovation Exemption on Dec. 3",
  "The SEC's Investor Advisory Committee meets Dec. 3 at 9:30 a.m. ET (virtual) for a panel on the Innovation Exemption for tokenized shares and recommendations on rescinding the trade-through rule. The exemption caps each venue at 0.25% of average daily volume in S&P 500 and Russell 1000 stocks.",
  "El comité asesor de inversores de la SEC examinará el 3 de diciembre la exención de innovación para acciones tokenizadas",
  "El Comité Asesor de Inversores de la SEC se reúne el 3 de diciembre a las 9:30 ET (15:30 en España, virtual) para un panel sobre la exención de innovación para acciones tokenizadas y recomendaciones sobre derogar la regla de trade-through. La exención limita cada plataforma al 0,25 % del volumen medio diario de los valores del S&P 500 y el Russell 1000.",
  "https://www.sec.gov/newsroom/press-releases/2026-118-sec-investor-advisory-committee-host-dec-3-virtual-meeting"),
 it("SEC","Crypto","Nov 24–25, 2026 · U.S. Senate, The Block",
  "Senate Democrats urge SEC to withdraw Regulation Crypto Assets and tokenized-stock exemption",
  "Sens. Warren and Van Hollen asked SEC Chair Atkins in two letters to rescind the proposed Regulation Crypto Assets, which The Block says allows a $5 million startup exemption and up to $75 million in fundraising, and the Sept. 17 tokenized-venue order. The SEC declined to comment.",
  "Demócratas del Senado piden a la SEC retirar la Regulation Crypto Assets y la exención a acciones tokenizadas",
  "Los senadores Warren y Van Hollen pidieron en dos cartas al presidente de la SEC, Atkins, que retire la propuesta Regulation Crypto Assets, que según The Block permite una exención inicial de 5 millones de dólares y captar hasta 75 millones, y la orden del 17 de septiembre sobre plataformas de acciones tokenizadas. La SEC declinó comentar.",
  "https://www.vanhollen.senate.gov/news/press-releases/van-hollen-warren-lead-colleagues-in-calling-on-sec-to-rescind-efforts-to-create-special-treatment-for-crypto-assets-and-tokenized-securities"),
 it("CFTC","Wall Street","Nov 23, 2026 · CFTC, CoinDesk",
  "CFTC adopts final rule replacing event-contract no-action letters with reporting framework",
  "The CFTC approved a final rule setting data-reporting requirements for certain fully collateralized event contracts, previously covered by staff no-action letters since 2017. Compliance starts 60 days after Federal Register publication, with some provisions later.",
  "La CFTC aprueba una norma final que sustituye las cartas de no acción de los contratos de eventos",
  "La CFTC aprobó una norma final sobre el reporte de datos de ciertos contratos de eventos totalmente colateralizados, hasta ahora cubiertos por cartas de no acción del personal desde 2017. El cumplimiento empieza 60 días después de su publicación en el Federal Register, y algunas disposiciones, más tarde.",
  "https://www.cftc.gov/PressRoom/PressReleases/9330-26"),
 it("CFTC","Commodities","Nov 20, 2026 · CFTC",
  "Speculators trimmed COMEX gold longs and added shorts, latest CFTC report shows",
  "In the latest Commitments of Traders (released Nov. 20, positions at Nov. 17), non-commercial traders held 210,051 long and 43,919 short COMEX gold futures contracts, down 16,183 longs and up 7,792 shorts on the week. Open interest was 407,834. The next report is due Nov. 30.",
  "Los especuladores recortaron sus largos en oro de COMEX y sumaron cortos, según el último informe de la CFTC",
  "En el último informe Commitments of Traders (publicado el 20 de noviembre, posiciones al 17 de noviembre), los operadores no comerciales mantenían 210.051 contratos largos y 43.919 cortos de futuros de oro de COMEX, con 16.183 largos menos y 7.792 cortos más que la semana anterior. El interés abierto era de 407.834. El siguiente informe sale el 30 de noviembre.",
  "https://www.cftc.gov/dea/futures/deacmxsf.htm"),
 it("FTC","Companies","Nov 24, 2026 · FTC, AP",
  "FTC: Shein to pay $100 million over shipping, reviews and cotton-origin claims",
  "Under a proposed stipulated order filed in federal court in California, Shein would pay $100 million to the FTC for consumer relief. The FTC alleges missed shipping promises, suppressed negative reviews and unsubstantiated cotton-origin claims; Shein neither admits nor denies. The court has yet to enter the order.",
  "FTC: Shein pagará 100 millones de dólares por plazos de envío, reseñas y origen del algodón",
  "Según una orden pactada propuesta ante un tribunal federal de California, Shein pagaría 100 millones de dólares a la FTC para compensar a los consumidores. La FTC alega incumplimiento de plazos de envío, supresión de reseñas negativas y afirmaciones sin sustento sobre el origen del algodón; Shein no admite ni niega. El tribunal aún no ha dictado la orden.",
  "https://search.ftc.gov/system/files/ftc_gov/pdf/SHEIN-ProposedStipulatedOrder.pdf"),
 it("FTC","Companies","Nov 24–25, 2026 · FTC, Dow Jones",
  "FTC finalizes order limiting Beretta's board influence at Sturm Ruger",
  "The FTC's final order, issued Nov. 24, bars Beretta Holding from nominating anyone to Sturm Ruger's board unless independent, with 15 days' notice to the FTC, for five years. It addresses Clayton Act Section 8 interlocks; Dow Jones says Beretta holds about 25%.",
  "La FTC cierra con una orden final el caso Beretta-Sturm Ruger: solo consejeros independientes",
  "La orden final de la FTC, emitida el 24 de noviembre, prohíbe a Beretta Holding proponer consejeros de Sturm Ruger que no sean independientes, con aviso previo de 15 días a la FTC, durante cinco años. Aborda los cruces de consejeros (Sección 8 de la Ley Clayton); Dow Jones indica que Beretta posee cerca del 25 %.",
  "https://search.ftc.gov/system/files/ftc_gov/pdf/2610091c4842berettarugerfinalorder.pdf"),
]
# calendar: only dates confirmed on the institutions' own pages (Codex, Nov 28)
CAL=[
 ("2026-11-30","3:30 pm ET","CFTC Commitments of Traders report","Weekly report with positions as of Tuesday, Nov. 24; delayed by one business day because of Thanksgiving.","Other","low","Informe Commitments of Traders de la CFTC","Informe semanal con las posiciones del martes 24 de noviembre; se retrasa un día laborable por Acción de Gracias."),
 ("2026-12-03","9:30 ET","SEC Investor Advisory Committee meeting","Virtual meeting with a panel on the tokenized-stock Innovation Exemption and a recommendation on the trade-through rule. Webcast on sec.gov.","Other","medium","Reunión del Comité Asesor de Inversores de la SEC","Reunión virtual con un panel sobre la exención de innovación para acciones tokenizadas y una recomendación sobre la regla de trade-through. Se emite en sec.gov."),
 ("2026-12-15","1:00 pm ET","CFTC roundtable on 24/7 trading","Roundtable at CFTC headquarters from 1:00 to 4:00 p.m. ET, livestreamed.","Other","low","Mesa redonda de la CFTC sobre negociación 24/7","Mesa redonda en la sede de la CFTC de 13:00 a 16:00 ET, con retransmisión en directo."),
]
def apply_official(base):
    news=base.setdefault('news',[])
    have={n.get('title') for n in news}
    new=[x for x in OFFICIAL if x['title'] not in have]
    news.extend(new)
    # keep org/url on items that already exist (idempotent updates)
    byt={x['title']:x for x in OFFICIAL}
    for n in news:
        o=byt.get(n.get('title'))
        if o:
            for k in ('org','url'):
                if not n.get(k): n[k]=o[k]
    cal=base.setdefault('cal',[])
    ck={(c.get('date'),c.get('title')) for c in cal}
    added=0
    for d,t,ti,tx,ty,im,tes,txes in CAL:
        if (d,ti) in ck: continue
        cal.append({"date":d,"time":t,"title":ti,"text":tx,"type":ty,"imp":im,"title_es":tes,"text_es":txes}); added+=1
    return len(new),added
