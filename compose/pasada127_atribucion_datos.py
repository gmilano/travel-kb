#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- `127-P3`: ¿cuantas filas traen obligaciones de ATRIBUCION
DE DATOS que ninguna celda de licencia de esta KB recoge?

Nominacion 3: `liketrek/TREK` es AGPL-3.0 **y ademas** debe atribuir geoBoundaries.
Esta KB publica una lista de licencias de CODIGO y NO tiene la de ATRIBUCIONES DE DATOS.
Son dos entregables de compliance y solo se publica uno.

Bar sellado: >= 2 filas NUEVAS ademas de TREK.
"""
import subprocess, sys, os, json, re

R = os.path.dirname(os.path.abspath(__file__))

# Ficheros donde vive una obligacion de datos (NO son ficheros de licencia de codigo)
RUTAS = ["NOTICE", "NOTICE.md", "NOTICE.txt", "ATTRIBUTION", "ATTRIBUTION.md",
         "ATTRIBUTIONS.md", "CREDITS", "CREDITS.md", "DATA_LICENSE",
         "DATA_LICENSE.md", "data/LICENSE", "LICENSE.data", "THIRD_PARTY_LICENSES",
         "THIRD-PARTY-NOTICES.txt", "COPYRIGHT"]

# Senales de una obligacion sobre DATOS (no sobre codigo)
DATOS = [
 ("OpenStreetMap", r'OpenStreetMap|OSM contributors|\bODbL\b|Open Database Licen[cs]e'),
 ("geoBoundaries", r'geoBoundaries'),
 ("Natural Earth", r'Natural Earth'),
 ("GTFS/transit feed", r'GTFS|transit feed|GTFS-RT'),
 ("Creative Commons sobre datos", r'Attribution 4\.0|Attribution-ShareAlike|CC BY|CC-BY'),
 ("Who's On First / Geonames", r"Who'?s On First|GeoNames|geonames"),
 ("Wikidata/Wikipedia", r'Wikidata|Wikipedia'),
 ("NaPTAN/Ordnance Survey", r'NaPTAN|Ordnance Survey'),
]
# Verbo de OBLIGACION (debe atribuir), no de concesion
OBLIGA = [
 ("«must attribute» / «attribution required»",
  r'must (be )?attribut|attribution is required|requires attribution|'
  r'you must give|must credit|debe atribuir'),
 ("«© OpenStreetMap contributors»", r'©\s*OpenStreetMap|\(c\)\s*OpenStreetMap'),
 ("«share-alike» sobre datos", r'ShareAlike|share-alike'),
 ("ODbL §4.2/§4.3: «keep intact … notices» / «must include the notices»",
  r'[Kk]eep intact any copyright or Database Right notices|must include the notices|any Derivative Database.{0,120}notice'),
]

SLUGS = [
 ("liketrek/TREK", ["main"]),                       # control POSITIVO conocido
 ("headwaymaps/headway", ["main"]),
 ("hove-io/navitia", ["dev"]),
 ("GIScience/openrouteservice", ["main"]),
 ("opentripplanner/OpenTripPlanner", ["dev-2.x"]),
 ("Project-OSRM/osrm-backend", ["master"]),
 ("komoot/photon", ["master"]),
 ("valhalla/valhalla", ["master"]),
 ("motis-project/motis", ["master"]),
 ("jpatokal/openflights", ["master"]),
 ("OneBusAway/onebusaway-application-modules", ["main"]),
 ("enroute-mobi/ara", ["master"]),
 ("TelivityAI/haip", ["main"]),                     # control NEGATIVO esperado (modelos, no datos geo)
 ("embabel/tripper", ["main"]),                     # candidato NUEVO de esta pasada
]


def raw(slug, rama, ruta):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, ruta)
    r = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True)
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2 or p[1].strip() != "200":
        return None
    return p[0] if len(p[0].strip()) >= 20 else None


res, con_obligacion = [], []
print("%-46s %-22s %-7s %s" % ("slug", "fichero", "bytes", "senales de DATOS"))
print("-" * 118)
for slug, ramas in SLUGS:
    hallado = False
    for rama in ramas:
        for ruta in RUTAS:
            cuerpo = raw(slug, rama, ruta)
            if cuerpo is None:
                continue
            d = [n for n, p in DATOS if re.search(p, cuerpo, re.I)]
            o = [n for n, p in OBLIGA if re.search(p, cuerpo, re.I)]
            if not d:
                continue
            hallado = True
            fila = {"slug": slug, "rama": rama, "fichero": ruta,
                    "bytes": len(cuerpo.encode()), "datos": d, "obliga": o}
            res.append(fila)
            if d and o:
                con_obligacion.append(fila)
            print("%-46s %-22s %-7d %s%s" % (
                slug[:46], ruta, len(cuerpo.encode()), ", ".join(d)[:52],
                "  ⇒ OBLIGA" if o else ""))
    if not hallado:
        print("%-46s %-22s %-7s %s" % (slug[:46], "-", "-", "sin SENAL de datos (el fichero puede existir)"))

nuevas = sorted({f["slug"] for f in con_obligacion} - {"liketrek/TREK"})
out = {"slugs_barridos": len(SLUGS), "ficheros_con_senal_de_datos": len(res),
       "filas_con_OBLIGACION": len(con_obligacion),
       "slugs_con_OBLIGACION": sorted({f["slug"] for f in con_obligacion}),
       "NUEVAS_ademas_de_TREK": nuevas, "n_NUEVAS": len(nuevas),
       "detalle": res}
print()
print("slugs con OBLIGACION de atribucion de DATOS: %s" % out["slugs_con_OBLIGACION"])
print("NUEVAS ademas de TREK: %d -> %s" % (out["n_NUEVAS"], nuevas))
json.dump(out, open(os.path.join(R, "pasada127_atribucion_datos.json"), "w"),
          ensure_ascii=False, indent=1)
