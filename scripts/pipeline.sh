set -e
cd /home/claude/dedup
python3 dist_trav.py >/dev/null
python3 fix_intermedia.py >/dev/null
python3 remap_clubs.py
python3 cleanchars.py
python3 fix_audit.py
python3 fixnames_manual.py
python3 splitinit.py
python3 fixcrew.py
python3 cleannames.py
APPLY=1 python3 surnfix.py >/dev/null
python3 scan.py >/dev/null

python3 match.py >/dev/null
python3 build_alias.py >/dev/null
cp /home/claude/paladas/data/alias.json /home/claude/ampollados/public/data/alias.json
python3 apply_manual.py
python3 merge2.py
python3 merge3.py
python3 accent_pref.py
python3 merge_dup.py
python3 fixgender.py
python3 audit_fix.py
python3 /home/claude/dedup/club_links.py
cd /home/claude/ampollados && python3 scripts/build_meta.py | tail -1
