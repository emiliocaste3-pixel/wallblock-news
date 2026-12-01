#!/bin/bash
# One command for a round: pack -> site content -> rebuild -> tests. It never publishes (publishing is a separate, approved step).
# 1) Before: read the LIVE content.json (the owner edits it) and copy it over build/user_content_v181.json.
# 2) bash build/ronda.sh agentes/rondas/ronda-AAAA-MM-DD.json
# 3) If it says READY: publish index.html + content.json (+ changed files) to the same artifact link.
set -e
cd "$(dirname "$0")/.."
PACK="$1"; [ -n "$PACK" ] || { echo "usage: bash build/ronda.sh <pack.json>"; exit 1; }
python3 -I build/apply_round.py "$PACK"
bash build/build_all.sh | tail -1
python3 -I build/merge_user.py | tail -1 | cut -c1-110
if ! curl -s -o /dev/null http://localhost:8767/index.html; then (nohup python3 -m http.server 8767 --directory site >/dev/null 2>&1 &); sleep 1; fi
fail=0
for t in test_host_all visitor_audit fed_test; do
  out=$(timeout 170 node build/$t.js 2>&1) || true
  if echo "$out" | grep -qiE 'pageerror|ERRORS (viewer|owner): \[|errors \[[^]]'; then echo "FAIL: $t"; echo "$out" | grep -iE 'pageerror|ERRORS|errors' | head -3; fail=1; else echo "ok: $t"; fi
done
[ $fail = 0 ] && echo "READY: site/index.html + site/content.json built and tested. Publish them to the same link." || echo "NOT READY: fix the failures above."
