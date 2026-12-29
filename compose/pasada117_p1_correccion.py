#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-D1 -- CORRECCION del operador de 117-P1. CERO RED: re-puntua el JSON ya medido.

🔴 EL DEFECTO, MIO: en `a_familia()` la regex `r'Unlicense|CC0|public domain'` casa la
subcadena de **`UNLICENSED`**, y `UNLICENSED` en la convencion de npm/Cargo significa
**NINGUNA CONCESION / propietario**, que es la respuesta OPUESTA a `Unlicense` (dedicacion
al dominio publico). El error va en direccion PERMISIVA, que es la que cuesta un entregable.
Familia exacta de `116-D6` (PolyForm no comercial archivado como permisivo) y de `retail` 89.

Verificado leyendo el fichero: contextsprite/plugin-transitous `main/Cargo.toml:5` dice
literalmente `license = "UNLICENSED"`.
"""
import json, os, re, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(RAIZ,"compose/pasada117_p1_resultado.json"), encoding="utf-8"))

# --- CONTROL DEL OPERADOR CORREGIDO, los dos sentidos, antes de re-puntuar ---
def a_familia(decl):
    d = decl.strip().strip('"\'[]{}, ')
    if re.fullmatch(r'UNLICENSED', d, re.I): return "SIN CONCESION (UNLICENSED)"   # <-- el arreglo, PRIMERO
    if re.search(r'\bMIT\b', d): return "MIT"
    if re.search(r'Apache', d, re.I): return "Apache-2.0"
    if re.search(r'\bISC\b', d): return "ISC"
    if re.search(r'BSD[- ]?3', d, re.I): return "BSD-3"
    if re.search(r'BSD[- ]?2', d, re.I): return "BSD-2"
    if re.search(r'\bBSD\b', d, re.I): return "BSD (sin version)"
    if re.search(r'AGPL', d, re.I): return "AGPL-3.0"
    if re.search(r'LGPL', d, re.I): return "LGPL"
    if re.search(r'GPL', d, re.I): return "GPL"
    if re.search(r'MPL|Mozilla', d, re.I): return "MPL-2.0"
    if re.search(r'\bUnlicense\b|CC0|public domain', d, re.I): return "Unlicense"
    if re.search(r'PolyForm', d, re.I): return "PolyForm-NC"
    if re.search(r'proprietar|all rights reserved', d, re.I): return "PROPIETARIA"
    return None
PRUEBAS = [("UNLICENSED","SIN CONCESION (UNLICENSED)"), ("Unlicense","Unlicense"),
           ("MIT","MIT"), ('{ text = "MIT" }',"MIT"), ("Apache-2.0","Apache-2.0"),
           ("GPL-3.0-or-later","GPL"), ("PolyForm Noncommercial 1.0.0","PolyForm-NC")]
print("CONTROL DEL OPERADOR CORREGIDO (140), los dos sentidos:")
for ent, esp in PRUEBAS:
    got = a_familia(ent)
    print(f"  {'✅' if got==esp else '🔴'} {ent!r:<32} ⇒ {got!r}  (esperado {esp!r})")
    assert got == esp, f"ABORTA: {ent} dio {got}, se esperaba {esp}"
print("  ⇒ CONTROL PASA\n")

PERMISIVAS = {"MIT","Apache-2.0","ISC","BSD-3","BSD-2","Unlicense"}
cambios, filas = [], []
for f in R["filas"]:
    man = []
    for m in f["manifiestos"]:
        nf = a_familia(m["declara"])
        if nf != m["familia"]:
            cambios.append({"slug": f["slug"], "canal": m["canal"], "ruta": m["ruta"],
                            "declara": m["declara"], "antes": m["familia"], "despues": nf})
        man.append(dict(m, familia=nf))
    fam_f = sorted({x["familia"] for x in f["ficheros"] if x["familia"]})
    fam_m = sorted({x["familia"] for x in man if x["familia"] and not x["familia"].startswith("SIN CONCESION")})
    todas = sorted(set(fam_f) | set(fam_m))
    filas.append(dict(f, manifiestos=man, familias=todas, RECUPERA=bool(todas),
                      familias_por_MANIFIESTO=fam_m,
                      recuperado_SOLO_por_manifiesto=bool(fam_m) and not fam_f,
                      PERMISIVA=bool(PERMISIVAS & set(todas)),
                      DECLARA_NO_CONCESION_EN_MANIFIESTO=
                        [x["ruta"] for x in man if x["familia"] and x["familia"].startswith("SIN CONCESION")]))
den = len(filas)
rec = [f for f in filas if f["RECUPERA"]]
frac = round(100.0*len(rec)/den, 1)
solo = [f for f in rec if f["recuperado_SOLO_por_manifiesto"]]
canales = collections.Counter(m["canal"] for f in rec for m in f["manifiestos"]
                              if m["familia"] and not m["familia"].startswith("SIN CONCESION"))
nc = [f for f in filas if f["DECLARA_NO_CONCESION_EN_MANIFIESTO"]]
res = {
 "cota_sellada": ">= 20 %",
 "fraccion_ANTES_del_arreglo": R["fraccion_recuperada"], "RECUPERAN_ANTES": R["RECUPERAN"],
 "fraccion_CORREGIDA": frac, "RECUPERAN_CORREGIDO": len(rec), "denominador": den,
 "VEREDICTO_117_P1": "REFUTADA" if frac < 20.0 else "ACIERTO",
 "VEREDICTO_IGUAL_ANTES_Y_DESPUES": (R["fraccion_recuperada"] < 20.0) == (frac < 20.0),
 "117_D1_cambios_del_arreglo": cambios,
 "direccion_del_error": "PERMISIVA -- `UNLICENSED` (ninguna concesión) se leía como `Unlicense` (dominio público)",
 "recuperados_SOLO_por_manifiesto": len(solo),
 "slugs_recuperados_solo_por_manifiesto": [f["slug"] for f in solo],
 "canales_que_produjeron_familia": dict(canales),
 "canales_SIN_ninguna_familia": [c for c in ("DESCRIPTION","pom.xml") if c not in canales],
 "slugs_que_DECLARAN_no_conceder_en_manifiesto": [{"slug": f["slug"],
    "rutas": f["DECLARA_NO_CONCESION_EN_MANIFIESTO"]} for f in nc],
 "permisivos_de_los_recuperados": sum(1 for f in rec if f["PERMISIVA"]),
 "sin_NINGUN_fichero_en_62_rutas": sum(1 for f in filas if not f["ficheros"] and not f["manifiestos"]),
 "PLANTILLA_sin_concesion": sum(1 for f in filas if f["PLANTILLA_sin_concesion"]),
 "errores_de_transporte": R["errores_de_transporte_TOTAL_declarados_aparte"],
 "recuperados": [{"slug": f["slug"], "familias": f["familias"],
                  "solo_manifiesto": f["recuperado_SOLO_por_manifiesto"],
                  "evidencia": ([{"ruta":x["ruta"],"bytes":x["bytes"],"familia":x["familia"]}
                                 for x in f["ficheros"] if x["familia"]] +
                                [{"canal":m["canal"],"ruta":m["ruta"],"bytes":m["bytes"],
                                  "declara":m["declara"],"familia":m["familia"]}
                                 for m in f["manifiestos"] if m["familia"]])[:3]}
                 for f in rec],
}
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_p1_corregido.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k:v for k,v in res.items() if k != "recuperados"}, ensure_ascii=False, indent=1))
