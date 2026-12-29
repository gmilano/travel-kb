#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-P2` -- ETIQUETADO A MANO y puntuacion de la fabrica de negativos. CERO RED.

🔴 Obligacion 135: las etiquetas NO las escribe el instrumento juzgado (`capa_de`). Se escriben
   aqui LEYENDO la descripcion de cada ficha, y el reparto `DOMINIO_si/no` de `capa_de` NO SE USA.
🔴 Obligacion 132: las filas vienen de `search/repositories`, independiente del filtro.
🔴 Obligacion 134: la dificultad se mide (comparte >= 1 token con `VOCAB_PLANO`), y se ESTRATIFICA
   en vez de promediarse (`Patron 167`, leccion de `109-M1`).
"""
import os, re, sys, json, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
_hay_b, _norm, VOCAB = lib._NS["_hay_b"], lib._norm, lib.VOCAB_PLANO
crudo = json.load(open("compose/pasada110_fabrica_crudo.json", encoding="utf-8"))

# ---- ETIQUETAS ESCRITAS A MANO leyendo la descripcion. `True` = ARTEFACTO DE VIAJE/TRANSPORTE
POSITIVOS = {
 # `TRIAS` = VDV 431-2, la norma alemana de informacion al viajero
 "VDVde/TRIAS", "andaryjo/trias-client", "JonasJoKuJonas/homeassistant-trias", "kiliankoe/Trias",
 # `OJP` = CEN/TS 17118, Open Journey Planning
 "VDVde/OJP", "openTdataCH/ojp-js", "openTdataCH/ojp-demo-app-src", "bliksemlabs/ojp-java-model",
 "openTdataCH/ojp-ios", "openTdataCH/ojp-sdk", "openTdataCH/ojp-adapter", "openTdataCH/ojp-nova",
 "schlpbch/ojp-rest-api", "openTdataCH/ojp-android", "openmove/ojp-middleware",
 "malkreide/swiss-transport-mcp",
}
# motivo de cada negativo NO evidente, para que una pasada futura no tenga que re-leer
MOTIVO = {"dwb/trias": "proxy HTTP sobre SSH", "hkaiser/TRiAS": "empresa de GIS alemana difunta",
          "lareaulab/Trias": "modelo encoder-decoder de mRNA eucariota",
          "trias-project/trias": "paquete R de especies exoticas invasoras",
          "rjoberon/trias-algorithm": "conceptos triadicos (analisis formal de conceptos)",
          "Open-J-Proxy/ojp": "Open J Proxy: proxy JDBC", "rrobetti/ojp": "Open JDBC Proxy",
          "OpenJediProject/OJP": "mod de Jedi Knight", "talas/OpenJK-OJP": "mod de Jedi Knight",
          "ramonaoptics/ojph": "OpenJPH: codec JPEG 2000",
          "wa2c/cifs-documents-provider": "CIFS: protocolo de ficheros SMB",
          "LenkaV/CIF": "Composite Indicators Framework (ciclo economico)",
          "edickie/ciftify": "neuroimagen del Human Connectome Project",
          "adobe/aem-cif-guides-venia": "Adobe Commerce Integration Framework"}

VOCABN = {_norm(w) for w in VOCAB}
def es_dificil(slug, desc):
    """Obligacion 134: comparte >= 1 token con el vocabulario de `CAPAS`."""
    txt = (slug or "").replace("-", " ").replace("_", " ").replace("/", " ") + " " + (desc or "")
    return sorted(set(_hay_b(VOCAB, txt)))

print("=== ETIQUETADO A MANO, aguja a aguja (obligacion 135)")
resumen, todos_neg = {}, []
for aguja, v in crudo["agujas"].items():
    fichas = v["fichas"]
    pos = [f for f in fichas if f["slug"] in POSITIVOS]
    neg = [f for f in fichas if f["slug"] not in POSITIVOS]
    dif = [f for f in neg if es_dificil(f["slug"], f["desc"])]
    nuevos_dom = [f for f in pos if not f["ya_en_la_kb"]]
    firma = bool(v["total_count"] >= 5000) and v["DOMINIO_si_por_capa"] == 0
    resumen[aguja] = {"total_count": v["total_count"], "devueltos": v["devueltos"],
                      "positivos_a_mano": len(pos), "negativos_a_mano": len(neg),
                      "negativos_DIFICILES": len(dif),
                      "DOMINIO_si_de_capa_de": v["DOMINIO_si_por_capa"],
                      "nuevos_de_dominio": len(nuevos_dom),
                      "firma_patron_164": firma,
                      "positivos": [f["slug"] for f in pos],
                      "nuevos": [f["slug"] for f in nuevos_dom],
                      "dificiles": [{"slug": f["slug"], "tokens": es_dificil(f["slug"], f["desc"]),
                                     "motivo": MOTIVO.get(f["slug"], f["desc"][:70])} for f in dif]}
    todos_neg += [dict(f, aguja=aguja, dificil=bool(es_dificil(f["slug"], f["desc"]))) for f in neg]
    print(f"\n  `{aguja}`  total_count={v['total_count']:<7} devueltos={v['devueltos']:<3} "
          f"positivos A MANO={len(pos):<3} negativos={len(neg):<3} DIFICILES={len(dif):<3} "
          f"nuevos de dominio={len(nuevos_dom)}")
    print(f"      `capa_de` decia DOMINIO_si={v['DOMINIO_si_por_capa']}, a mano son {len(pos)} "
          f"=> 🔴 **{v['DOMINIO_si_por_capa'] - len(pos):+d} falsos positivos del filtro**"
          if v["DOMINIO_si_por_capa"] != len(pos) else
          f"      `capa_de` y la mano coinciden en {len(pos)}")
    for f in dif[:14]:
        print(f"        [dificil] {f['slug'][:44]:<44} tokens={es_dificil(f['slug'], f['desc'])} "
              f":: {MOTIVO.get(f['slug'], f['desc'][:48])}")

# ---- PUNTUACION ---------------------------------------------------------------------------
n_firma = sum(1 for a in resumen.values() if a["firma_patron_164"])
max_dif = max(a["negativos_DIFICILES"] for a in resumen.values())
con10 = [a for a, v in resumen.items() if v["negativos_DIFICILES"] >= 10]
tot_neg = sum(a["negativos_a_mano"] for a in resumen.values())
tot_nuevos = sum(a["nuevos_de_dominio"] for a in resumen.values())
P2a, P2b, P2c, P2d = n_firma >= 2, len(con10) >= 1, tot_neg >= 30, tot_nuevos >= 1
print("\n" + "="*78)
print(f"=== `110-P2a`  agujas con firma `Patron 164`: {n_firma}/3  bar >= 2  -> "
      f"{'✅ ACIERTO' if P2a else '🔴 REFUTADA'}   "
      f"({[a for a,v in resumen.items() if v['firma_patron_164']]})")
print(f"=== `110-P2b`  agujas con >= 10 negativos DIFICILES: {len(con10)}  bar >= 1  -> "
      f"{'✅ ACIERTO' if P2b else '🔴 REFUTADA'}   ({con10}, maximo {max_dif})")
print(f"=== `110-P2c`  negativos totales etiquetados: {tot_neg}  bar >= 30  -> "
      f"{'✅ ACIERTO' if P2c else '🔴 REFUTADA'}")
print(f"=== `110-P2d`  repos de dominio NUEVOS (la OTRA direccion, ob. 137): {tot_nuevos}  "
      f"bar >= 1  -> {'✅ ACIERTO' if P2d else '🔴 REFUTADA'}")

json.dump({"resumen": resumen,
           "110-P2a": {"con_firma": n_firma, "de": 3, "bar": 2, "veredicto": "ACIERTO" if P2a else "REFUTADA"},
           "110-P2b": {"agujas_con_10_dificiles": con10, "maximo": max_dif, "bar": 1,
                       "veredicto": "ACIERTO" if P2b else "REFUTADA"},
           "110-P2c": {"negativos": tot_neg, "bar": 30, "veredicto": "ACIERTO" if P2c else "REFUTADA"},
           "110-P2d": {"nuevos_de_dominio": tot_nuevos, "bar": 1,
                       "veredicto": "ACIERTO" if P2d else "REFUTADA",
                       "lista": [s for v in resumen.values() for s in v["nuevos"]]},
           "negativos": [{"slug": f["slug"], "aguja": f["aguja"], "dificil": f["dificil"],
                          "desc": f["desc"][:120]} for f in todos_neg]},
          open("compose/pasada110_etiquetas.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada110_etiquetas.json")
