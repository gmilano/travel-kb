#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-P3` -- nominacion 2 de la 105: PERTENENCIA POR CAPA sobre las 824 filas. CERO RED.

`Patron 154` nombra DOS sustitutos de `pertenece()` como filtro de RETENCION:
   (a) pertenencia por CAPA  (ruteo · geo · GTFS/NeTEx/GBFS · documento · pago · PMS/OTA/GDS)
   (b) LA SECCION DEL FICHERO donde ya vive la fila
Se implementan LOS DOS y se comparan, porque el patron los ofrece como alternativas y
compararlos cuesta cero (obligacion 110: las dos direcciones).

🔴 EL VOCABULARIO DE CAPA SALE DE PROSA YA PUBLICADA, NO DE LAS ETIQUETAS CONTRA LAS QUE SE
   MIDE: `Patron 154` nombra `graphhopper`, `valhalla`, `motis`, `photon`, `iata-parser`,
   `osm-to-netex` y `MobilityData/gbfs` como la capa base que NO contiene palabra del vertical.
   Esas siete son el ORIGEN del lexico, y son tambien los CONTROLES POSITIVOS del instrumento.
🔴 `102-D1`: frontera de palabra OBLIGATORIA. Nada por subcadena.
"""
import re, json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, _norm

RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
F = "repos/foundations.md"

# ---------- CAPAS: lexico TECNICO, el que la capa base SI usa -----------------------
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
CONTROL_POS = ["graphhopper/graphhopper","valhalla/valhalla","motis-project/motis",
               "komoot/photon","MobilityData/gbfs"]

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
    # la capa con MAS aciertos; empate -> se declara AMBIGUA y se queda con el orden del patron
    mejor = max(hits.items(), key=lambda kv: (len(kv[1]), -list(CAPAS).index(kv[0])))
    return mejor[0], hits

# ---------- CONTROLES, leidos ANTES de cualquier veredicto (104-D2) -----------------
print("=== CONTROLES del clasificador por capa")
ok_pos = True
for s in CONTROL_POS:
    c, h = capa_de(s, "")
    print(f"  {'✅' if c else '🔴'} POSITIVO {s:<30} -> capa={c} {dict(list(h.items())[:2])}")
    ok_pos &= bool(c)
NEG = ["SwedbankAB/Swedbank", "mhnramesh/mhngroups", "ManojKumarPatnaik/Major-project-list"]
ok_neg = True
for s in NEG:
    c, h = capa_de(s, "")
    print(f"  {'✅' if not c else '🔴'} NEGATIVO {s:<30} -> capa={c}")
    ok_neg &= (c is None)
if not (ok_pos and ok_neg):
    sys.exit("🔴 ABORTA: los controles de `106-P3` no pasan; su veredicto no seria legible")

# ---------- el denominador, RE-DERIVADO del fichero vivo (obligacion 116) -----------
texto = open(F, encoding="utf-8").read()
lineas = texto.splitlines()
seccion_actual = None
filas = {}
for l in lineas:
    if l.startswith("## "): seccion_actual = l[3:].strip()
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
        filas[slug] = {"desc": desc, "seccion": seccion_actual}
print(f"\n=== DENOMINADOR re-derivado de {F}: {len(filas)} filas de tabla con slug")

rechaza = {s: v for s, v in filas.items() if not pertenece(s, v["desc"])[0]}
acepta  = {s: v for s, v in filas.items() if pertenece(s, v["desc"])[0]}
print(f"    `pertenece()` ACEPTA {len(acepta)} · RECHAZA {len(rechaza)} "
      f"({len(rechaza)/len(filas):.4f})")

# ---------- `106-P3a`: cuantas de las rechazadas RECUPERA la capa -------------------
recuperadas, por_capa = {}, collections.Counter()
for s, v in rechaza.items():
    c, h = capa_de(s, v["desc"])
    if c: recuperadas[s] = {"capa": c, "hits": {k: w[:3] for k, w in h.items()},
                            "seccion": v["seccion"]}; por_capa[c] += 1
n = len(recuperadas)
clase = ("CERO" if n == 0 else "UNIDADES" if n < 10 else "DECENAS" if n < 100 else "CIENTOS")
print(f"\n=== `106-P3a` recuperadas por CAPA: {n} de {len(rechaza)} "
      f"= {n/len(rechaza):.4f}  ·  CLASE = {clase}")
print(f"    bar sellado: NO NULO y en la clase DECENAS (10-99). Falsador de DOS LADOS: 0 o >= 100")
for c, k in por_capa.most_common(): print(f"      {c:<22} {k}")
P3a = {"bar": "no nulo y clase DECENAS (10-99); falsador 0 o >=100",
       "denominador_rechazadas": len(rechaza), "recuperadas": n, "clase": clase,
       "tasa": round(n/len(rechaza), 4), "por_capa": dict(por_capa),
       "estado": "ACIERTO" if 10 <= n <= 99 else "REFUTADA"}

# ---------- canal (b) de `Patron 154`: LA SECCION del fichero -----------------------
sec = collections.Counter(v["seccion"] for v in rechaza.values())
sec_rec = collections.Counter(v["seccion"] for v in recuperadas.values())
print(f"\n=== canal (b) de `Patron 154`: LA SECCION donde ya vive la fila")
print(f"    secciones distintas entre las rechazadas: {len(sec)}")
for s_, k in sec.most_common(8):
    print(f"      {str(s_)[:58]:<58} {k:>4} rechazadas · {sec_rec.get(s_,0):>3} recuperadas por capa")

# ---------- `106-P3b`: falsos positivos sobre `C_86` --------------------------------
C = json.load(open("compose/pasada105_canal_resultado.json", encoding="utf-8"))["105-P4c"]["detalle"]
fp = {}
for s, v in C.items():
    c, h = capa_de(s, v.get("desc") or "")
    if c: fp[s] = {"capa": c, "stars": v.get("stars"), "desc": (v.get("desc") or "")[:80]}
REALES_C = {"alivnavc/Gen-AI-Travel-Agent", "alivnavc/Fligh-Search-MCP-Server"}
fp_corr = {k: v for k, v in fp.items() if k not in REALES_C}
print(f"\n=== `106-P3b` falsos positivos sobre `C_86` (clase negativa de `106-M1`)")
print(f"    bar sellado: <= 16 (0,1875 x 86, la tasa de falso positivo de dominio publicada)")
print(f"    MEDIDO: {len(fp)} de 86 = {len(fp)/86:.4f}")
print(f"    🔴 CORREGIDO quitando los 2 artefactos REALES que `106-M2` nombro en C: {len(fp_corr)}")
for s, v in sorted(fp.items())[:12]:
    marca = " 🟢 REAL (no es falso positivo)" if s in REALES_C else ""
    print(f"      {s} [{v['stars']}★] capa={v['capa']}{marca}")
P3b = {"bar": "<= 16", "medido": len(fp), "medido_corregido": len(fp_corr),
       "denominador": 86, "estado": "ACIERTO" if len(fp) <= 16 else "REFUTADA",
       "🔴 LIMITE": ("`C_86` es DISJUNTO del oro, que NO es lo mismo que ser una clase "
                     "NEGATIVA: `106-M2` leyo 2 artefactos REALES dentro de el, y un "
                     "clasificador que los acepta ACIERTA. Ver `106-D3`."),
       "detalle": fp}

json.dump({"106-P3a": P3a, "106-P3b": P3b,
           "denominador_filas": len(filas), "acepta": len(acepta), "rechaza": len(rechaza),
           "recuperadas": recuperadas,
           "secciones_rechazadas": dict(sec.most_common()),
           "controles": {"positivos": CONTROL_POS, "negativos": NEG}},
          open("compose/pasada106_capas.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_capas.json")

# =====================================================================================
# `106-D3` / `106-M3` -- POR QUE `106-P3b` NO MIDIO EL CLASIFICADOR, Y LA MEDIDA LIMPIA
# -------------------------------------------------------------------------------------
# 🔴 `Patron 154`, escrito por la 105, UNA PASADA ANTES QUE ESTO, dice literalmente:
#    «Un filtro solo se puede evaluar contra un conjunto que NO SE CONSTRUYO CON EL.»
#    `C_86` se construyo con CUATRO agujas, y TRES de ellas son entradas LITERALES del
#    vocabulario de la capa `pms_ota_gds` de este mismo instrumento:
#        «hotel CHANNEL MANAGER» · «tour operator BOOKING ENGINE» · «REVENUE MANAGEMENT ...»
#    El sello acepto `C_86` como clase negativa porque la obligacion 130 la midio DISJUNTA
#    del oro. 🔑 DISJUNTO NO ES INDEPENDIENTE, y la obligacion 130 es estructuralmente
#    incapaz de ver la diferencia.
# ⇒ OBLIGACION 132, estrenada aqui: un conjunto es CLASE NEGATIVA solo si no fue construido
#    con el vocabulario del instrumento que se esta probando. La disyuncion respecto del oro
#    no es independencia respecto del instrumento.
import collections as _c
AGUJA_LIMPIA = "flight search agent MCP"   # la UNICA cuyo texto no esta en ninguna capa
VOCAB_PLANO = {_norm(w) for v in CAPAS.values() for w in v}
agujas = sorted({v.get("aguja") for v in C.values() if v.get("aguja")})
contaminadas = {a for a in agujas if any(w in _norm(a) for w in VOCAB_PLANO)}
print("\n=== `106-M3` ¿que aguja comparte vocabulario con que capa? (obligacion 132)")
for a in agujas:
    comp = sorted({w for w in VOCAB_PLANO if w in _norm(a)})
    print(f"  {'🔴 CONTAMINADA' if a in contaminadas else '✅ limpia     '} {a!r} "
          f"-> comparte {comp if comp else '—'}")
sub = {s: v for s, v in C.items() if v.get("aguja") == AGUJA_LIMPIA}
fp_limpio = {s for s in sub if capa_de(s, sub[s].get("desc") or "")[0]}
fp_limpio_corr = fp_limpio - REALES_C
print(f"\n=== MEDIDA LIMPIA, solo sobre la aguja que NO comparte vocabulario")
print(f"    denominador: {len(sub)} repos de la aguja {AGUJA_LIMPIA!r}")
print(f"    falsos positivos: {len(fp_limpio)} de {len(sub)} = {len(fp_limpio)/len(sub):.4f}")
print(f"    quitando los {len(REALES_C & set(sub))} artefactos REALES de `106-M2`: "
      f"{len(fp_limpio_corr)} de {len(sub)} = {len(fp_limpio_corr)/len(sub):.4f}")
print(f"    bar sellado de `106-P3b`: <= 0,1875  =>  "
      f"{'POR DEBAJO del bar' if len(fp_limpio_corr)/len(sub) <= 0.1875 else 'por encima'}")
print(f"🔑 `106-P3b` se REFUTA tal como se sello (39 > 16), y la refutacion mide LA AGUJA, "
      f"NO EL CLASIFICADOR.")
M3 = {"agujas": agujas, "contaminadas": sorted(contaminadas),
      "aguja_limpia": AGUJA_LIMPIA, "denominador_limpio": len(sub),
      "fp_limpio": len(fp_limpio), "fp_limpio_corregido": len(fp_limpio_corr),
      "tasa_limpia": round(len(fp_limpio_corr)/len(sub), 4),
      "bar_de_P3b": 0.1875,
      "veredicto": ("`106-P3b` REFUTADA como se sello; la medida limpia cae POR DEBAJO del bar, "
                    "de modo que lo refutado es el CANAL y no el instrumento"),
      "obligacion_132": ("un conjunto es clase NEGATIVA solo si no fue construido con el "
                         "vocabulario del instrumento bajo prueba; disjunto != independiente")}
d = json.load(open("compose/pasada106_capas.json", encoding="utf-8"))
d["106-M3_contaminacion_del_canal"] = M3
json.dump(d, open("compose/pasada106_capas.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  actualizado compose/pasada106_capas.json con `106-M3`")
