set -e
cd /home/claude/dedup
python3 dist_trav.py >/dev/null
python3 fix_intermedia.py >/dev/null
python3 cleannames.py
APPLY=1 python3 surnfix.py >/dev/null
python3 scan.py >/dev/null

python3 match.py >/dev/null
python3 build_alias.py >/dev/null
cp /home/claude/paladas/data/alias.json /home/claude/ampollados/public/data/alias.json
python3 apply_manual.py
python3 merge2.py
python3 merge3.py
cd /home/claude/ampollados && python3 scripts/build_meta.py | tail -1
