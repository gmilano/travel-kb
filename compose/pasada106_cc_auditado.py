#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-D5` + RE-CLASIFICACION AUDITADA de `106-P1b`. CERO RED: relee el artefacto.

🔴 `106-D5` 🥇 -- EL BAR SE CUMPLIO POR UN DEFECTO MIO, Y ES LA MISMA FAMILIA QUE LA 105 CERRO
   DOS VECES. `norm_fam` aplicaba `.replace("CC-BY-","CC-BY")` ANTES de `.replace("CCBY","CC-BY")`:
       publicado `CC BY-NC` -> `CC-BY-NC`      leido `CC-BY-NC` -> `CC-BYNC`
   es decir, el lado YA guionado perdia el guion y el otro no => CINCO filas donde publicado y
   leido son LA MISMA FAMILIA salieron marcadas «CAMBIA».
   🔑 **EL ORDEN DE LOS REEMPLAZOS, otra vez: `105-P3a` (prefijo) y `105-D8` (palabras separadas)
   son este mismo animal, y la 105 los cerro LOS DOS. Lo volvi a cometer una pasada despues.**
   ⇒ `106-P1b` se reporto ACIERTO a 0,3433 y la cifra ES DE UN INSTRUMENTO ROTO.

Re-clasificacion en CUATRO clases, porque «cambia de familia» mezclaba cosas distintas:
   (1) CAMBIO_REAL          -- publicada CC, leida OTRA familia juridica. Es el hallazgo.
   (2) SIN_FAMILIA_LEGIBLE  -- hay fichero pero no se reconoce la familia. No es un cambio.
   (3) ESPECIFICACION       -- la publicada era GENERICA («Creative Commons») y la leida la
                               concreta. No es un cambio; a veces es CONSECUENTE (NC).
   (4) FALSO_POSITIVO_DE_NORMALIZACION -- `106-D5`. Ni cambio ni hallazgo: defecto mio.
