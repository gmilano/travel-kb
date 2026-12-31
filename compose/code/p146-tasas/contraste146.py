#!/usr/bin/env python3
"""Pasada 146 - `146-P2`, mitad de contraste. CERO RED (lee la sonda ya hecha).
Re-deriva la celda de cada slug POR CONTENIDO (`145-D3`: las refs de la 145 ya caducaron)
y contrasta la familia DECLARADA en la celda con la familia LEIDA EN BYTES.
"""
import json, re, os, csv
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
D = "compose/code/p146-tasas"
DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# familia LEIDA EN BYTES esta pasada (de sonda146.tsv + lectura de los cuerpos)
LEIDA = {
 "stayingapi/airbnb-api": ("MIT", "main/LICENSE", 1067),
 "caiyunapp/mcp-caiyun-weather": ("MIT", "main/LICENSE", 1099),
 "ano-kuhanathan/eurostat-mcp": ("MIT", "main/LICENSE", 1056),
 "cyanheads/eurostat-mcp-server": ("Apache-2.0", "main/LICENSE", 11317),
 "Aryan-Jhaveri/mcp-statcan": ("MIT", "main/LICENSE", 1070),
 "cyanheads/oecd-mcp-server": ("Apache-2.0", "main/LICENSE", 11317),
 "cyanheads/imf-mcp-server": ("Apache-2.0", "main/LICENSE", 11317),
 "markchweya/sdmx-data-mcp": ("Apache-2.0", "main/LICENSE", 880),
 "gmb-eudi/go-eudi-rpcert": ("MIT", "develop/LICENSE", 1083),
 "hove-io/navitia": ("AGPL-3.0", "dev/COPYING", 34520),
 "OFA-Sys/Chinese-CLIP": ("MIT", "master/MIT-LICENSE.txt", 1264),
 "cquest/aixmParser": ("WTFPL-2.0", "master/LICENSE.txt", 484),
 "MobilityData/gbfs-json-schema": ("Apache-2.0", "master/LICENSE", 11358),
 "google/transit": ("Apache-2.0", "master/LICENSE", 11328),
 "ClickHouse/adsb.exposed": ("CC (por cuerpo)", "main/LICENSE", 16696),
 "nabeelio/phpvms": ("BSD-3-Clause", "main/LICENSE", 1508),
 "openscope/openscope": ("MIT", "develop/LICENSE.md", 1184),
 "darkrei08/cron-alloggiati-web": ("AGPL-3.0", "dev/LICENSE", 34523),
 "apache/ofbiz": ("Apache-2.0", "trunk/LICENSE", 13759),
 "krayin/laravel-crm": ("MIT", "2.2/LICENSE", 1078),
 # sin fichero de concesion en 20 grafias, con el canal donde SI declara:
 "KDE/itinerary": ("Apache-2.0 + CC0-1.0 + BSD-3-Clause (REUSE)", "master/LICENSES/ + REUSE.toml", 0),
 "camunda/camunda": ("Camunda License 1.0 (FUENTE DISPONIBLE) + partes Apache-2.0", "README -> licenses/", 0),
 "opentraveldata/opentraveldata": ("CC-BY-4.0 (DATO)", "README", 0),
 "kat-djc/aphis-inspection-citations-flags": ("MIT (codigo) + CC-BY-SA-4.0 (datos) + dominio publico (informes)", "README", 0),
 "lob3l/DatiAlloggiatiWeb": ("NADA EN NINGUN CANAL", "-", 0),
 "melodyne/laf-server": ("NADA EN NINGUN CANAL", "-", 0),
}
FAM = re.compile(r"\b(MIT|Apache-?2\.?0|AGPL-?3\.0|LGPL[\w.-]*|GPL-?3\.0|GPL-?2\.0|BSD-?3-?Clause|BSD|WTFPL|MPL-?2\.0|EUPL[\w.-]*|CC0-?1\.0|CC-?BY-?SA-?4\.0|CC-?BY-?4\.0|Camunda License)\b", re.I)
NOLEIDA = re.compile(r"no le[ií]da|sin determinar|insignia no le|spdx = null|NOASSERTION|badge", re.I)

lineas = {f: open(f, encoding="utf-8").read().split("\n") for f in DELIV}
res = []
for slug, (fam_leida, ruta, nb) in sorted(LEIDA.items()):
    celdas = []
    for f in DELIV:
        for n, t in enumerate(lineas[f], 1):
            if not t.lstrip().startswith("|"):
                continue
            if re.search(r"github\.com/" + re.escape(slug) + r"(?![A-Za-z0-9._-])", t):
                decl = sorted({m.group(0) for m in FAM.finditer(t)})
                celdas.append({"ref": f"{f}:{n}", "declara": decl,
                               "dice_no_leida": bool(NOLEIDA.search(t)), "texto": t.strip()[:200]})
    # veredicto por slug
    todas = sorted({d for c in celdas for d in c["declara"]})
    base = fam_leida.split()[0].replace("-2.0", "").replace("-3.0", "")
    def norm(x): return re.sub(r"[^a-z0-9]", "", x.lower())
    coincide = any(norm(base) in norm(d) or norm(d) in norm(fam_leida) for d in todas) if todas else None
    if not celdas:
        v = "SIN CELDA EN ENTREGABLES"
    elif not todas:
        v = "LA CELDA NO DECLARA FAMILIA"
    elif coincide:
        v = "CONFIRMA"
    else:
        v = "🔴 CONTRADICE"
    res.append({"slug": slug, "familia_leida": fam_leida, "ruta": ruta, "bytes": nb,
                "celdas": len(celdas), "declara_en_celdas": todas, "veredicto": v,
                "detalle": celdas[:4]})

from collections import Counter
cnt = Counter(r["veredicto"] for r in res)
out = {"n": len(res), "veredictos": dict(cnt), "filas": res}
json.dump(out, open(D + "/contraste146.json", "w"), ensure_ascii=False, indent=1)
print("=== `146-P2` CONTRASTE: celda DECLARADA vs bytes LEIDOS ===")
for r in res:
    print(f"  {r['veredicto']:28} {r['slug']:44} leida={r['familia_leida'][:34]:36} celda={r['declara_en_celdas']}")
print(f"\n{dict(cnt)}")
