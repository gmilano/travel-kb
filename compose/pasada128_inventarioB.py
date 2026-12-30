#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 -- `128-P2`: el inventario B, construido sobre el DATO y no sobre el repo.

`Receta P127-1` dejo el hueco: valhalla, photon, osrm-backend, motis y navitia
NO EMPAQUETAN datos, asi que la obligacion ODbL no esta en ningun fichero de la KB.
Pregunta sellada: cuantos documentan DE QUE EXTRACTO se alimentan, y cuantos
nombran la LICENCIA de ese extracto.
"""
import os, sys, json, re
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import pasada128_estilos as E

REPOS = [
 ("valhalla/valhalla",                  ["README.md"]),
 ("komoot/photon",                      ["README.md"]),
 ("Project-OSRM/osrm-backend",          ["README.md"]),
 ("motis-project/motis",                ["README.md"]),
 ("hove-io/navitia",                    ["README.md"]),
 ("GIScience/openrouteservice",         ["README.md"]),
 ("headwaymaps/headway",                ["README.md"]),
 ("opentripplanner/OpenTripPlanner",    ["README.md"]),
]
RAMAS = ["master", "main", "dev-2.x"]

# NOMBRAR EL EXTRACTO: de que fuente de datos se alimenta
EXTRACTO = [
 ("OpenStreetMap", r'OpenStreetMap|\bOSM\b'),
 ("Geofabrik",     r'[Gg]eofabrik'),
 ("planet.osm",    r'planet\.osm|planet file|planet-latest'),
 ("GTFS",          r'\bGTFS\b'),
 ("Nominatim",     r'[Nn]ominatim'),
]
# NOMBRAR LA LICENCIA DEL EXTRACTO: la concesion que gobierna ese dato
LIC_EXTRACTO = [
 ("ODbL",            r'\bODbL\b|Open Database Licen[cs]e'),
 ("ODC",             r'\bODC-?(BY|ODbL)?\b'),
 ("OSM copyright",   r'openstreetmap\.org/copyright'),
 ("CC-BY-SA (datos)",r'CC[- ]BY[- ]SA'),
]

print("%-34s %-7s %-7s %-30s %s" % ("repo", "rama", "bytes", "EXTRACTO nombrado", "LICENCIA del extracto"))
print("-" * 118)
res = []
for slug, rutas in REPOS:
    txt = None
    for rama in RAMAS:
        for ruta in rutas:
            t, via = E.cuerpo(slug, rama, ruta)
            if t is not None and len(t.strip()) > 100:
                txt, rama_ok = t, rama; break
        if txt: break
    if txt is None:
        res.append({"slug": slug, "estado": "SIN_README"})
        print("%-34s 🔴 sin README en %d ramas" % (slug[:34], len(RAMAS))); continue
    ex  = [n for n, p in EXTRACTO if re.search(p, txt)]
    lic = [n for n, p in LIC_EXTRACTO if re.search(p, txt)]
    res.append({"slug": slug, "rama": rama_ok, "bytes": len(txt.encode()),
                "extracto_nombrado": ex, "licencia_del_extracto": lic})
    print("%-34s %-7s %-7d %-30s %s" % (
        slug[:34], rama_ok, len(txt.encode()), ", ".join(ex)[:30] or "—",
        ", ".join(lic) if lic else "🔴 NINGUNA"))

con = [r for r in res if r.get("extracto_nombrado")]
conlic = [r for r in res if r.get("licencia_del_extracto")]
print()
print("=== `128-P2` ===")
print("repos leidos: %d de %d" % (len([r for r in res if not r.get('estado')]), len(REPOS)))
print("nombran DE QUE EXTRACTO se alimentan: %d  (bar >= 5)" % len(con))
print("nombran la LICENCIA de ese extracto:  %d  (bar <= 2)" % len(conlic))
for r in conlic: print("   ✅ %s -> %s" % (r["slug"], r["licencia_del_extracto"]))
print()
print("🔴 EL HUECO, nominativo -- citan el dato y NO su concesion:")
for r in con:
    if not r.get("licencia_del_extracto"):
        print("   · %-34s %s" % (r["slug"], ", ".join(r["extracto_nombrado"])))

json.dump({"filas": res, "n_nombran_extracto": len(con),
           "n_nombran_licencia_extracto": len(conlic)},
          open(os.path.join(R, "pasada128_inventarioB.json"), "w"), indent=1, ensure_ascii=False)
