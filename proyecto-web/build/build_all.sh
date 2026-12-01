#!/bin/bash
# Full pipeline: data, then page patches, then syntax check, then copy to site/
set -e
cd "$(dirname "$0")/.."
python3 -I build/make_host_data.py >/dev/null
python3 -I build/lq_data.py >/dev/null
python3 -I build/add_geo.py >/dev/null
python3 -I build/fix_plans.py >/dev/null
python3 -I build/patch_host.py >/dev/null
python3 -I build/patch_lq.py >/dev/null
python3 -I build/patch_vid.py >/dev/null
python3 -I build/patch_sub.py >/dev/null
python3 -I build/patch_art.py >/dev/null
python3 -I build/patch_top.py >/dev/null
python3 -I build/patch_wallie.py >/dev/null
python3 -I build/patch_brand.py >/dev/null
python3 -I build/patch_theme.py >/dev/null
python3 -I build/patch_feed.py >/dev/null
python3 -I build/patch_social.py >/dev/null
python3 -I build/patch_zoom.py >/dev/null
python3 -I build/patch_tags.py >/dev/null
python3 -I build/patch_official.py >/dev/null
python3 -I build/patch_icons.py >/dev/null
python3 -I build/patch_photos.py >/dev/null
python3 -I build/patch_lq2.py >/dev/null
python3 -I build/patch_hero.py >/dev/null
python3 -I build/patch_polish.py >/dev/null
python3 -I build/patch_fed.py >/dev/null
python3 -I build/patch_contact.py >/dev/null
python3 -I build/brand_assets.py >/dev/null
python3 -I - <<'PY'
import re
s=open('build/host_index_final.html',encoding='utf8').read()
for i,x in enumerate(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)): open('build/_c%d.js'%i,'w').write(x)
PY
for f in build/_c*.js; do node --check "$f"; done
rm -f build/_c*.js
cp build/host_index_final.html site/index.html
cp build/host_content.json site/content.json
echo "BUILD OK"
