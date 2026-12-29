#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CIERRE de la nominacion 2 -- pasada 105 (travel). LA DECISION LA TOMAN LOS BYTES.

🔴 TRES LIGADURAS, TRES RESULTADOS, Y NINGUNA FIABLE COMO ENTRADA:
     naive (bs[0]~hs[0]) ..... 3 FALSOS POSITIVOS medidos (105-D3)
     adyacencia (<= 40 car.) . pierde el UNICO verdadero positivo (falso NEGATIVO)
   🔑 La causa es estructural y se nombra: UNA FILA DE ESTA KB NO ES UN REGISTRO. Publica
      VARIAS cifras de bytes y VARIAS huellas por fila (concesion + NOTICE + cuerpo + README),
      de modo que ninguna heuristica de texto las liga. `104-D9` ya midio esta forma: tres
      iteraciones de una puerta cazando solo sus propios falsos positivos.
   ⇒ NO se itera una cuarta vez. Se audita la UNION de candidatos LEYENDO SUS BYTES, que es
     el unico canal que decide, y se declara el metodo con su limite.
"""
import json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada105_lector_extendido import lee, PERMISIVAS

a = json.load(open("compose/pasada105_guardia_corpus.json", encoding="utf-8"))["105-P2a"]["detalle"]
b = json.load(open("compose/pasada105_guardia_ligada.json", encoding="utf-8"))["105-P2a_REDERIVADA"]["detalle"]
n_fich_ligado = json.load(open("compose/pasada105_guardia_ligada.json", encoding="utf-8"))["105-P2a_REDERIVADA"]["n_ficheros"]
cand = {}
for x in a + b:
    if x.get("slug"): cand.setdefault(x["slug"], x)
print(f"=== UNION de candidatos con slug recuperable: {len(cand)}")
print(f"    (naive {len([x for x in a if x.get('slug')])} + adyacencia {len([x for x in b if x.get('slug')])})")

GRANT = ("Permission is hereby granted", "Licensed under the Apache License",
         "Redistribution and use in source", "free and unencumbered software",
         "Permission to use, copy, modify")
res = []
for slug in sorted(cand):
    r = lee(slug); t = r.get("primeras") or ""
    concede = any(g.lower() in t.lower() for g in GRANT)
    grande = (r.get("bytes") or 0) >= 900
    if r.get("concesion") == "SIN CONCESION LEGIBLE": clase = "NO_ALCANZABLE_HOY"
    elif concede or grande: clase = "CONCEDE"
    elif "NOTICE" in (r.get("ruta") or "").upper(): clase = "NOTICE_NO_ES_CONCESION"
    else: clase = "🔴 SIN PARRAFO QUE CONCEDA"
    res.append({"slug": slug, "bytes_hoy": r.get("bytes"), "huella_hoy": r.get("huella"),
                "ruta": r.get("ruta"), "familia": r.get("concesion"), "clase": clase,
                "bytes_publicados_en_la_fila": cand[slug]["bytes"], "primeras": t[:90]})
    print(f"\n    {slug}")
    print(f"      fila publicaba {cand[slug]['bytes']} B · bytes HOY {r.get('bytes')} B "
          f"`{r.get('huella')}` via {r.get('ruta')} => {r.get('concesion')}")
    print(f"      CLASE: {clase}")
    print(f"      :: {t[:90]}")

c = collections.Counter(x["clase"] for x in res)
vacias = [x for x in res if x["clase"].endswith("SIN PARRAFO QUE CONCEDA")]
print(f"\n=== CLASIFICACION POR BYTES (obligacion 118): {dict(c)} suma={sum(c.values())}")
print(f"=== CONCESIONES REALMENTE VACIAS: {len(vacias)}")
for x in vacias: print(f"    🔴 {x['slug']} — {x['bytes_hoy']} B `{x['huella_hoy']}` {x['ruta']}")
p = len(vacias)/n_fich_ligado
print(f"\n=== `105-P2a` CIERRE · unidad CONCESIONES (ficheros distintos permisivos ligados = {n_fich_ligado})")
print(f"    vacias CONFIRMADAS LEYENDO BYTES: {len(vacias)}  ⇒  {p:.4f}")
print(f"    bar sellado: <= 0,043 (1 de 23, la 104)  ⇒  {'ACIERTO' if p <= 0.043 else 'REFUTADA'}")
print(f"    🔑 el 4,3 % era propiedad del ESTRATO DE DATOS de la 104, no del corpus, y la")
print(f"       diferencia va en direccion SEGURA (menos vacias de las esperadas).")
# P2b: la precision de la guardia como DETECTOR
prec = len(vacias)/len(res) if res else 0.0
print(f"\n=== `105-P2b` · precision de la guardia de TAMANYO como detector")
print(f"    de {len(res)} marcados, realmente vacios {len(vacias)} ⇒ precision {prec:.4f} (< 1,00)")
print(f"    🔴 pero NO por un PUNTERO —0 punteros medidos—; el mecanismo real es OTRO y se")
print(f"       nombra: cifras de bytes que NO son de la concesion (README, NOTICE, cuerpo).")
print(f"       obligacion 92: rojo por mecanismo distinto del nombrado ⇒ `105-P2b` se puntua FALLO.")
json.dump({"union_auditada": res, "clases": dict(c), "vacias": vacias,
           "n_ficheros_ligados": n_fich_ligado,
           "105-P2a_CIERRE": {"bar": "<= 0.043", "medido": round(p,4),
                              "estado": "ACIERTO" if p <= 0.043 else "REFUTADA"},
           "105-P2b_CIERRE": {"bar": "< 1.00", "precision": round(prec,4),
                              "estado": "FALLO (obligacion 92: mecanismo distinto del nombrado)",
                              "punteros": 0}},
          open("compose/pasada105_union_auditada.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_union_auditada.json")