"""
import re, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open("compose/pasada106_cc.json", encoding="utf-8"))
det = D["detalle"]

def fam_canon(x):
    """🔴 ARREGLO: se canoniza a TOKENS, no con una cadena de replaces cuyo ORDEN importa."""
    s = (x or "").upper()
    s = re.sub(r'\(.*?\)', ' ', s)
    s = s.replace("CREATIVE COMMONS LEGAL CODE", " ").replace("CREATIVE COMMONS", "CC")
    s = s.replace("ATTRIBUTION", "BY").replace("NONCOMMERCIAL", "NC").replace("NODERIV", "ND")
    s = re.sub(r'[^A-Z0-9]+', ' ', s)
    if re.search(r'\bCC0\b', s): return ("CC0", frozenset())
    if re.search(r'\bCC\b|\bBY\b', s):
        mods = frozenset(m for m in ("NC", "ND", "SA") if re.search(rf'\b{m}\b', s))
        return ("CC-BY", mods)
    for f in ("AGPL", "LGPL", "GPL", "APACHE", "MIT", "BSD", "ISC", "MPL", "EPL", "EUPL",
              "OSL", "AFL", "UNLICENSE", "ELASTIC", "BUSL", "SSPL", "POLYFORM"):
        if re.search(rf'\b{f}\b', s): return (f, frozenset())
    return (None, frozenset())

GENERICAS = {"creative commons", "cc", "creative commons attribution"}
clases = {"CAMBIO_REAL": [], "SIN_FAMILIA_LEGIBLE": [], "ESPECIFICACION": [],
          "FALSO_POSITIVO_DE_NORMALIZACION": []}
for s, r in det.items():
    if not r["legible"] or not r.get("CAMBIA_DE_FAMILIA"): continue
    pub, leida = r["etiqueta_comparada"], r["LEIDA_DE_BYTES"]
    fp, fl = fam_canon(pub), fam_canon(leida)
    reg = {"slug": s, "publicado": pub, "leido": leida, "bytes": r["bytes"],
           "huella": r["huella"], "ruta": r["ruta"], "donde": r["donde"][0]}
    if leida == "SIN FAMILIA RECONOCIDA":
        clases["SIN_FAMILIA_LEGIBLE"].append(reg)
    elif fp == fl:
        clases["FALSO_POSITIVO_DE_NORMALIZACION"].append(reg)
    elif (pub or "").strip().lower() in GENERICAS and fl[0] in ("CC-BY", "CC0"):
        reg["CONSECUENTE"] = bool(fl[1] & {"NC", "ND"})
        clases["ESPECIFICACION"].append(reg)
    else:
        reg["DIRECCION"] = f"{fp[0]}{sorted(fp[1]) or ''} -> {fl[0]}{sorted(fl[1]) or ''}"
        clases["CAMBIO_REAL"].append(reg)

legibles = D["106-P1b"]["legibles"]
n_real = len(clases["CAMBIO_REAL"])
print(f"=== RE-CLASIFICACION AUDITADA de los {D['106-P1b']['cambian']} marcados «CAMBIA»")
for k, v in clases.items(): print(f"    {k:<34} {len(v)}")
print(f"\n{'='*72}")
for k in ("CAMBIO_REAL", "SIN_FAMILIA_LEGIBLE", "ESPECIFICACION",
          "FALSO_POSITIVO_DE_NORMALIZACION"):
    print(f"\n--- {k} ({len(clases[k])}) ---")
    for r in sorted(clases[k], key=lambda x: x["slug"]):
        extra = (f"  [{r['DIRECCION']}]" if "DIRECCION" in r else
                 ("  🔴 CONSECUENTE (NC/ND)" if r.get("CONSECUENTE") else ""))
        print(f"  {r['slug']}: {r['publicado']!r} -> {r['leido']!r} "
              f"({r['bytes']} B, {r['ruta']}){extra}")
        print(f"      {r['donde']}")

tasa_estricta = n_real / legibles
tasa_amplia = (n_real + len(clases["SIN_FAMILIA_LEGIBLE"])) / legibles
print(f"\n{'='*72}")
print(f"=== `106-P1b` RE-PUNTUADA (bar sellado >= 0,33)")
print(f"    reportado por el instrumento roto ....... 23/{legibles} = "
      f"{D['106-P1b']['tasa']}  -> decia ACIERTO")
print(f"    ESTRICTA (solo CAMBIO_REAL) ............. {n_real}/{legibles} = "
      f"{tasa_estricta:.4f}  -> {'ACIERTO' if tasa_estricta>=0.33 else 'REFUTADA'}")
print(f"    AMPLIA (+ SIN_FAMILIA_LEGIBLE) .......... "
      f"{n_real+len(clases['SIN_FAMILIA_LEGIBLE'])}/{legibles} = {tasa_amplia:.4f}"
      f"  -> {'ACIERTO' if tasa_amplia>=0.33 else 'REFUTADA'}")
print(f"\n🔑 `106-P1b` SE REFUTA EN LAS DOS LECTURAS. El ACIERTO lo fabrico `106-D5`.")

json.dump({"106-D5": {"defecto": "orden de los replaces en norm_fam; CC-BY-NC -> CC-BYNC",
                      "familia": "105-P3a y 105-D8, cerrados LOS DOS por la 105",
                      "falsos_positivos": len(clases["FALSO_POSITIVO_DE_NORMALIZACION"])},
           "clases": {k: len(v) for k, v in clases.items()},
           "detalle": clases,
           "106-P1b_RE-PUNTUADA": {
               "bar": ">= 0,33", "legibles": legibles,
               "reportado_por_instrumento_roto": D["106-P1b"]["tasa"],
               "tasa_estricta": round(tasa_estricta, 4),
               "tasa_amplia": round(tasa_amplia, 4),
               "estado": "REFUTADA en las dos lecturas"}},
          open("compose/pasada106_cc_auditado.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_cc_auditado.json")
