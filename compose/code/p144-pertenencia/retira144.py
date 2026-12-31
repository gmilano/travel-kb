#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P2` — nominacion 2 de la 143 (`Patron 294`). CERO RED.
ENUMERA y CLASIFICA las celdas de clase B. No edita: imprime la lista a editar.

R3 se copia LITERAL de `clase143.py` (lo que el sobre sella). Una version MAS ANCHA se
corre al lado y NO se usa para la cota: un instrumento mas ancho que su regla sellada es
`89-D5` de `retail` y aqui se declara en vez de repetirse.

Clasificacion nueva de esta pasada, y es la que evita destruir el registro:
  VIVA      -- la celda AFIRMA la ausencia hoy: es la que hay que retirar.
  REGISTRO  -- la fila CITA una ausencia (tabla de auditoria con `fichero:linea` en la 1a
               columna, o nota de correccion que entrecomilla el veredicto viejo). Retirarla
               BORRARIA LA PRUEBA de que la correccion se hizo. NO se retira.
  AMBIGUA   -- dos o mas slugs en la linea (R2 / `143-D6`). No se retira.
"""
import re, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs","topics","search","features","apps","settings","about","pricing",
           "collections","sponsors","login","marketplace"}
# R3 LITERAL de clase143.py
AUS = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                 r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                 r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)
# la version ANCHA, declarada y NO usada para la cota
AUS_ANCHA = re.compile(AUS.pattern + r'|sin\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)|'
                       r'SIN concesi[oó]n|no\s+hay\s+fichero', re.I)
# fila de AUDITORIA: la primera celda es una referencia `fichero.md:NNN`
AUDIT = re.compile(r'^\s*\|\s*`?[\w/.-]+\.md:\d+`?\s*\|')
# nota de CORRECCION: la fila entrecomilla/califica el veredicto viejo
CORREC = re.compile(r'corregid[oa]\s+desde|«[^»]*(sin concesi|SIN LICENCIA)[^»]*»|'
                    r'\*«[^»]*sin\s+licencia[^»]*»\*|lo\s+CORRIGE|ya\s+no\s+afirma', re.I)

CLASE_B = {
    "mgoberfield/GIFTs":          ("GPL-3.0-or-later", "pasadas 97 y 117, `COPYING@master` 32.473 B"),
    "MobilityData/gbfs":          ("CC-BY-3.0",        "pasadas 97 y 117, `LICENSE@master` 19.467 B"),
    "bgyuds72/haji-umroh":        ("MIT",              "pasada 117, `license.txt` minuscula, 1.114 B"),
    "iUltimateLP/ArduinoIBIS":    ("MIT",              "pasada 117, `LICENSE@main` 1.073 B"),
    "jvde-github/AIS-catcher":    ("GPL-3.0",          "pasada 76, `LICENSE@main` 35.149 B"),
    "Badfishdivers/dchq-core":    ("MIT",              "`MIT-LICENSE@master` 1.052 B, sha12 `0fc34b7d2e58`"),
    "pedrordgs/RailML-Utilities": ("MIT",              "`LICENSE@master` 1.072 B"),
    "wmo-im/BUFR4":               ("MIT",              "`LICENSE.md@master` 1.083 B"),
    "alibaba-flyai/flyai-skill":  (None,               "EXCLUIDO por `143-D6`: la celda es de `yealexchen/flyai`"),
}

def slugs_de(l):
    out = []
    for o, r in SLUG.findall(l):
        if o.lower() in NO_REPO:
            continue
        out.append(f"{o}/{r[:-4] if r.endswith('.git') else r}")
    return list(dict.fromkeys(out))

enc = collections.defaultdict(list)
for f in DELIV:
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        if not l.lstrip().startswith("|"):
            continue
        ss = slugs_de(l)
        hit_sello = bool(AUS.search(l)); hit_ancho = bool(AUS_ANCHA.search(l))
        for s in ss:
            if s in CLASE_B and hit_ancho:
                enc[s].append({"f": f, "i": i, "n": len(ss), "linea": l.rstrip(),
                               "sello": hit_sello, "ancho": hit_ancho,
                               "audit": bool(AUDIT.match(l)), "correc": bool(CORREC.search(l))})

print("=== CONTROLES DE CLASIFICACION (misma ruta de codigo, antes del veredicto) ===")
ok = 0
c = [("| `agents/top.md:7062` | [x](https://github.com/a/b) | `SIN CONCESIÓN` | **None** | y |", "AUDIT", True),
     ("| [x](https://github.com/a/b) | sin concesión | ✅ **MIT** | restrictiva |", "AUDIT", False),
     ("| [x](https://github.com/a/b) | 🥇 **`CC-BY-3.0`** — *corregido desde «fichero sin concesión legible»* | 933 |", "CORREC", True),
     ("| [x](https://github.com/a/b) | sin concesión | ✅ **MIT** | restrictiva |", "CORREC", False)]
for t, k, esp in c:
    got = bool(AUDIT.match(t)) if k == "AUDIT" else bool(CORREC.search(t))
    print(f"   {'OK ' if got == esp else '🔴 '} {k:7s} esperado={esp} medido={got}")
    ok += int(got == esp)
print(f"CONTROLES: {ok}/4\n")

res, tot = collections.Counter(), 0
plan = []
print("=== CELDAS DE CLASE B, CLASIFICADAS ===\n")
for s, (fam, nota) in CLASE_B.items():
    cs = enc.get(s, [])
    print(f"--- {s}  ->  {fam or 'N/A'}  ({nota})   [{len(cs)} celdas]")
    for x in cs:
        tot += 1
        if x["n"] != 1:
            k = "AMBIGUA"
        elif x["audit"] or x["correc"]:
            k = "REGISTRO"
        elif fam is None:
            k = "AMBIGUA"
        else:
            k = "VIVA"
        res[k] += 1
        sel = "" if x["sello"] else "  (solo la AUS ANCHA la ve — NO cuenta para la cota)"
        print(f"      [{k:8s}] {x['f']}:{x['i']}  slugs={x['n']}{sel}")
        print(f"                 {x['linea'].strip()[:175]}")
        if k == "VIVA" and x["sello"]:
            plan.append({"f": x["f"], "i": x["i"], "slug": s, "fam": fam, "linea": x["linea"]})
    print()

print(f"=== TOTAL {tot} celdas · " + " · ".join(f"{k}={v}" for k, v in res.most_common()) + " ===")
print(f"=== A RETIRAR (VIVA y vista por la AUS SELLADA): {len(plan)} ===")
for p in plan:
    print(f"   {p['f']}:{p['i']}  {p['slug']} -> {p['fam']}")
json.dump({"clasificacion": dict(res), "total": tot, "plan": plan,
           "controles": f"{ok}/4"},
          open("compose/code/p144-pertenencia/retira144.json", "w"), indent=1, ensure_ascii=False)
