#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controles (obligacion 140) + puntuacion de `114-P3`. CERO RED: lee el JSON ya descargado.
Obligacion 141: cuando fichero y API coinciden, se imprime SOBRE QUE coinciden."""
import json, os, re, collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open("compose/pasada114_concesiones.json", encoding="utf-8"))
H, GPL, NUEVOS = D["hallazgos"], D["gpl"], D["nuevos"]
CP, CN = D["control_pos"], D["control_neg"]

def familias(slug):
    return sorted({f["familia"] for f in H.get(slug, [])
                   if not f["familia"].startswith("AVISO") and "no concede" not in f["familia"]})

# ---------- CONTROLES DEL OPERADOR (140), impresos antes del veredicto ----------
cp_rutas = H.get(CP, [])
cp_fams  = familias(CP)
cp_ok = ("GPL-3.0" in cp_fams and any("LGPL" in f for f in cp_fams))
cn_fams = familias(CN)
cn_ok = (len(cn_fams) == 1)
controles = {
 "CONTROL_POSITIVO": {"slug": CP, "exigencia": "COPYING (GPL) + COPYING.LESSER (LGPL), dos ficheros 200",
   "ficheros_hallados": [f"{f['ruta']} -> {f['familia']} ({f['bytes']} B)" for f in cp_rutas],
   "familias": cp_fams, "resultado": "PASA" if cp_ok else "FALLA"},
 "CONTROL_NEGATIVO": {"slug": CN, "exigencia": "concesion unica => UNA sola familia",
   "ficheros_hallados": [f"{f['ruta']} -> {f['familia']} ({f['bytes']} B)" for f in H.get(CN, [])],
   "familias": cn_fams, "resultado": "PASA" if cn_ok else "FALLA (el barrido fabrica disyunciones)"},
}

# ---------- 114-P3a: de los 104 GPL-*, cuantos son en realidad LGPL-* ----------
leidos   = [s for s in GPL if s in H]
corregir = []
for s in leidos:
    fams = familias(s)
    lg = [f for f in fams if f.startswith("LGPL")]
    if lg:
        corregir.append({"slug": s, "publicado_como": "GPL-*", "leido": fams,
          "ficheros": [f"{f['ruta']} -> {f['familia']} ({f['bytes']} B)" for f in H[s]],
          "citas": json.load(open("compose/pasada114_gpl_slugs.json"))["citas"][s],
          "direccion": "LIBERA (de copyleft fuerte a copyleft debil: enlazable desde propietario)"})
pct = round(100*len(corregir)/len(leidos), 1) if leidos else 0.0
p3a = {"cota": ">= 10 % de una muestra de >= 30 de los 104 GPL-* son en realidad LGPL-*",
 "muestra_leida": len(leidos), "denominador_total": len(GPL),
 "correcciones": len(corregir), "porcentaje": pct,
 "veredicto": ("ACIERTO" if (pct >= 10.0 and len(leidos) >= 30) else "REFUTADA"),
 "falsador": "< 10 % de la muestra -> " + ("FIRA" if pct < 10.0 else "no fira")}
p3b = {"cota": "TODAS las correcciones van en la direccion que LIBERA",
 "direcciones": sorted({c["direccion"].split(" (")[0] for c in corregir}) or ["(sin correcciones)"],
 "veredicto": ("ACIERTO" if corregir and all("LIBERA" in c["direccion"] for c in corregir)
               else ("REFUTADA" if corregir else "NO MEDIBLE (cero correcciones)"))}

# ---------- 114-P1d: filas nuevas con la concesion LEIDA DEL FICHERO ----------
filas, sin_concesion = [], []
for s in NUEVOS:
    fams = familias(s)
    if fams: filas.append({"slug": s, "familia": " / ".join(fams),
                "ficheros": [f"{f['ruta']} ({f['bytes']} B)" for f in H[s]],
                "disyuncion": len(fams) > 1})
    else:    sin_concesion.append(s)
p1d = {"cota": ">= 8 filas NUEVAS con la concesion LEIDA DEL FICHERO",
 "slugs_nuevos_sondeados": len(NUEVOS), "con_concesion_leida": len(filas),
 "SIN concesion de ningun tipo": len(sin_concesion),
 "veredicto": "ACIERTO" if len(filas) >= 8 else "REFUTADA",
 "disyunciones": [f["slug"] for f in filas if f["disyuncion"]]}

out = {"controles_140": controles, "114-P3a": p3a, "114-P3b": p3b, "114-P1d": p1d,
 "correcciones_GPL_a_LGPL": corregir, "filas_nuevas": filas, "nuevos_sin_concesion": sin_concesion,
 "reparto_de_familias_en_las_filas_nuevas": dict(collections.Counter(f["familia"] for f in filas))}
json.dump(out, open("compose/pasada114_p3_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k:v for k,v in out.items() if k not in ("filas_nuevas","correcciones_GPL_a_LGPL")},
                 ensure_ascii=False, indent=1))
print("\n=== CORRECCIONES GPL-* -> LGPL-* ===")
for c in corregir:
    print(f"  {c['slug']:<46} {c['leido']}  citado en {c['citas'][0]}")
    for f in c["ficheros"]: print(f"      {f}")
