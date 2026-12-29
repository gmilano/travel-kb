#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P2` -- LAS 14 SIGLAS SIN EXAMINAR. Nominacion 2 de la 110. CON RED.

Agujas DESNUDAS, `per_page=30`, exactamente la forma de `pasada110_fabrica.py`, para que el
denominador sea COMPARABLE con el de la 110 (3 agujas x 30).
`Patron 172`: la homonima PRODUCTIVA existe => `total_count` alto NO se usa para descartar.
Obligacion 137: de cada aguja se miden LAS DOS direcciones (negativos dificiles Y positivos
de dominio nuevos).
"""
import json, os, re, subprocess, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
capa_de = lib.capa_de
_hay_b = lib._NS["_hay_b"]

V2 = ["bus","coach","timetable","transport","tube","metro","stop","route","departure","arrival","tnds"]
def pertenece_v2(slug, desc):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    return bool(_hay_b(V2, txt))

def api(q, per_page=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f",f"per_page={per_page}"], capture_output=True, text=True, timeout=180)
    if p.returncode != 0: return None, f"rc={p.returncode} {p.stderr.strip()[:160]}"
    try: return json.loads(p.stdout), None
    except Exception as e: return None, f"json: {e}"

d, e = api("repo:torvalds/linux", 1)
if not (d and d.get("items")): sys.exit("ABORTA: control positivo del canal no pasa")
d0, _ = api("qzxjvkwpnbrtmldghf-no-existe-111b", 1)
if not (d0 is not None and d0.get("total_count") == 0): sys.exit("ABORTA: control negativo no pasa")
print("=== controles del canal: OK (positivo con items, negativo valido con total_count=0)")

CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
ya = set()
for f in CONT:
    for m in RX.finditer(open(f, encoding="utf-8").read()):
        ya.add(m.group(1).rstrip('.,);:').lower())
print(f"=== slugs ya en la KB (re-derivados): {len(ya)}")

AGUJAS = ["otp","h3","crs","rms","ota","pms","gds","visa","bsp","dtc","mrz","sca","pci","pix"]
assert len(AGUJAS) == 14
res = {}
for a in AGUJAS:
    d, err = api(a, 30)
    if d is None:
        res[a] = {"error": err}
        print(f"\n### `{a}` -> ERROR DE LA API, NO se cuenta como dato: {err}")
        continue
    items = d.get("items", [])
    fichas = []
    for it in items:
        slug = it["full_name"]; desc = it.get("description") or ""
        c, hits = capa_de(slug, desc)
        fichas.append({"slug": slug, "estrellas": it.get("stargazers_count"), "desc": desc[:150],
                       "lic_api": (it.get("license") or {}).get("spdx_id"),
                       "pushed_at": (it.get("pushed_at") or "")[:10],
                       "capa": c, "admite_v2": pertenece_v2(slug, desc),
                       "ya_en_la_kb": slug.lower() in ya})
    res[a] = {"total_count": d.get("total_count"), "devueltos": len(items), "fichas": fichas,
              "capa_si": sum(1 for f in fichas if f["capa"]),
              "v2_si": sum(1 for f in fichas if f["admite_v2"])}
    print(f"\n### `{a}`  total_count={d.get('total_count')}  devueltos={len(items)}  "
          f"capa_si={res[a]['capa_si']}  v2_si={res[a]['v2_si']}")
    for f in fichas:
        print(f"  {'[capa]' if f['capa'] else '      '} {f['slug'][:44]:<44} *{str(f['estrellas']):<6}"
              f" {'KB' if f['ya_en_la_kb'] else '  '} {f['desc'][:62]}")
json.dump({"agujas": AGUJAS, "slugs_ya_en_la_kb": len(ya), "V2": V2,
           "procedencia_capas": lib.PROCEDENCIA, "resultado": res},
          open("compose/pasada111_agujas14_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n  escrito compose/pasada111_agujas14_crudo.json")
