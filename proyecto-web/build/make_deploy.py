# Prepares the folder to upload to a normal web host (Netlify, Cloudflare Pages...):
#   python3 -I build/make_deploy.py https://wallblock-news.netlify.app
# It copies site/ to deploy/ and adds what a real website needs: canonical address, share-preview card (og:image),
# structured data, robots.txt, sitemap.xml, security and cache headers (_headers) and a 404 page.
# deploy/ is not kept in Git; it is rebuilt from site/ each time.
import sys,os,shutil,json,datetime,html
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
if len(sys.argv)<2 or not sys.argv[1].startswith('https://'):
    sys.exit('Usage: python3 -I build/make_deploy.py https://your-address (with https://)')
base=sys.argv[1].rstrip('/')
src=D+'site/'; out=D+'deploy/'
if os.path.isdir(out): shutil.rmtree(out)
shutil.copytree(src,out)
c=json.load(open(src+'content.json',encoding='utf8'))
same=[x['url'] for x in (c.get('site',{}).get('socials') or []) if str(x.get('url','')).startswith('https://')]
title='WallBlock News · Wall Street, Asia & Crypto'
desc='Free daily market news on Wall Street, Asia, crypto, ETFs and commodities, with Wallie, Bullish and Bearish. Not financial advice.'
ld={"@context":"https://schema.org","@type":"NewsMediaOrganization","name":"WallBlock News","url":base+"/","logo":base+"/assets/logo-wallblock.png","description":desc,"sameAs":same}
head_add=('<link rel="canonical" href="%s/">\n<meta property="og:url" content="%s/">\n<meta property="og:image" content="%s/og-image.jpg">\n'
 '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="WallBlock News with Wallie, Bullish and Bearish">\n'
 '<meta name="twitter:image" content="%s/og-image.jpg">\n<script type="application/ld+json">%s</script>\n')%(base,base,base,base,json.dumps(ld,ensure_ascii=False))
p=out+'index.html'; t=open(p,encoding='utf8').read()
a='<meta property="og:site_name" content="WallBlock News">'
assert t.count(a)==1 and t.count('<meta name="twitter:card" content="summary">')==1
t=t.replace(a,a+'\n'+head_add).replace('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image">')
open(p,'w',encoding='utf8').write(t)
# preview pages (checkout, sign-up) stay out of search engines until they are real
for f in ['pago.html','registro.html']:
    q=out+f; s=open(q,encoding='utf8').read()
    if 'name="robots"' not in s:
        s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex">',1) if '<meta charset="utf-8">' in s else s.replace('<head>','<head>\n<meta name="robots" content="noindex">',1)
        open(q,'w',encoding='utf8').write(s)
today=datetime.date.today().isoformat()
open(out+'robots.txt','w').write('User-agent: *\nAllow: /\nDisallow: /pago.html\nDisallow: /registro.html\n\nSitemap: %s/sitemap.xml\n'%base)
open(out+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>%s/</loc><lastmod>%s</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>\n</urlset>\n'%(base,today))
open(out+'_headers','w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), geolocation=(), microphone=(self)
/
  Cache-Control: no-cache
/index.html
  Cache-Control: no-cache
/content.json
  Cache-Control: no-cache
/sw.js
  Cache-Control: no-cache
/assets/*
  Cache-Control: public, max-age=604800
/img/*
  Cache-Control: public, max-age=604800
''')
open(out+'404.html','w',encoding='utf8').write('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found · WallBlock News</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#030605;color:#eafff1;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;text-align:center;padding:24px}
img{width:92px;height:92px;border-radius:50%}h1{font-size:2rem;margin:18px 0 6px}p{color:#8db39d;margin:0 0 22px}a{display:inline-block;background:#39ff14;color:#021004;font-weight:800;text-decoration:none;border-radius:999px;padding:12px 26px}</style></head>
<body><main><img src="/assets/logo-wallblock.png" alt="WallBlock News" width="92" height="92"><h1>Page not found</h1><p>The page you were looking for is not here.<br>La página que buscas no está aquí.</p><a href="/">WallBlock News</a></main></body></html>
''')
print('deploy folder ready:',out,'| address:',base,'| files:',sum(len(f) for _,_,f in os.walk(out)))
