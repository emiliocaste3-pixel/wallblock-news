import json, copy
SRC='artifact-files/02f04223-3e6b-4782-8f7e-2238366866ac/content.json'
d=json.load(open(SRC,encoding='utf8'))

# ---------- STOCKS: S&P 500 top 100 by weight, close Nov 27 2026 (stockanalysis.com table) ----------
ST="""AAPL|Apple|8.32|358.54|0.83
MSFT|Microsoft|5.82|492.85|0.60
NVDA|Nvidia|5.79|150.49|0.80
AMZN|Amazon|3.97|254.12|3.96
GOOGL|Alphabet Class A|2.57|274.96|0.68
AVGO|Broadcom|2.36|312.34|3.82
META|Meta Platforms|2.21|628.96|3.13
GOOG|Alphabet Class C|2.06|272.44|0.54
TSLA|Tesla|1.79|400.00|5.22
LLY|Eli Lilly|1.77|1392.38|0.01
BRK.B|Berkshire Hathaway|1.72|580.79|0.25
JPM|JPMorgan Chase|1.37|322.96|1.96
V|Visa|1.16|429.56|1.22
MU|Micron|1.16|646.95|7.60
AMD|AMD|1.10|424.54|4.56
JNJ|Johnson & Johnson|1.06|275.51|0.57
XOM|ExxonMobil|1.05|160.18|1.33
WMT|Walmart|0.94|133.13|0.90
MA|Mastercard|0.86|666.96|1.06
ABBV|AbbVie|0.82|291.88|-0.88
COST|Costco|0.77|1097.81|1.01
CVX|Chevron|0.67|212.45|0.71
PG|Procter & Gamble|0.64|172.86|-0.21
PLTR|Palantir|0.63|172.17|5.24
CSCO|Cisco|0.61|97.04|3.01
KO|Coca-Cola|0.60|97.40|-0.19
HD|Home Depot|0.57|362.15|0.25
MRK|Merck|0.55|141.32|0.73
GE|GE Aerospace|0.53|323.94|2.20
BAC|Bank of America|0.51|49.07|1.09
UNH|UnitedHealth|0.50|351.41|1.51
PANW|Palo Alto Networks|0.48|366.76|2.98
PM|Philip Morris|0.47|187.80|1.89
INTC|Intel|0.45|57.40|5.38
RTX|RTX|0.43|198.48|1.17
CAT|Caterpillar|0.41|561.74|3.32
TXN|Texas Instruments|0.41|281.85|4.32
AMGN|Amgen|0.41|474.08|1.03
AMAT|Applied Materials|0.41|322.04|3.49
NFLX|Netflix|0.40|60.93|2.56
TMO|Thermo Fisher|0.40|683.04|-0.36
WFC|Wells Fargo|0.40|82.28|1.66
LIN|Linde|0.39|532.61|1.52
LRCX|Lam Research|0.38|192.69|4.15
GS|Goldman Sachs|0.38|812.87|1.48
IBM|IBM|0.37|248.08|1.89
CRWD|CrowdStrike|0.35|217.20|3.77
DIS|Disney|0.35|127.24|1.31
GILD|Gilead|0.35|177.00|0.15
ORCL|Oracle|0.33|107.13|3.13
MS|Morgan Stanley|0.32|170.88|1.99
MCD|McDonald's|0.32|282.62|-0.31
VZ|Verizon|0.31|47.54|0.55
PEP|PepsiCo|0.31|144.60|0.47
GEV|GE Vernova|0.31|735.31|2.84
C|Citigroup|0.31|115.59|1.99
QCOM|Qualcomm|0.30|179.27|6.29
ABT|Abbott|0.30|108.07|0.06
APH|Amphenol|0.29|75.14|2.82
KLAC|KLA|0.29|140.86|4.96
ANET|Arista Networks|0.29|174.73|6.55
WELL|Welltower|0.29|249.69|1.43
NEE|NextEra Energy|0.28|84.95|0.19
UNP|Union Pacific|0.28|297.89|-0.16
ADI|Analog Devices|0.27|346.00|3.87
BLK|BlackRock|0.27|1166.96|2.20
AXP|American Express|0.27|316.40|1.28
COP|ConocoPhillips|0.26|136.80|1.32
DE|Deere|0.26|654.24|2.06
CRM|Salesforce|0.26|198.21|0.51
PFE|Pfizer|0.26|28.52|0.21
T|AT&T|0.25|23.21|1.04
TJX|TJX|0.25|143.77|-1.59
SCHW|Charles Schwab|0.24|94.06|0.65
ISRG|Intuitive Surgical|0.24|430.18|0.70
ACN|Accenture|0.24|241.84|0.56
DHR|Danaher|0.23|228.89|0.68
SPGI|S&P Global|0.22|461.24|0.11
PGR|Progressive|0.22|239.14|0.18
UBER|Uber|0.22|66.63|0.42
VRTX|Vertex Pharma|0.22|534.57|-5.24
CB|Chubb|0.21|381.02|0.13
LOW|Lowe's|0.21|236.46|0.34
BA|Boeing|0.21|167.24|1.65
MO|Altria|0.20|76.89|0.80
ADP|ADP|0.20|319.43|0.86
ETN|Eaton|0.20|325.92|2.55
MCK|McKesson|0.20|1075.66|-0.15
BMY|Bristol Myers Squibb|0.20|61.12|-0.71
SBUX|Starbucks|0.20|108.80|0.98
LMT|Lockheed Martin|0.20|605.88|1.11
MRVL|Marvell|0.20|140.54|7.34
PLD|Prologis|0.19|126.95|-0.06
MDT|Medtronic|0.19|95.41|-0.68
SYK|Stryker|0.19|334.27|0.41
STX|Seagate|0.18|509.66|7.90
PH|Parker-Hannifin|0.18|912.36|1.61
COF|Capital One|0.18|184.93|1.32
BKNG|Booking|0.18|150.39|0.60
NEM|Newmont|0.18|106.87|5.35"""
old={c['s']:c['n'] for c in d['stocks']['coins']}
stocks=[]
for i,l in enumerate(ST.splitlines()):
    s,n,w,p,ch=l.split('|')
    stocks.append({"r":i+1,"s":s,"n":old.get(s,n),"w":float(w),"p":float(p),"d1":float(ch)})
