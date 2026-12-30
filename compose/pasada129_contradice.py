#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-P1`: clasificar las 89 celdas censadas.

CONCUERDA / CONTRADICE / NO_AFIRMA_LICENCIA, por instrumento y no a ojo.
La concesion LEIDA de los 21 slugs es CC0 (familia `CC0`, `v4_CONCEDE` true).

Una celda CONTRADICE si afirma una familia distinta de CC0 para ese slug SIN
marca de correccion. Marcas de correccion de esta KB: `⛔`, `~~tachado~~`, `→`.
Una celda con CC0 **mas** otra familia (doble licencia: spec CC0 + codigo
Apache) CONCUERDA: no niega la concesion leida, la completa.
Cero red.
"""
import os, json, re

R = os.path.dirname(os.path.abspath(__file__))
censo = json.load(open(os.path.join(R, "pasada129_censo.json"), encoding="utf-8"))

FAM = [("CC0",       r'CC0'),
       ("CC-BY",     r'CC[-\s]?BY'),
       ("MIT",       r'\bMIT\b'),
       ("Apache-2.0",r'Apache-?\s?2\.0'),
       ("BSD",       r'\bBSD\b'),
       ("ISC",       r'\bISC\b'),
       ("MPL-2.0",   r'MPL-?2\.0'),
       ("GPL",       r'\bA?GPL-?[23]'),
       ("LGPL",      r'\bLGPL'),
       ("ODbL",      r'ODbL'),
       ("Unlicense", r'Unlicense'),
       ("NOASSERTION", r'NOASSERTION'),
       ("SIN_CONCESION", r'sin concesi[oó]n|SIN CONCESI[OÓ]N|sin fichero'),
       ("PROPIETARIO", r'propietari[ao]|PROPIETARIO')]

def familias(t):
    return [n for n, p in FAM if re.search(p, t, re.I)]

MARCA_CORR = re.compile(r'⛔|~~|→|⟶|->')

out = {"filas": [], "resumen": {}}
cnt = {"CONCUERDA": 0, "CONTRADICE": 0, "NO_AFIRMA_LICENCIA": 0}
por_slug_contra = {}

for slug, ent in censo["slugs"].items():
    for r in ent["filas"]:
        cel = r["celda_licencia"]
        if not cel:
            v, fams, motivo = "NO_AFIRMA_LICENCIA", [], "sin celda de licencia detectable"
        else:
            fams = familias(cel)
            tiene_cc0 = "CC0" in fams
            ajenas = [f for f in fams
                      if f not in ("CC0", "Apache-2.0", "ODbL", "NOASSERTION")]
            # NOASSERTION se excluye: esta KB lo cita como FALSO NEGATIVO del badge,
            # no como afirmacion de licencia propia.
            if not fams:
                v, motivo = "NO_AFIRMA_LICENCIA", "celda sin token de familia"
            elif tiene_cc0 and not ajenas:
                v, motivo = "CONCUERDA", "afirma CC0" + (" + permisiva compatible" if "Apache-2.0" in fams else "")
            elif tiene_cc0 and ajenas:
                if MARCA_CORR.search(cel):
                    v, motivo = "CONCUERDA", "correccion explicita hacia CC0 (%s)" % ",".join(ajenas)
                else:
                    v, motivo = "CONTRADICE", "CC0 junto a %s sin marca de correccion" % ",".join(ajenas)
            else:
                if MARCA_CORR.search(cel):
                    v, motivo = "CONTRADICE", "familia ajena %s con marca pero SIN CC0" % ",".join(ajenas or fams)
                else:
                    v, motivo = "CONTRADICE", "afirma %s y NO CC0" % ",".join(ajenas or fams)
        cnt[v] += 1
        if v == "CONTRADICE":
            por_slug_contra[slug] = por_slug_contra.get(slug, 0) + 1
        out["filas"].append({"slug": slug, "fichero": r["fichero"], "linea": r["linea"],
                             "veredicto": v, "familias": fams, "motivo": motivo,
                             "celda": cel})

conc = sorted(por_slug_contra.items(), key=lambda x: -x[1])
out["resumen"] = {"total_filas": len(out["filas"]), **cnt,
                  "contradicciones_por_slug": dict(conc),
                  "n_slugs_con_contradiccion": len(conc),
                  "max_contradicciones_en_un_slug": conc[0][1] if conc else 0,
                  "slug_concentrador": conc[0][0] if conc else None}
json.dump(out, open(os.path.join(R, "pasada129_contradice.json"), "w",
                    encoding="utf-8"), indent=1, ensure_ascii=False)

print("=== 129-P1 ===")
for k in ("total_filas","CONCUERDA","CONTRADICE","NO_AFIRMA_LICENCIA"):
    print("  %-22s %d" % (k, out["resumen"][k]))
print("  slugs con contradiccion:", out["resumen"]["n_slugs_con_contradiccion"])
print("  concentrador:", out["resumen"]["slug_concentrador"],
      "con", out["resumen"]["max_contradicciones_en_un_slug"])
print("  reparto:", json.dumps(dict(conc), ensure_ascii=False))
print()
print("--- LAS CONTRADICCIONES, UNA POR UNA ---")
for f in out["filas"]:
    if f["veredicto"] == "CONTRADICE":
        print("%-42s %-24s:%-6d %s" % (f["slug"], f["fichero"], f["linea"], f["motivo"]))
        print("      %s" % (f["celda"] or "")[:200])
