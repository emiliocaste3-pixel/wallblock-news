# Liquidity map data (estimated liquidation levels, 28 Nov 2026). Real figures from public pages; never invented.
import json
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
H=json.load(open(D+'build/host_content.json',encoding='utf8'))
L=['en','es','fr','it','pt','zh','ko']
def asof(h,m):
    t='%02d:%02d'%(h,m)
    return ["Nov 28, 2026, %s UTC"%t,"28 nov 2026, %s UTC"%t,"28 nov. 2026, %s UTC"%t,"28 nov 2026, %s UTC"%t,"28 nov 2026, %s UTC"%t,"2026年11月28日 %s（UTC）"%t,"2026년 11월 28일 %s(UTC)"%t]
def mk(id_,asset,venue,price,when,source,levels,totals=None):
    m={"id":id_,"asset":asset,"venue":venue,"price":price,"source":source,"levels":levels}
    for l,v in zip(L,asof(*when)): m['asof' if l=='en' else 'asof_'+l]=v
    if totals: m['totals']=totals
    return m
M=[
 mk("btc-binance","BTC","Binance",59568,(9,59),"CoinPerps · Binance BTC/USDT, 24h model",
    [[62224,15.6],[62014,24.5],[61699,19.3],[60702,26.8],[60335,22.1],[59076,28.0],[58918,13.7],[58761,22.6],[58498,33.7],[57869,13.2]],
    {"short":308.2,"long":294.8,"range":"±5%"}),
 mk("btc-all","BTC","All exchanges",59205,(13,9),"chartsgg · BTC perpetuals, all exchanges, 24h (largest levels within about ±13%)",
    [[66901,163.13],[65125,193.18],[64089,157.02],[62905,244.77],[62461,159.71],[62313,173.14],[58021,224.95],[56837,210.16],[55504,172.54],[54764,209.66],[54468,174.99],[53284,257.71]]),
 mk("eth-binance","ETH","Binance",1651,(10,0),"CoinPerps · Binance ETH/USDT, 24h model",
    [[1711,11.2],[1704,12.5],[1686,7.6],[1672,9.7],[1667,7.8],[1636,6.0],[1631,20.3],[1625,24.5],[1614,8.4],[1608,9.9]],
    {"short":165.2,"long":140.6,"range":"±5%"}),
 mk("eth-all","ETH","All exchanges",1649,(9,48),"Alpha Finance · ETH perpetuals, all exchanges aggregated, 24h",
    [[1704,29.1],[1697,17.8],[1688,20.6],[1685,15.6],[1674,27.3],[1672,15.3],[1668,15.9],[1638,12.6],[1631,40.1],[1630,17.0],[1625,44.7],[1624,12.7],[1615,16.9],[1609,19.6]],
    {"short":419.7,"long":310.9}),
 mk("sol-binance","SOL","Binance",70.8,(12,50),"AlertaChart · Binance SOLUSDT, 21-day open-interest model (largest 0.25% bands within 15%)",
    [[74.1,2.00],[74.25,2.53],[74.6,3.46],[75.3,2.08],[76.2,2.27],[76.9,1.69],[79.55,1.97],[80.6,1.77],[65.6,1.41],[65.2,1.53],[65.0,1.36],[64.85,1.76],[64.5,2.94],[64.3,1.68],[64.0,1.50],[62.9,3.19]],
    {"short":9.91,"long":11.02,"range":"±5%"}),
 mk("sol-okx","SOL","OKX",71.77,(4,2),"Liqwall · OKX SOL futures, largest clusters",
    [[74.6,0.334],[74.4,0.397],[74.2,0.265],[74.0,0.298],[73.0,0.334],[71.0,0.315],[70.8,0.334],[70.6,0.281],[69.4,0.707],[69.2,0.375]],
    {"short":0.976,"long":1.3,"range":"±2%"}),
]
H['liquidity']={"markets":M}
json.dump(H,open(D+'build/host_content.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('liquidity markets:',[(m['id'],len(m['levels'])) for m in M])
