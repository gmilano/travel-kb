#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-P1` -- nominacion 1 de la 106: EL FILTRO DE RETENCION COMPUESTO (capa v seccion),
contra una clase negativa CONSTRUIDA que cumpla la obligacion 132. CERO RED.

El sello declara la dependencia ANTES de medir: el canal "seccion" se apoya en `pertenece()`
como SEMILLA POR SECCION (una seccion retiene si >= 1 de sus filas es ACEPTADA). Es culpabilidad
por vecindario, no un canal independiente de `pertenece()`; es independiente del LEXICO DE CAPA,
que es lo que se compara.

CONTROL POSITIVO DEL INSTRUMENTO (y es el fuerte): el lexico de capa se copia VERBATIM de
`pasada106_capas.py` y debe REPRODUCIR su cifra publicada, 106 de 670. Si no la reproduce, el
instrumento no es fiel y ningun veredicto suyo es legible.

`N_107`, la clase negativa CONSTRUIDA (obligacion 132, verificada EN CODIGO):
   agujas de FAMILIA DE LICENCIA, que no nombran ninguna capa del vertical --
   `Business Source License` (sonda de ESTA pasada) + `Elastic License 2.0` (sonda de la 106).
   Se exige CERO tokens compartidos con `VOCAB_PLANO`. Y se LEEN A MANO para excluir cualquier
   artefacto de viaje real que se haya colado (`106-M2` encontro 2 dentro de `C_86`).
