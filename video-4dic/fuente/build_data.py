import json
B="/tmp/claude-0/s/386421786242/scratchpad/"
c=json.load(open(B+"work-dec3/content.json")); q=json.load(open(B+"mkt/quotes.json"))
G={x['sym']:x for x in q['gf'] if 'error' not in x}
T={x['name']:x for x in c['index']}
S={x['s']:x for x in c['stocks']['coins']}
crypto=[x for x in c['bubbles']['coins'] if not x.get('st') and x['s'] not in ('FIGR_HELOC','XAUT')][:16]
fw=c['fedWatch']['p']
D={
 "time":"16:08",
 "idx":[{"n":n,"pct":T[n]['pct']} for n in ("S&P 500","Nasdaq","Dow Jones","Russell 2000")],
 "stocks":[{"s":x['s'],"w":x['w'],"d1":x['d1']} for x in c['stocks']['coins']],
 "chips":[{"s":k,"n":n,"d1":S[k]['d1']} for k,n in (("NVDA","Nvidia"),("AMD","AMD"),("AVGO","Broadcom"),("MU","Micron"),("MSFT","Microsoft"))],
 "gain":[{"s":k,"n":n,"d1":S[k]['d1']} for k,n in (("META","Meta"),("LLY","Eli Lilly"),("V","Visa"),("MA","Mastercard"),("WMT","Walmart"))],
 "crypto":[{"s":x['s'],"mc":x['mc'],"d1":x['d1']} for x in crypto],
 "btc":G['BTC-USD']['price'],"btcPct":G['BTC-USD']['pct'],
 "up25":fw['up25']['now'],"up50":fw['up50']['now'],
}
json.dump(D,open("vdata.json","w"),ensure_ascii=False,indent=1)
print(D['idx'],D['chips'],D['gain'],D['btc'],D['up25'],D['up50'])