assert len(stocks)==100, len(stocks)
wavg=sum(c['w']*c['d1'] for c in stocks)/sum(c['w'] for c in stocks)
print('stocks',len(stocks),'weighted avg chg %.2f%% (S&P 500 close in metals snapshot: +1.6%%)'%wavg, 'weights sum %.1f'%sum(c['w'] for c in stocks))
ups=sum(1 for c in stocks if c['d1']>0); print('up',ups,'down',100-ups)

# ---------- CRYPTO: CoinLore top 140, Nov 28 2026 12:18 UTC ----------
CR="""BTC|Bitcoin|59278.65|1183845156420.80|0.04|-1.17|0.46
ETH|Ethereum|1649.73|201884544217.12|0.14|-0.79|1.54
USDT|Tether|1.0|183324296888.24|-0.01|0.22|0.01
BNB|BNB|549.69|76510016326.79|0.07|-0.89|1.62
USDC|USD Coin|1.0|73992175512.02|-0.04|-0.06|-0.19
XRP|XRP|0.940411|56215182078.42|0.29|-0.88|3.23
SOL|Solana|70.93|38527557309.15|0.24|-0.91|3.05
TRX|TRON|0.300130|28412166016.92|-0.17|-0.07|-0.68
HYPE|Hyperliquid|62.75|20954215913.79|0.46|-2.04|3.06
USDE|Ethena USDe|1.0|14081991710.11|0.00|-0.04|-0.04
ZEC|Zcash|721.01|11699334101.14|-0.44|-3.38|-4.81
DOGE|Dogecoin|0.056736|9540784488.41|0.04|-0.99|4.50
XMR|Monero|436.74|8056436716.23|1.34|4.18|-4.06
LINK|Chainlink|9.16|6211407859.62|0.10|-0.63|7.24
DAI|Dai|0.999699|5363769668.24|0.04|0.04|-0.06
ADA|Cardano|0.146369|5240091650.75|0.42|-0.60|2.36
BCH|Bitcoin Cash|206.20|4118990207.97|-0.04|-1.12|6.27
XLM|Stellar|0.123693|4006512450.03|-0.01|-1.52|-2.95
NEAR|NEAR Protocol|2.99|3739588658.99|0.17|-1.33|5.43
UNI|Uniswap|4.72|2973552744.60|0.54|-0.05|5.43
AVAX|Avalanche|6.50|2745024937.66|0.16|-1.29|-0.03
TON|Toncoin|0.976020|2483777612.83|-0.08|-12.29|-0.31
SUI|Sui|0.664078|2369983156.74|0.19|-0.69|2.20
HBAR|Hedera|0.053037|2248411536.65|0.07|-0.50|2.88
SHIB|Shiba Inu|@589245888455640|2131236835.54|-0.02|-0.96|1.04
TAO|Bittensor|183.25|1818801188.68|0.09|-1.80|1.56
OKB|OKB|82.42|1730866097.55|0.22|-1.27|4.80
QNT|Quant|141.43|1707401308.03|0.07|-2.81|2.41
BFUSD|BFUSD|0.999100|1658506099.91|0.00|-0.03|0.06
JST|JUST|0.147160|1456882252.94|-0.05|0.07|2.61
PEPE|Pepe|@420689899653540|1446596264.59|0.10|-1.78|-0.68
AAVE|Aave|93.32|1417941699.90|-0.26|-0.56|-4.60
PYUSD|PayPal USD|0.999948|1391512581.95|0.02|-0.02|-0.07
XAUT|Tether Gold|3650.22|1370921611.86|-0.01|-0.12|3.51
MNT|Mantle|0.370292|1204540238.99|0.29|1.09|-1.45
FDUSD|First Digital USD|0.995839|1144607799.25|0.02|-0.03|-0.08
PAXG|PAX Gold|3649.34|1060419080.83|-0.01|-0.10|3.19
BGB|Bitget Token|1.51|1051206382.86|0.07|-0.65|-3.40
ICP|Internet Computer|1.93|1040611934.30|0.14|-3.33|-4.08
VVV|Venice Token|27.20|996815016.18|0.90|3.36|31.32
DOT|Polkadot|0.649067|988052806.41|0.06|-1.56|-2.10
ONDO|Ondo|0.282323|891887565.40|0.56|-1.24|0.54
ETC|Ethereum Classic|5.78|887597145.53|0.16|-1.61|5.50
ASTER|Aster|0.493973|838617719.57|0.19|-1.98|-1.24
RLUSD|Ripple USD|1.0|730534781.66|0.00|-0.02|-0.14
ENA|Ethena|0.101400|698549834.12|0.61|-1.29|2.41
RENDER|Render|1.34|696339847.66|0.67|-2.80|5.63
KAS|Kaspa|0.025993|694647245.98|-0.16|-2.33|0.03
ALGO|Algorand|0.078788|691860076.98|0.07|-1.54|7.31
USDG|Global Dollar|1.0|675720886.75|0.00|0.00|-0.08
ARB|Arbitrum|0.112418|607467147.01|0.57|-0.31|-0.95
INJ|Injective|6.19|605025769.82|0.02|-0.83|-2.33
ATOM|Cosmos|1.20|565488300.27|0.04|-0.57|-1.58
MORPHO|Morpho|1.61|544347421.66|0.32|-1.36|4.87
CAKE|PancakeSwap|1.55|535266800.91|0.17|-0.95|4.18
STABLE|Stable|0.024220|535066984.25|1.13|-0.19|7.95
KCS|KuCoin Token|5.90|523256452.87|0.45|-1.35|3.49
USDD|USDD|0.999216|522167542.19|0.00|0.02|0.16
TUSD|TrueUSD|0.999744|494388627.31|0.00|-0.01|0.36
WLD|Worldcoin|0.239240|490026352.55|0.63|-1.74|4.32
WLFI|World Liberty Financial|0.019661|483917433.25|2.63|-26.34|-55.31
STX|Stacks|0.266722|480092782.94|0.77|1.25|8.67
DASH|Dash|35.36|452426129.75|0.16|-0.83|6.72
PI|Pi Network|0.050557|414393709.33|0.54|-1.45|1.24
VET|VeChain|0.004818|414315953.39|-0.10|-2.63|7.66
BDX|Beldex|0.055942|410926977.23|0.90|-4.44|-21.07
NEXO|Nexo|0.611674|395230314.08|0.45|-1.88|-0.81
FLR|Flare|0.005008|371030538.73|0.14|-1.17|4.25
CRO|Cronos|0.039431|365952574.64|0.28|-1.20|-1.81
FIL|Filecoin|0.511040|352718389.35|-0.01|-2.34|-4.36
GHO|GHO|0.999669|352667050.77|-0.01|0.06|0.13
RAY|Raydium|1.29|346800045.70|-0.20|-0.53|0.77
AERO|Aerodrome|0.379768|340597742.39|0.22|-1.41|-4.25
FET|Fetch.ai|0.123693|322214630.29|1.88|-0.66|8.71
XDC|XDC Network|0.025210|308911244.43|0.03|-0.65|-7.75
FRAX|Frax|0.991465|294207200.24|-0.03|-0.10|0.11
BSV|Bitcoin SV|14.12|281236083.22|0.09|-2.08|0.32
PENGU|Pudgy Penguins|0.004344|273080351.30|0.31|-0.99|-0.23
PYTH|Pyth Network|0.046774|268949038.31|0.41|-1.59|-2.92
ZRO|LayerZero|1.08|266733589.88|-0.75|-0.85|-6.07
APT|Aptos|0.377794|265194152.88|0.43|-1.71|2.67
TIA|Celestia|0.331833|261687882.40|-0.14|-2.15|1.26
DRV|Derive|0.352965|260322164.56|0.56|-0.19|45.18
SPX|SPX6900|0.270849|252158230.73|0.61|-0.96|2.23
LUNC|Terra Classic|@5505095430948.90|250742699.93|-0.17|-0.62|3.36
EURC|EURC|1.09|242599963.70|0.00|-0.02|-0.20
XTZ|Tezos|0.226547|239975838.67|0.23|0.43|14.78
CRV|Curve DAO|0.170345|237124790.67|-0.19|-1.71|-5.14
VIRTUAL|Virtuals Protocol|0.358711|235171783.34|0.27|-1.76|-4.74
SEI|Sei|0.038140|233712937.02|0.30|-1.28|8.60
GNO|Gnosis|85.18|224804251.06|-0.29|-1.12|-7.24
ETHFI|ether.fi|0.429233|219996349.76|-0.56|-2.58|-2.94
LDO|Lido DAO|0.235213|210704368.80|0.21|-0.52|-1.81
RUNE|THORChain|0.572117|200981885.75|1.36|0.51|17.56
PENDLE|Pendle|1.16|196215916.09|-0.09|-1.94|-9.11
TEL|Telcoin|0.002083|189572571.10|-0.36|-1.30|49.36
BTSE|BTSE Token|1.16|188250639.56|-0.03|0.51|2.33
NFT|APENFT|1.81e-7|180627142.68|-0.08|0.17|-4.78
IMX|Immutable|0.091548|177598309.70|-0.11|-2.34|1.16
DCR|Decred|10.27|176740199.73|0.30|-1.54|1.26
KAIA|Kaia|0.028190|172653440.54|0.08|-1.41|0.97
GRT|The Graph|0.016274|171007878.86|-0.02|-2.08|2.69
CFX|Conflux|0.033235|170751496.05|0.30|-2.75|9.93
COMP|Compound|17.89|169379253.71|0.12|-0.86|5.95
BONK|Bonk|@77419592329437|162690099.06|-0.16|-1.46|0.34
FLOKI|Floki|@9539091870185.50|153591643.66|0.05|-1.46|0.55
BEAM|Beam|0.003095|153103124.77|-0.17|-1.56|-6.44
TRUMP|Official Trump|0.762424|152484283.51|0.88|-7.65|-11.11
JASMY|JasmyCoin|0.003102|150185928.00|-0.16|-0.29|1.60
ZBCN|Zebec|0.001614|148434145.76|0.16|-1.75|1.14
AR|Arweave|2.21|144921872.37|0.85|-1.23|1.02
WIF|dogwifhat|0.140631|140467418.77|-0.11|0.72|15.52
AKT|Akash Network|0.481124|133866122.42|-0.10|-2.23|-4.29
THETA|Theta Network|0.131685|131685384.62|-0.24|-2.23|3.54
IOTA|IOTA|0.032033|129547376.48|0.36|-2.22|5.04
STRK|Starknet|0.030578|124669043.47|0.25|-1.71|0.22
ENS|ENS|3.37|124618876.05|-0.02|-2.81|-6.24
OP|Optimism|0.068802|122373281.84|0.07|-1.64|-1.69
MANA|Decentraland|0.056301|110897289.74|0.19|-1.68|0.81"""
STABLES={'USDT','USDC','USDE','DAI','BFUSD','PYUSD','FDUSD','RLUSD','USDG','USDD','TUSD','GHO','FRAX','EURC'}
coins=[]
for l in CR.splitlines():
    s,n,p,mc,h1,d1,w1=l.split('|'); mc=float(mc)
    p = mc/float(p[1:]) if p.startswith('@') else float(p)
    h1,d1,w1=float(h1),float(d1),float(w1)
    if s not in STABLES and h1==0 and d1==0 and w1==0: continue
    c={"r":0,"n":n,"s":s,"p":float('%.6g'%p),"mc":round(mc),"h1":h1,"d1":d1,"w1":w1}
    if s in STABLES: c["st"]=1
    coins.append(c)
