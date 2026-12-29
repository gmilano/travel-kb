#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""116-P2b -- RE-MEDIDA de 116-P2 con el lector CORREGIDO (pasada 116, travel).

116-D2 y 116-D3, los dos mios y los dos atrapados LEYENDO el fichero que el lector
no supo nombrar, no confiando en que null significara ausencia:

  116-D2  el lector exigia la forma LARGA de Apache-2.0 ("Version 2.0, January 2004",
          que solo aparece en el texto completo de 11 kB) y por eso devolvia null
          sobre la forma CORTA -- el aviso que la PROPIA ASF manda poner en los
          ficheros. 18 de 34 filas salieron "sin familia" teniendo concesion valida.

  116-D3  QUINTO CANAL DE DECLARACION: en un paquete de R la concesion vive en
          DESCRIPTION ("License: MIT + file LICENSE") y el fichero LICENSE contiene
          SOLO los parametros de la plantilla (YEAR / COPYRIGHT HOLDER, ~40 B).
          Un barrido de 52 RUTAS SOBRE NOMBRES DE FICHERO NO PUEDE HALLARLA.

Se anade DESCRIPTION como ruta 53-54 y se separa la clase PLANTILLA_SIN_CONCESION,
que NO es una concesion y no se clasifica (familia retail 89: un fichero de
parametros no contiene ningun otorgamiento).
"""
import json, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lector_concesion_mod import leer

PERMISIVAS = {"MIT","Apache-2.0","ISC","BSD-3","BSD-2","Unlicense"}
RE_PLANTILLA = re.compile(r'^\s*(YEAR|COPYRIGHT HOLDER)\s*:', re.I | re.M)

def descripcion_r(slug):
    """Canal 5: DESCRIPTION de un paquete de R."""
    for rama in ("main","master"):
        r = subprocess.run(["curl","-s","-m","12","-w","\n%{http_code}",
                            f"https://raw.githubusercontent.com/{slug}/{rama}/DESCRIPTION"],
                           capture_output=True, text=True)
        out = r.stdout.rsplit("\n",1)
        if len(out)!=2 or out[1].strip()!="200":
            continue
        m = re.search(r'^License:\s*(.+)$', out[0], re.M)
        if m:
            return {"ruta": f"{rama}/DESCRIPTION", "declara": m.group(1).strip()[:60]}
    return None

def plantilla(slug):
    for rama in ("main","master"):
        for n in ("LICENSE","LICENSE.md"):
            r = subprocess.run(["curl","-s","-m","12","-w","\n%{http_code}",
                                f"https://raw.githubusercontent.com/{slug}/{rama}/{n}"],
                               capture_output=True, text=True)
            out = r.stdout.rsplit("\n",1)
            if len(out)==2 and out[1].strip()=="200" and RE_PLANTILLA.search(out[0]) \
               and len(out[0].strip()) < 200:
                return {"ruta": f"{rama}/{n}", "bytes": len(out[0].encode()),
                        "contenido": out[0].strip()[:70]}
    return None

prev = json.load(open('compose/pasada116_p2_resultado.json'))
slugs = [f["slug"] for f in prev["filas"]]

filas = []
for s in slugs:
    h = leer(s)
    fams = sorted({x["familia"] for x in h if x["familia"]})
    fila = {"slug": s, "n_ficheros": len(h), "familias": fams,
            "rutas": [{"ruta":x["ruta"],"bytes":x["bytes"],"familia":x["familia"]} for x in h[:3]]}
    if not fams:
        pl = plantilla(s)
        if pl:
            fila["PLANTILLA_SIN_CONCESION"] = pl
        d = descripcion_r(s)
        if d:
            fila["canal_5_DESCRIPTION"] = d
            if re.search(r'\bMIT\b', d["declara"]): fams = ["MIT"]
            elif re.search(r'Apache', d["declara"], re.I): fams = ["Apache-2.0"]
            elif re.search(r'GPL', d["declara"]): fams = ["GPL (via DESCRIPTION)"]
            fila["familias_tras_canal_5"] = fams
    fila["PERMISIVA"] = bool(PERMISIVAS & set(fams))
    filas.append(fila)

den = len(filas)
perm = sum(1 for f in filas if f["PERMISIVA"])
sinf = sum(1 for f in filas if f["n_ficheros"]==0 and "canal_5_DESCRIPTION" not in f)
plant = sum(1 for f in filas if "PLANTILLA_SIN_CONCESION" in f)
c5 = sum(1 for f in filas if "canal_5_DESCRIPTION" in f)
sinfam = sum(1 for f in filas if f["n_ficheros"]>0 and not f["familias"]
             and "canal_5_DESCRIPTION" not in f)
print(json.dumps({
 "filas": filas,
 "resumen_CORREGIDO": {
   "denominador": den,
   "resuelven_a_PERMISIVA": perm,
   "fraccion_permisiva_CORREGIDA": round(100.0*perm/den,1),
   "fraccion_permisiva_ANTES_del_arreglo": prev["resumen"]["fraccion_permisiva"],
   "ficheros_con_PLANTILLA_sin_concesion": plant,
   "recuperados_por_el_canal_5_DESCRIPTION": c5,
   "siguen_sin_familia_con_fichero": sinfam,
   "sin_fichero_en_52_rutas_ni_DESCRIPTION": sinf,
   "cota_sellada": ">= 40 %",
 }}, ensure_ascii=False, indent=1))
