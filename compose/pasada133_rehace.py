#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 — RECONSTRUYE los veredictos desde los cuerpos YA CACHEADOS.

🔴 Existe por `133-D1`: el instrumento escribia un nombre de fichero FIJO y la
segunda invocacion borro el resultado de la primera. CERO RED: todo sale de
`pasada133_cuerpos/`, que si se conservo. El log de la corrida sirve de control.
"""
import json, os, re, glob, collections, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("L", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

def concede_con(txt, fl):
    v=[n for n,p in L.VERBO_OTORGA if re.search(p,txt,fl)]
    neg=[n for n,p in L.NIEGA if re.search(p,txt,fl)]
    return (bool(v) and not neg), v, neg

por_slug = collections.defaultdict(list)
for ruta in sorted(glob.glob(os.path.join(AQUI, "pasada133_cuerpos", "*"))):
    nom = os.path.basename(ruta)
    cuerpo_slug, rama, fichero = nom.split("__", 2)
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    fam, via = L.familia(txt)
    okS, vS, nS = concede_con(txt, re.M | re.S)
    okM, _,  _  = concede_con(txt, re.M)
    por_slug[cuerpo_slug].append({"rama":rama,"fichero":fichero,"familia":fam,"via":via,
        "bytes":len(txt.encode()),"CONCEDE_conS":okS,"CONCEDE_sinS":okM,
        "DELTA_reS":okS and not okM,"verbos_conS":vS,"niega_conS":nS})

out={}
for k,es in por_slug.items():
    conc=[e for e in es if e["CONCEDE_conS"]]
    out[k]={"encontrados":es,
        "veredicto":("CONCEDE:"+",".join(sorted({str(e["familia"]) for e in conc}))) if conc else "SIN_CONCESION_LOCALIZABLE",
        "ATRIBUIBLE_A_reS":any(e["DELTA_reS"] for e in es)}
json.dump(out, open(os.path.join(AQUI,"pasada133_concesiones_reconstruido.json"),"w",
          encoding="utf-8"), indent=1, ensure_ascii=False)
rec=[k for k,v in out.items() if v["veredicto"].startswith("CONCEDE")]
res=[k for k,v in out.items() if v["ATRIBUIBLE_A_reS"]]
print(f"slugs con ALGUN cuerpo traido: {len(out)}")
print(f"  CONCEDE: {len(rec)}")
print(f"  atribuibles a re.S: {len(res)} -> {sorted(res)}")
