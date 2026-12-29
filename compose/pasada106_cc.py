#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-P1` -- NOMINACION 1 DE LA 105: re-barrido de las familias CC sobre TODO el corpus
con el LECTOR EXTENDIDO. La licencia se LEE DEL FICHERO.

Bar sellado: `106-P1b` >= 0,33 de los legibles CAMBIAN de familia (= 1 de 3, la unica tasa
que la 105 midio). `106-P1a` DECLARADA VACIA de antemano (77 >> 25).

🔴 LA ETIQUETA PUBLICADA se extrae de LA MISMA LINEA donde vive el slug, y se dice como se
   extrae: `105-D4` enseno que esta magnitud vive en el ANCHO de la linea, no en un extractor
   estricto, asi que se captura la etiqueta CC *mas cercana* al slug en esa linea y se IMPRIME
   junto al veredicto para que cada cambio sea auditable a mano.
🔴 `105-D3`: NO se liga una cifra de bytes de la prosa con una huella. Los bytes que se
   comparan son los que DEVUELVE EL LECTOR, no los que la fila publica.
"""
import re, json, os, sys, collections, time
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada105_lector_extendido import lee

CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
RX_CC = re.compile(r'\bCC[ \-]?BY[ \-]?(?:NC|ND|SA)?(?:[ \-]?\d\.\d)?\b|\bCC0\b|Creative Commons'
                   r'(?:[ \-]Attribution)?', re.I)

# ---- recoleccion: slug -> etiquetas CC vistas en SU linea, con fichero:linea ----------
enc = collections.defaultdict(lambda: {"etiquetas": set(), "donde": []})
for f in CONT:
    for i, linea in enumerate(open(f, encoding="utf-8"), 1):
        if not RX_CC.search(linea): continue
        for s in re.findall(RX_SLUG, linea):
            s = s.rstrip('.,);:')
            et = {m.group(0).strip() for m in RX_CC.finditer(linea)}
            enc[s]["etiquetas"] |= et
            enc[s]["donde"].append(f"{f}:{i}")
slugs = sorted(enc)
print(f"=== `106-P1a` denominador: {len(slugs)} slugs distintos en lineas con etiqueta CC")
print(f"    ⚠️ DECLARADA VACIA ANTES DE MEDIR en el sobre: la cota publicada era >= 25 y "
      f"`106-M1` ya midio {len(slugs)}. NO se puntua como ACIERTO.\n")

def norm_fam(x):
    """Normaliza para COMPARAR familias, no para publicarlas."""
    x = (x or "").upper().replace(" ", "").replace("_", "")
    x = re.sub(r'\(.*?\)', '', x)
    x = x.replace("CREATIVECOMMONSATTRIBUTION", "CC-BY").replace("CC-BY-", "CC-BY")
    x = x.replace("CCBY", "CC-BY").replace("--", "-").strip("-")
    return x

res, cambios, ilegibles = {}, [], []
t0 = time.time()
for n, s in enumerate(slugs, 1):
    r = lee(s)
    fam = r.get("concesion")
    ets = sorted(enc[s]["etiquetas"])
    # etiqueta publicada mas especifica (NC/ND antes que BY pelado)
    pub = sorted(ets, key=lambda e: (-len(e), e))[0] if ets else None
    legible = fam not in (None, "SIN CONCESION LEGIBLE")
    cambio = None
    if legible and pub:
        a, b = norm_fam(pub), norm_fam(fam)
        cambio = not (a == b or a in b or b in a)
    res[s] = {"etiquetas_publicadas": ets, "etiqueta_comparada": pub,
              "LEIDA_DE_BYTES": fam, "bytes": r.get("bytes"), "huella": r.get("huella"),
              "ruta": r.get("ruta"), "sondas": r.get("sondas"),
              "bajo_guardia": r.get("bajo_guardia"), "ES_PUNTERO": r.get("ES_PUNTERO"),
              "legible": legible, "CAMBIA_DE_FAMILIA": cambio,
              "donde": enc[s]["donde"][:3]}
    if not legible: ilegibles.append(s)
    elif cambio: cambios.append(s)
    marca = "🔴 CAMBIA" if cambio else ("⬜ ilegible" if not legible else "✅ coincide")
    print(f"  [{n:>2}/{len(slugs)}] {marca} {s}")
    print(f"        publicado={pub!r} · leido={fam!r} ({r.get('bytes')} B, {r.get('ruta')}, "
          f"{r.get('sondas')} sondas)")

legibles = [s for s in slugs if res[s]["legible"]]
tasa = len(cambios) / len(legibles) if legibles else 0.0
print(f"\n{'='*70}")
print(f"=== `106-P1b` denominador LEGIBLE: {len(legibles)} de {len(slugs)}")
print(f"    CAMBIAN de familia: {len(cambios)} => tasa {tasa:.4f}")
print(f"    bar sellado: >= 0,33 (1 de 3, la unica tasa medida por la 105)")
print(f"    => `106-P1b` {'ACIERTO' if tasa >= 0.33 else 'REFUTADA'}")
nc = [s for s in legibles if re.search(r'NC|ND|NonCommercial|NoDeriv',
                                       res[s]["LEIDA_DE_BYTES"] or "", re.I)]
print(f"\n=== `106-P1c` filas publicadas con familia CC que resultan NO COMERCIALES: {len(nc)}")
for s in nc: print(f"      🔴 {s} -> {res[s]['LEIDA_DE_BYTES']} (publicado "
                   f"{res[s]['etiqueta_comparada']!r}) en {res[s]['donde'][0]}")
print(f"    => `106-P1c` {'ACIERTO' if len(nc) >= 1 else 'REFUTADA'}")
print(f"\n=== `106-P1d` sin concesion legible tras 36 sondas: {len(ilegibles)}")
for s in ilegibles[:14]: print(f"      ⬜ {s}")
print(f"    => `106-P1d` {'ACIERTO' if len(ilegibles) >= 1 else 'REFUTADA'}")
print(f"\n    (tiempo {time.time()-t0:.0f} s)")
print(f"\n--- LOS CAMBIOS, uno a uno, para auditoria a mano ---")
for s in cambios:
    r = res[s]
    print(f"  🔴 {s}: publicado {r['etiqueta_comparada']!r} -> LEIDO {r['LEIDA_DE_BYTES']!r} "
          f"({r['bytes']} B, {r['huella']}, {r['ruta']}) en {r['donde'][0]}")

json.dump({"106-P1a": {"bar": ">= 25", "medido": len(slugs), "estado": "VACIA_DECLARADA"},
           "106-P1b": {"bar": ">= 0,33", "legibles": len(legibles), "cambian": len(cambios),
                       "tasa": round(tasa, 4),
                       "estado": "ACIERTO" if tasa >= 0.33 else "REFUTADA",
                       "cambios": cambios},
           "106-P1c": {"no_comerciales": nc, "estado": "ACIERTO" if nc else "REFUTADA"},
           "106-P1d": {"ilegibles": ilegibles, "n": len(ilegibles),
                       "estado": "ACIERTO" if ilegibles else "REFUTADA"},
           "detalle": res},
          open("compose/pasada106_cc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_cc.json")
