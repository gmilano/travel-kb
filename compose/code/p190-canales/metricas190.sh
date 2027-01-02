#!/usr/bin/env bash
# pasada 190 -- estrellas y pushed_at. `gh api repos/{slug}` es HTTP 403 aqui (22.a pasada):
# se usa search/repositories, que SI responde. 188-D4: se comprueba la FORMA del json
# antes de leerlo, porque un objeto de error no es un objeto vacio (189-D8).
set -u
s="$1"
j=$(gh api -X GET search/repositories -f q="repo:$s" 2>/dev/null)
tc=$(printf '%s' "$j" | python3 -I -c 'import sys,json
try:
    d=json.load(sys.stdin)
    print(d.get("total_count","SIN-CAMPO") if isinstance(d,dict) else "NO-ES-OBJETO")
except Exception: print("JSON-ROTO")' 2>/dev/null)
if [ "$tc" != "1" ]; then printf '%s\tSIN-ITEMS\t-\t-\t%s\n' "$s" "$tc"; exit 0; fi
printf '%s\t' "$s"
printf '%s' "$j" | python3 -I -c 'import sys,json
d=json.load(sys.stdin)["items"][0]
lic=(d.get("license") or {}).get("spdx_id","-")
print("%s\t%s\t%s\t%s"%(d["full_name"],d["stargazers_count"],d["pushed_at"][:10],lic))'
