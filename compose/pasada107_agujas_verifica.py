#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-M4` -- verificacion de los repos que devolvieron LAS AGUJAS (no las consultas obligadas).
Bar sellado: >= 2 repos NUEVOS que cumplan LAS DOS condiciones -- (i) pasan `pertenece()` y
(ii) su licencia se leyo DEL FICHERO, no del badge ni del campo `license` de la API.
🔴 `89-D9` de retail: se barren 14 grafias x 2 ramas. Cuatro no bastan.
🔴 El campo `license` de la API es una ASERCION DE TERCERO (retail 89: mal en 2 de 11 filas).
"""
import json, os, re, subprocess, hashlib, sys
from concurrent.futures import ThreadPoolExecutor
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece

CAND = ["itsleeds/UK2GTFS","planarnetwork/transxchange2gtfs","danbillingsley/TransXChange2GTFS",
    "HTenkanen/transx2gtfs","Transporter-Project/transxchange-to-gtfs","schurch/ferry-timetable-parser",
    "stev-0/TransXChange2GTFS","aclong/docker_for_transx_to_gtfs_conversion","bustimes/bustimes.org",
    "ciaranmccormick/pytxc","airtechzone/ndc-xml-172","open-ndc/ndc-validator","airtechzone/ndc-json-172",
    "jinahya/iata-ndc-bind-2133-javax","chrisstina/ndc-json2xml","damadov/iata-ndc-java-api",
    "fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator","mbarrera00/RosettaAir"]
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
ya = set()
for f in CONT:
    ya |= {s.rstrip('.,);:') for s in
           re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', open(f,encoding="utf-8").read())}

GRAFIAS = ["LICENSE","LICENSE.txt","LICENSE.md","LICENCE","LICENCE.txt","COPYING","COPYING.txt",
           "LICENSE-MIT","LICENSE-APACHE","NOTICE","license","License","LICENSE.rst","COPYRIGHT"]
RAMAS = ["main","master"]
FAM = [("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'), ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE'),
       ("LGPL", r'GNU LESSER GENERAL PUBLIC'), ("Apache-2.0", r'Apache License\s*,?\s*Version 2\.0'),
       ("MIT", r'\bMIT License\b|Permission is hereby granted, free of charge'),
       ("BSD-3-Clause", r'Redistribution and use in source and binary forms'),
       ("MPL-2.0", r'Mozilla Public License'), ("CC0-1.0", r'CC0 1\.0|No Rights Reserved'),
       ("CC-BY-4.0", r'Attribution 4\.0 International'), ("Unlicense", r'This is free and unencumbered')]

def existe(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=90)
    if p.returncode != 0: return None, f"rc={p.returncode} {p.stderr[:110]}"
    try: d = json.loads(p.stdout)
    except Exception as e: return None, f"json {e}"
    it = d.get("items") or []
    return (it[0] if it else None), None

def trae(args):
    slug, rama, g = args
    p = subprocess.run(["curl","-s","--max-time","20","-w","\n%{http_code}",
                        f"https://raw.githubusercontent.com/{slug}/{rama}/{g}"],
                       capture_output=True, text=True)
    if p.returncode != 0: return (slug, rama, g, None, None)
    pr = p.stdout.rsplit("\n", 1)
    if len(pr) != 2: return (slug, rama, g, None, None)
    return (slug, rama, g, pr[1].strip(), pr[0])

print("=== candidatos de LAS AGUJAS (canal propio, no las consultas obligadas)")
res = {}
for slug in CAND:
    it, err = existe(slug)
    if err: print(f"  🔴 {slug}: canal {err}"); res[slug] = {"error": err}; continue
    if not it:
        print(f"  🔴 {slug}: NO EXISTE / no indexado (obligacion 82: no existe o es privado)")
        res[slug] = {"existe": False}; continue
    ok, motivo = pertenece(slug, it.get("description") or "")
    res[slug] = {"existe": True, "estrellas": it.get("stargazers_count"),
                 "pushed_at": it.get("pushed_at"), "desc": it.get("description"),
                 "lic_api": (it.get("license") or {}).get("spdx_id"),
                 "dominio": ok, "motivo": motivo, "ya_en_la_kb": slug in ya}
    print(f"  {'✅' if ok else '❌'} {slug} [{it.get('stargazers_count')}★] "
          f"push={str(it.get('pushed_at'))[:10]} lic_api={(it.get('license') or {}).get('spdx_id')} "
          f"dominio={ok} ya_en_la_kb={slug in ya}")
    print(f"       :: {(it.get('description') or '')[:120]}")

vivos = [s for s in CAND if res[s].get("existe")]
tareas = [(s, r, g) for s in vivos for r in RAMAS for g in GRAFIAS]
print(f"\n=== lectura de la CONCESION desde el FICHERO: {len(vivos)} repos x "
      f"{len(RAMAS)} ramas x {len(GRAFIAS)} grafias = {len(tareas)} sondas")
with ThreadPoolExecutor(max_workers=16) as ex:
    for slug, rama, g, cod, cuerpo in ex.map(trae, tareas):
        if cod != "200" or not cuerpo or not cuerpo.strip(): continue
        b = cuerpo.encode("utf-8","replace")
        fam = next((f for f, rx in FAM if re.search(rx, cuerpo, re.I)), "SIN_FAMILIA_RECONOCIDA")
        res[slug].setdefault("ficheros", {})[f"{rama}/{g}"] = {
            "bytes": len(b), "sha12": hashlib.sha256(b).hexdigest()[:12],
            "familia_LEIDA": fam, "primeras": " ".join(cuerpo.split())[:120]}

print("\n=== resultado")
cumplen = []
for s in CAND:
    v = res[s]
    if not v.get("existe"): continue
    fich = v.get("ficheros", {})
    fams = sorted({x["familia_LEIDA"] for x in fich.values()})
    print(f"\n  {s}")
    print(f"    dominio={v['dominio']}  ya_en_la_kb={v['ya_en_la_kb']}  lic_api={v['lic_api']}")
    if not fich:
        print(f"    🔴 NINGUN fichero de concesion en {len(GRAFIAS)} grafias x {len(RAMAS)} ramas")
    for ruta, x in sorted(fich.items())[:4]:
        print(f"    · {ruta:<22} {x['bytes']:>7} B  {x['sha12']}  LEIDA={x['familia_LEIDA']}")
        print(f"        :: {x['primeras'][:95]}")
    if v["lic_api"] and fams and v["lic_api"] not in fams and "SIN_FAMILIA_RECONOCIDA" not in fams:
        print(f"    ⚠️ la API dice {v['lic_api']} y el FICHERO dice {fams}")
    v["familias_leidas"] = fams
    if v["dominio"] and not v["ya_en_la_kb"] and fich and "SIN_FAMILIA_RECONOCIDA" not in fams:
        cumplen.append(s)
n = len(cumplen)
print(f"\n=== `107-M4` repos NUEVOS, de DOMINIO y con licencia LEIDA DEL FICHERO: {n}")
for s in cumplen: print(f"      ✅ {s} -> {res[s]['familias_leidas']}")
print(f"    bar sellado: >= 2. Falsador: <= 1  =>  {'ACIERTO' if n >= 2 else 'REFUTADA'}")
json.dump({"candidatos": CAND, "detalle": res, "cumplen_P5b": cumplen,
           "107-M4": {"bar": ">= 2 nuevos, de dominio, licencia leida del fichero",
                       "medido": n, "estado": "ACIERTO" if n >= 2 else "REFUTADA"}},
          open("compose/pasada107_agujas_verifica.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_agujas_verifica.json")
