#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 134 -- mide `134-P1` y `134-P2`. CERO RED.

Compara v5 contra v6 sobre los 396 cuerpos cacheados (union de los cinco directorios,
deduplicada POR NOMBRE -- `133-D5`: el mismo objeto esta guardado bajo varias convenciones
de nombre, y contar ficheros en vez de nombres inflaria el hallazgo).

Reporta:
  - residuo CONCEDE + familia None, antes y despues
  - las 4 NO COMERCIALES, nombradas o no
  - REGRESIONES: cuerpos que hoy nombran familia y cambian de familia con v6
  - los 8 repositorios del aviso corto de la FSF: CONCEDE antes/despues
  - regresion de CONCEDE sobre los 99 ya clasificados CONCESION
"""
import json, os, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def carga(nombre):
    spec = importlib.util.spec_from_file_location(nombre.replace('.', '_'),
                                                  os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V5 = carga("lector_concesion_v5.py")
V6 = carga("lector_concesion_v6.py")

if not (V5.autotest() and V6.autotest()):
    sys.exit("🔴 controles no pasan -- no se publica nada")
print()

# ---- corpus: union deduplicada POR NOMBRE, el directorio mas nuevo gana
cuerpos = {}
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for f in sorted(os.listdir(d)):
        cuerpos[f] = os.path.join(d, f)
print("CORPUS: %d nombres distintos en %d directorios" % (len(cuerpos),
      len(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))))

NC_ESPERADOS = {"ClickHouse_adsb.exposed__main__LICENSE",
                "Hsuant_LifeLens__main__LICENSE",
                "chris-dworschak_acled.api__master__LICENSE.md",
                "tbsalling_aismessages__master__LICENSE"}
FSF_8 = ["opentripplanner/OpenTripPlanner", "ushahidi/platform",
         "TaskarCenterAtUW/AccessMap", "hsdn/metar-taf", "mgoberfield/GIFTs",
         "openimis/openimis-be_py", "openimis/openimis-dist_dkr", "openimis/openimis-fe_js"]

res = {}
for nom, ruta in cuerpos.items():
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    a, b = V5.analiza(txt), V6.analiza(txt)
    res[nom] = {"v5_fam": a["familia_NOMBRADA"], "v5_concede": a["CONCEDE"],
                "v6_fam": b["familia_NOMBRADA"], "v6_concede": b["CONCEDE"],
                "bytes": b["bytes"], "titulo": b["titulo"], "v6_verbos": b["verbos"]}

sin_nombre_v5 = [n for n, r in res.items() if r["v5_concede"] and r["v5_fam"] is None]
sin_nombre_v6 = [n for n, r in res.items() if r["v6_concede"] and r["v6_fam"] is None]
# REGRESION de familia: nombraba X, ahora nombra Y != X  (None -> X no es regresion)
regres_fam = [(n, r["v5_fam"], r["v6_fam"]) for n, r in res.items()
              if r["v5_fam"] is not None and r["v5_fam"] != r["v6_fam"]]
# REGRESION de concesion: concedia y ya no
regres_con = [n for n, r in res.items() if r["v5_concede"] and not r["v6_concede"]]
nuevos_con = [n for n, r in res.items() if not r["v5_concede"] and r["v6_concede"]]
nc_nombrados = {n: res[n]["v6_fam"] for n in NC_ESPERADOS if n in res}

print("\n== `134-P1` RESIDUO «CONCEDE + familia None» ==")
print("  v5: %d     v6: %d     (bar sellado: por debajo de 8)" % (len(sin_nombre_v5), len(sin_nombre_v6)))
print("\n== las 4 NO COMERCIALES ==")
for n, f in sorted(nc_nombrados.items()):
    print("  %-50s -> %s" % (n[:50], f))
print("\n== REGRESIONES de familia: %d ==" % len(regres_fam))
for n, x, y in regres_fam: print("   🔴 %s: %s -> %s" % (n, x, y))
print("== REGRESIONES de concesion (concedia y ya no): %d ==" % len(regres_con))
for n in regres_con: print("   🔴", n)

print("\n== `134-P2` LOS 8 DEL AVISO CORTO ==")
f8 = {}
for slug in FSF_8:
    o, r = slug.split("/")
    hits = [n for n in res if n.lower().startswith((o + "_" + r).lower() + "__")]
    estado = []
    for h in sorted(hits):
        estado.append((h, res[h]["v5_concede"], res[h]["v6_concede"], res[h]["v6_fam"]))
    f8[slug] = estado
    concede6 = any(e[2] for e in estado)
    print("  %-38s cuerpos=%d  v5_concede=%s  v6_concede=%s  familia_v6=%s" % (
        slug, len(estado), any(e[1] for e in estado), concede6,
        sorted({str(e[3]) for e in estado if e[2]}) or sorted({str(e[3]) for e in estado})))

print("\n== cuerpos que PASAN a conceder con v6: %d ==" % len(nuevos_con))
for n in sorted(nuevos_con):
    print("   + %-58s %s" % (n[:58], res[n]["v6_fam"]))

print("\n== residuo v6, uno por uno ==")
for n in sorted(sin_nombre_v6):
    print("   · %-52s %6dB  %s" % (n[:52], res[n]["bytes"], res[n]["titulo"][:60]))

json.dump({"n_cuerpos": len(cuerpos),
           "residuo_v5": len(sin_nombre_v5), "residuo_v6": len(sin_nombre_v6),
           "residuo_v6_lista": sorted(sin_nombre_v6),
           "nc_nombrados": nc_nombrados,
           "regresiones_familia": regres_fam, "regresiones_concesion": regres_con,
           "nuevos_concede": sorted(nuevos_con),
           "fsf8": f8},
          open(os.path.join(AQUI, "pasada134_tabla.json"), "w"),
          ensure_ascii=False, indent=1)