"""
import re, json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, _norm

RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
F = "repos/foundations.md"

CAPAS = {
 "ruteo": ["routing","router","route planner","isochrone","osrm","valhalla","graphhopper",
           "motis","pgrouting","otp","opentripplanner","raptor","dijkstra","contraction hierarch",
           "turn-by-turn","navigation","wayfinding","multimodal","journey planner","matrix api"],
 "geo": ["osm","openstreetmap","geocod","geocoder","nominatim","photon","pelias","tile","tiles",
         "tileserver","mbtiles","pmtiles","gis","postgis","geojson","shapefile","gdal","proj4",
         "spatial","basemap","reverse geocoding","h3","geohash","overpass"],
 "normas_transporte": ["gtfs","gtfs-rt","netex","gbfs","siri","transxchange","transmodel",
                       "mobilitydata","transitland","trias","datex","otp graph","feed validator",
                       "realtime feed","vehicle position","trip update"],
 "documento": ["passport","mrz","icao 9303","barcode","pkpass","boarding pass","iata","bcbp",
               "evisa","e-visa","visa","emrtd","nfc passport","doc 9303","pdf417","aztec",
               "qr code","credential","verifiable credential","dtc","digital travel credential"],
 "pago": ["payment","psp","iso 20022","iso20022","pci","pci-dss","3ds","3-d secure","sca",
          "merchant of record","acquirer","tokenization","stripe","adyen","bsp","arc settlement",
          "ledger","double-entry","refund","chargeback","wallet","pix","open banking"],
 "pms_ota_gds": ["pms","property management system","channel manager","ota","gds","ndc","amadeus",
                 "sabre","travelport","galileo","opera pms","apaleo","mews","cloudbeds","hotelkey",
                 "booking engine","rate plan","availability","inventory distribution","crs",
                 "central reservation","revenue management","rms","hotelier"],
}
VOCAB_PLANO = {_norm(w) for v in CAPAS.values() for w in v}
CONTROL_POS = ["graphhopper/graphhopper","valhalla/valhalla","motis-project/motis",
               "komoot/photon","MobilityData/gbfs"]
NEG_CTRL = ["SwedbankAB/Swedbank", "mhnramesh/mhngroups", "ManojKumarPatnaik/Major-project-list"]

def _hay_b(palabras, txt):
    t = _norm(txt); out = []
    for w in palabras:
        w2 = _norm(w)
        if re.search(r'(?<![a-z0-9])' + re.escape(w2) + r'(?![a-z0-9])', t): out.append(w)
    return out

def capa_de(slug, desc):
    txt = (slug or "").replace("-", " ").replace("_", " ").replace("/", " ") + " " + (desc or "")
    hits = {c: _hay_b(v, txt) for c, v in CAPAS.items()}
    hits = {c: v for c, v in hits.items() if v}
    if not hits: return None, {}
    mejor = max(hits.items(), key=lambda kv: (len(kv[1]), -list(CAPAS).index(kv[0])))
    return mejor[0], hits

# ---------- CONTROLES, leidos ANTES de cualquier veredicto (104-D2) -----------------
print("=== CONTROLES del clasificador por capa")
ok = True
for s in CONTROL_POS:
    c, _ = capa_de(s, ""); print(f"  {'✅' if c else '🔴'} POSITIVO {s:<30} -> capa={c}"); ok &= bool(c)
for s in NEG_CTRL:
    c, _ = capa_de(s, ""); print(f"  {'✅' if not c else '🔴'} NEGATIVO {s:<30} -> capa={c}"); ok &= (c is None)
if not ok: sys.exit("🔴 ABORTA: controles del clasificador")

# ---------- denominador RE-DERIVADO del fichero vivo (obligacion 116) ---------------
lineas = open(F, encoding="utf-8").read().splitlines()
seccion, filas = None, {}
for l in lineas:
    if l.startswith("## "): seccion = l[3:].strip()
    if not l.startswith("|"): continue
    celdas = [c.strip() for c in l.strip().strip("|").split("|")]
    if not celdas: continue
    m = re.search(RX_SLUG, celdas[0])
    if not m:
        for c in celdas[1:3]:
            m = re.search(RX_SLUG, c)
            if m: break
    if not m: continue
    slug = m.group(1).rstrip('.,);:')
    desc = " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c) for c in celdas[1:])
    desc = re.sub(r'[*`]', ' ', desc)
    if slug not in filas or len(desc) > len(filas[slug]["desc"]):
        filas[slug] = {"desc": desc, "seccion": seccion}

rechaza = {s: v for s, v in filas.items() if not pertenece(s, v["desc"])[0]}
acepta  = {s: v for s, v in filas.items() if pertenece(s, v["desc"])[0]}
print(f"\n=== DENOMINADORES re-derivados (obligacion 116)")
print(f"    filas con slug: {len(filas)}  (sello: 824)   {'✅' if len(filas)==824 else '🔴 CAMBIO'}")
print(f"    RECHAZADAS:     {len(rechaza)} (sello: 670)  {'✅' if len(rechaza)==670 else '🔴 CAMBIO'}")

# ---------- CONTROL POSITIVO FUERTE: reproducir el 106 de la pasada 106 -------------
solo_capa = {s: capa_de(s, v["desc"])[0] for s, v in rechaza.items()}
solo_capa = {s: c for s, c in solo_capa.items() if c}
print(f"\n=== CONTROL POSITIVO FUERTE: capa sola = {len(solo_capa)} de {len(rechaza)}"
      f"  (la 106 publico 106)  {'✅ REPRODUCE' if len(solo_capa)==106 else '🔴 NO REPRODUCE'}")
if len(solo_capa) != 106:
    print("    🔴 el instrumento no es fiel al de la 106; su veredicto NO es legible")

# ---------- canal (b): LA SECCION, con `pertenece()` como semilla POR SECCION -------
sec_filas = collections.defaultdict(list)
for s, v in filas.items(): sec_filas[v["seccion"]].append(s)
sec_retiene = {sc: any(pertenece(s, filas[s]["desc"])[0] for s in ss) for sc, ss in sec_filas.items()}
n_sec_ret = sum(1 for v in sec_retiene.values() if v)
print(f"\n=== canal (b) LA SECCION: {len(sec_filas)} secciones, {n_sec_ret} RETIENEN "
      f"(>= 1 fila aceptada), {len(sec_filas)-n_sec_ret} no")

# ---------- `107-P1a`: el COMPUESTO ------------------------------------------------
comp, por_canal = {}, collections.Counter()
for s, v in rechaza.items():
    c = solo_capa.get(s); sr = sec_retiene.get(v["seccion"], False)
    if c or sr:
        canal = "capa+seccion" if (c and sr) else ("capa" if c else "seccion")
        comp[s] = {"capa": c, "seccion": v["seccion"], "canal": canal}
        por_canal[canal] += 1
tasa = len(comp)/len(rechaza)
print(f"\n=== `107-P1a` COMPUESTO recupera {len(comp)} de {len(rechaza)} = {tasa:.4f}")
print(f"    bar sellado: >= 0,30 ({int(0.30*len(rechaza))} filas). Falsador: < 0,30")
for k, n in por_canal.most_common(): print(f"      por {k:<14} {n}")
P1a = {"bar": ">= 0,30 de las rechazadas", "denominador": len(rechaza), "recuperadas": len(comp),
       "tasa": round(tasa, 4), "solo_capa": len(solo_capa), "por_canal": dict(por_canal),
       "secciones_que_retienen": n_sec_ret, "secciones_totales": len(sec_filas),
       "estado": "ACIERTO" if tasa >= 0.30 else "REFUTADA"}

# ---------- `107-P1c` GATE: N_107 independiente del INSTRUMENTO (obligacion 132) ----
print(f"\n=== `107-P1c` GATE -- obligacion 132 verificada EN CODIGO")
s107 = json.load(open("compose/pasada107_ruido_resultado.json", encoding="utf-8"))["sondas"]
s106 = json.load(open("compose/pasada106_ruido_resultado.json", encoding="utf-8"))["sondas"]
AGUJAS_N = {"Business Source License": s107, "Elastic License 2.0": s106}
gate_ok, N = True, {}
for aguja, sondas in AGUJAS_N.items():
    comparte = sorted({w for w in VOCAB_PLANO if re.search(r'(?<![a-z0-9])'+re.escape(w)+r'(?![a-z0-9])', _norm(aguja))})
    print(f"  {'✅ limpia' if not comparte else '🔴 CONTAMINADA'} aguja {aguja!r} -> comparte {comparte or '—'}")
    gate_ok &= not comparte
    for s in sondas:
        if s.get("aguja") != aguja: continue
        for r in s.get("no", []) + s.get("si", []):
            N[r["slug"]] = {"desc": r.get("desc") or "", "estrellas": r.get("estrellas"), "aguja": aguja}
print(f"  GATE {'✅ PASA' if gate_ok else '🔴 NO PASA => 107-P1b ILEGIBLE'} · |N_107| crudo = {len(N)}")
if not gate_ok: sys.exit("🔴 ABORTA: el gate de la obligacion 132 no pasa")

# ---------- `107-P1b`: FP sobre N_107 ----------------------------------------------
# 🔴 LIMITE ESTRUCTURAL DE MI PROPIO DISENO SELLADO, dicho aqui y no escondido:
#    el canal "seccion" es una propiedad DEL CORPUS, no del repositorio. Un candidato que no
#    esta en el fichero NO TIENE SECCION. Por eso sobre `N_107` solo es aplicable el canal CAPA.
#    => el compuesto sirve como filtro de RETENCION y NO como filtro de ADMISION. Ver `107-D1`.
VIAJE_REAL = set()   # se rellena leyendo a mano, abajo
fp = {s: capa_de(s, v["desc"])[0] for s, v in N.items()}
fp = {s: c for s, c in fp.items() if c}
print(f"\n=== `107-P1b` FP del canal CAPA sobre N_107: {len(fp)} de {len(N)} = {len(fp)/len(N):.4f}")
print(f"    bar sellado: <= 0,1875. Falsador: > 0,1875")
for s, c in sorted(fp.items()):
    print(f"      🔴 {s} -> capa={c} :: {N[s]['desc'][:85]}")
P1b = {"bar": "<= 0,1875", "denominador": len(N), "fp": len(fp),
       "tasa": round(len(fp)/len(N), 4), "detalle": {s: {"capa": c, "desc": N[s]["desc"]} for s, c in fp.items()},
       "estado": "ACIERTO" if len(fp)/len(N) <= 0.1875 else "REFUTADA",
       "🔴 LIMITE": ("sobre N_107 solo es aplicable el canal CAPA: la SECCION es una propiedad del "
                     "CORPUS y un candidato externo no la tiene. El compuesto es filtro de RETENCION, "
                     "no de ADMISION. Ver 107-D1.")}

json.dump({"107-P1a": P1a, "107-P1b": P1b, "gate_132": {"ok": gate_ok, "agujas": list(AGUJAS_N)},
           "denominador_filas": len(filas), "acepta": len(acepta), "rechaza": len(rechaza),
           "control_positivo_reproduce_106": len(solo_capa) == 106,
           "recuperadas_compuesto": comp, "N_107": N},
          open("compose/pasada107_retencion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_retencion.json")