for i,c in enumerate(coins): c['r']=i+1
nst=[c for c in coins if not c.get('st')]
print('crypto rows',len(coins),'non-stable',len(nst))
print('BTC',coins[0]['p'],coins[0]['d1'],'SHIB',[c['p'] for c in coins if c['s']=='SHIB'],'PEPE',[c['p'] for c in coins if c['s']=='PEPE'],'LUNC',[c['p'] for c in coins if c['s']=='LUNC'])

# ---------- write into content ----------
LANGS=['en','es','fr','it','pt','zh','ko']
def setloc(o,key,vals):
    for l,v in zip(LANGS,vals): o[key if l=='en' else key+'_'+l]=v
d['bubbles']['coins']=coins
setloc(d['bubbles'],'asof',["Nov 28, 2026, 7:18 am ET (13:18 CET)","28 nov 2026, 7:18 am ET (13:18 hora europea)","28 nov. 2026, 7:18 am ET (13:18 CET)","28 nov 2026, 7:18 am ET (13:18 CET)","28 nov 2026, 7:18 am ET (13:18 CET)","2026年11月28日，美东时间上午 7:18（欧洲中部时间 13:18）","2026년 11월 28일, 미 동부 오전 7:18(중앙유럽 13:18)"])
d['bubbles']['source']='CoinLore'
d['stocks']['coins']=stocks
setloc(d['stocks'],'period',["Close · Fri Nov 27 (early close, 1:00 pm ET)","Cierre · vie 27 nov (cierre anticipado, 1:00 pm ET)","Clôture · ven. 27 nov. (séance écourtée, 13h ET)","Chiusura · ven 27 nov (chiusura anticipata, 1:00 pm ET)","Fecho · sex 27 nov (fecho antecipado, 1:00 pm ET)","收盘 · 11月27日周五（提前收市，美东 1:00 pm）","종가 · 11월 27일 금요일(조기 폐장, 오후 1:00 ET)"])
setloc(d['stocks'],'asof',["Nov 27, 2026, close (1:00 pm ET)","27 nov 2026, cierre (1:00 pm ET)","27 nov. 2026, clôture (13h ET)","27 nov 2026, chiusura (1:00 pm ET)","27 nov 2026, fecho (1:00 pm ET)","2026年11月27日，收盘（美东 1:00 pm）","2026년 11월 27일, 종가(오후 1:00 ET)"])
d['stocks']['source']='StockAnalysis'

# ---------- VIDEOS: only Breaking News stays (user decision) ----------
keep=[v for v in d['videos'] if v['url'].endswith('fb00e42a2dad6f964a7d11fee82aab74')]
assert len(keep)==1
print('videos before',len(d['videos']),'after',len(keep), '|', keep[0]['title'])
d['videos']=keep
json.dump(d,open('build/content.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('written', len(json.dumps(d,ensure_ascii=False)))
