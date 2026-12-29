#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-D2` ARREGLADO: la familia se resuelve por el TITULO, no por el cuerpo. CERO RED
(relee lo ya descargado? no: vuelve a pedir el fichero hallado, 1 peticion por repo).

EL DEFECTO: `familia()` de `pasada111_concesiones.py` buscaba el nombre de la familia en TODO
el cuerpo. Pero el CUERPO de una licencia MENCIONA otras licencias:
  - GPL-2.0 dice en su apendice "...use the GNU Lesser General Public License instead" =>
    quedaba filada como **LGPL**. 🔴 Y es en direccion PERMISIVA: LGPL permite enlazar, GPL-2.0 no.
  - GPL-3.0 dice en su seccion 13 "Use with the GNU Affero General Public License" =>
    quedaba filada como **AGPL-3.0**.
Medido: 2 de 32 filas mal filadas, y la API acerto en las dos.
✅ ARREGLO: el nombre de la familia se exige en la REGION DE TITULO (las 3 primeras lineas no
vacias), y solo si ahi no hay nada se mira el cuerpo, declarandolo.
"""
import json, re, subprocess

# (familia, patron de TITULO, patron de CUERPO para confirmar) -- de lo ESPECIFICO a lo general
TITULOS = [
 ("AGPL-3.0",     r"affero general public license"),
 ("GPL-3.0",      r"gnu general public license"),          # version se resuelve abajo
 ("LGPL",         r"lesser general public license"),
 ("Apache-2.0",   r"apache license"),
 ("MIT",          r"\bmit license\b"),
 ("BSD",          r"bsd \d-clause|bsd license"),
 ("ISC",          r"isc license"),
 ("MPL-2.0",      r"mozilla public license"),
 ("EUPL",         r"european union public licence"),
 ("Unlicense",    r"^\s*this is free and unencumbered"),
 ("CC0",          r"cc0"),
 ("CC-BY-NC",     r"attribution.{0,30}non.?commercial"),
 ("CC-BY",        r"creative commons attribution"),
 ("PolyForm-NC",  r"polyform noncommercial"),
 ("PolyForm",     r"polyform"),
 ("Elastic",      r"elastic license"),
 ("BSL",          r"business source license"),
]
CUERPO = [
 ("MIT",          r"permission is hereby granted, free of charge"),
 ("ISC",          r"permission to use, copy, modify, and/or distribute"),
 ("BSD",          r"redistribution and use in source and binary forms"),
 ("Apache-2.0",   r"version 2\.0, january 2004"),
]
NO_ES_CONCESION = [
 ("AVISO DE COPYRIGHT (no es concesion)", r"^\s*copyright\s*\(c\)[^\n]*$"),
]

def titulo_region(txt):
    lineas = [l.strip() for l in txt.splitlines() if l.strip()]
    # 🔴 `111-D3`, impreso por un FIXTURE antes de tocar dato alguno: con 3 lineas, la
    # seccion 13 de la GPL-3.0 ("Use with the GNU Affero General Public License") CAE DENTRO
    # de la region de titulo y la GPL-3.0 se fila como AGPL-3.0. Un titulo real ocupa 2.
    return " \n ".join(lineas[:2]).lower()

def familia(txt):
    if not txt: return "VACIO", "-"
    t = txt.lower(); tit = titulo_region(txt)
    cuerpo_lineas = [l for l in txt.splitlines() if l.strip()]
    # un aviso de copyright a secas NO es una concesion
    if len(cuerpo_lineas) <= 3 and re.search(r"copyright", tit) and not re.search(
            r"permission|license is|licensed under|terms", t):
        return "AVISO DE COPYRIGHT (no concede)", "titulo"
    for fam, pat in TITULOS:
        if re.search(pat, tit):
            if fam == "GPL-3.0":
                if re.search(r"version 3", tit) or re.search(r"version 3, 29 june 2007", t):
                    return "GPL-3.0", "titulo"
                if re.search(r"version 2", tit) or re.search(r"version 2, june 1991", t):
                    return "GPL-2.0", "titulo"
                return "GPL (version sin resolver)", "titulo"
            if fam == "LGPL":
                v = "2.1" if re.search(r"version 2\.1", t) else ("3.0" if re.search(r"version 3", t) else "")
                return f"LGPL-{v}" if v else "LGPL", "titulo"
            return fam, "titulo"
    for fam, pat in CUERPO:
        if re.search(pat, t, re.S):
            return fam, "cuerpo (DECLARADO: el titulo no la nombraba)"
    return "DESCONOCIDA", "-"

def raw(slug, ruta):
    url = f"https://raw.githubusercontent.com/{slug}/{ruta}"
    p = subprocess.run(["curl","-s",url], capture_output=True, text=True, timeout=60)
    return p.stdout

# --- CONTROLES: textos conocidos, antes de releer nada ------------------------------------
print("=== CONTROLES del clasificador (fixtures, cero red)")
FIX = [("MIT License\n\nCopyright (c) 2026 x\n\nPermission is hereby granted, free of charge", "MIT"),
       ("                    GNU GENERAL PUBLIC LICENSE\n                       Version 2, June 1991\n\n"
        "you may use the GNU Lesser General Public License instead of this License", "GPL-2.0"),
       ("                    GNU GENERAL PUBLIC LICENSE\n                       Version 3, 29 June 2007\n\n"
        "  13. Use with the GNU Affero General Public License.", "GPL-3.0"),
       ("                    GNU AFFERO GENERAL PUBLIC LICENSE\n                       Version 3, 19 November 2007", "AGPL-3.0"),
       ("Copyright (C) 2011-2019 Doubango Telecom <https://www.doubango.org>", "AVISO DE COPYRIGHT (no concede)"),
       ("# PolyForm Noncommercial License 1.0.0", "PolyForm-NC")]
ok = True
for txt, esperado in FIX:
    got, _ = familia(txt)
    bien = got == esperado; ok &= bien
    print(f"  {'OK ' if bien else 'MAL'} esperado={esperado:<34} obtenido={got}")
if not ok:
    raise SystemExit("ABORTA: el clasificador no pasa sus fixtures")

d = json.load(open("compose/pasada111_concesiones.json", encoding="utf-8"))
print(f"\n=== re-clasificando {len(d['lecturas'])} lecturas por TITULO")
out, cambios = [], []
for r in d["lecturas"]:
    if not r["ruta"]:
        out.append({**r, "familia_v2": "SIN CONCESION EN 44 RUTAS", "via": "-"}); continue
    txt = raw(r["slug"], r["ruta"])
    fam, via = familia(txt)
    out.append({**r, "familia_v2": fam, "via": via, "bytes_releidos": len(txt.encode())})
    if fam != r["familia"]:
        cambios.append((r["slug"], r["familia"], fam))
    print(f"  {fam:<34} {r['slug']:<44} {r['ruta']:<18} via={via}")
print(f"\n=== CAMBIOS respecto del clasificador por CUERPO: {len(cambios)}")
for s, a, b in cambios:
    print(f"  🔴 {s:<44} {a}  ->  {b}")
json.dump({"lecturas_v2": out, "cambios": cambios, "fixtures_pasan": ok},
          open("compose/pasada111_concesiones_v2.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada111_concesiones_v2.json")
