#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P3` — nominacion 3 de la 143 (`Patron 302` / `Receta P143-2`). CERO RED.

La 143 conto 449 apariciones en celda de familias que el vocabulario heredado `V_141` no ve.
Lo que NO midio es cuantas de esas apariciones caen en una celda cuyo conjunto `FAM(V_141)`
es VACIO — que es donde el sesgo hace dano: ahi el instrumento dice «no nombra familia»
cuando la celda SI nombra una, la de la capa de datos de travel.

`EXTRA` se copia LITERAL de vocab143.py y `V_141` LITERAL de fam143.py.
"""
import re, sys, json, collections
sys.path.insert(0, "compose/code/p143-caducidad")
import fam143 as F

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

EXTRA = (r'CC0(?:-1\.0)?|CC[- ]?BY(?:-NC)?(?:-ND)?(?:[- ]?[34]\.0)?|EUPL-?1\.2|UPL-?1\.0|'
         r'Sustainable Use License|BSL|OpenStreetMap|ODC-?BY|PDDL|Unlicense|Zlib|'
         r'Artistic-?2\.0|LGPL-?2\.1|GPL-?2\.0|MPL-?1\.1|CDDL|WTFPL|BSD-?4-Clause')

re_extra = re.compile(r'\b(' + EXTRA + r')\b', re.I)
re_v141 = re.compile(r'\b(' + F.V_141 + r')\b', re.I)

def main():
    apariciones = []
    for f in DELIV:
        for i, ln in enumerate(open(f, encoding="utf-8"), 1):
            if not ln.lstrip().startswith("|"):
                continue
            ms = list(re_extra.finditer(ln))
            if not ms:
                continue
            v141 = set(x.group(0).upper() for x in re_v141.finditer(ln))
            for m in ms:
                apariciones.append({"f": f, "i": i, "tok": m.group(0).upper(),
                                    "v141": sorted(v141), "linea": ln.rstrip()})

    print("=== CONTROL DE REPRODUCCION DEL 449 (antes del veredicto) ===")
    print(f"   apariciones en celda que `V_141` no ve : {len(apariciones)}   (la 143 publico 449)")
    repro = len(apariciones) == 449
    print(f"   {'OK  reproduce el 449' if repro else '🔴 NO reproduce el 449 — se puntua contra el denominador REPRODUCIDO, como sella el sobre'}")
    cnt = collections.Counter(a["tok"] for a in apariciones)
    for k, v in cnt.most_common(8):
        print(f"      {k:22s} {v:5d}")
    print()

    # ---- CONTROLES por la MISMA ruta de codigo (Patron 304) ----
    print("=== CONTROLES DE `144-P3` ===")
    ok = 0
    c1 = (not re_v141.search("| x | **CC0-1.0** | feed GTFS |")) and bool(re_extra.search("| x | **CC0-1.0** | feed GTFS |"))
    print(f"POS  celda solo-CC0: V_141 vacio y EXTRA casa          = {c1}   (esperado True)"); ok += int(c1)
    c2 = bool(re_v141.search("| x | **MIT** y datos **CC-BY-4.0** |"))
    print(f"NEG  celda con MIT + CC-BY: V_141 NO esta vacio        = {c2}   (esperado True)"); ok += int(c2)
    c3 = not re_extra.search("| x | **MIT** | nada de capa de datos |")
    print(f"NEG  celda sin capa de datos: EXTRA no casa            = {c3}   (esperado True)"); ok += int(c3)
    c4 = bool(re_extra.search("| x | **CC BY 4.0** (con espacio) |"))
    print(f"POS  la variante CON ESPACIO si casa                   = {c4}   (esperado True)"); ok += int(c4)
    print(f"CONTROLES: {ok}/4")
    if ok != 4:
        print("🔴 CONTROLES NO PASAN — no se publica numero"); sys.exit(1)
    print()

    vacias = [a for a in apariciones if not a["v141"]]
    print("=== `144-P3` MEDIDO ===")
    print("   (sellado: 162 de 449 · ACIERTO [120,205] · REFUTADA [0,119] y [206,449])")
    print(f"   apariciones en celda con `FAM(V_141)` VACIO : {len(vacias)}   <-- LA COTA")
    print(f"   apariciones en celda que SI nombra familia  : {len(apariciones) - len(vacias)}")
    pct = 100.0 * len(vacias) / len(apariciones)
    print(f"   = {pct:.1f} % de las apariciones de la capa de datos son INVISIBLES al instrumento")
    print()
    print("   reparto por token de las INVISIBLES:")
    for k, v in collections.Counter(a["tok"] for a in vacias).most_common(10):
        print(f"      {k:22s} {v:5d}")
    print()
    print("   reparto por fichero:")
    for k, v in collections.Counter(a["f"] for a in vacias).most_common():
        print(f"      {k:28s} {v:5d}")
    print()
    print("=== 10 CELDAS VACIAS CITADAS (fichero:linea) ===")
    vistas, n = set(), 0
    for a in vacias:
        key = (a["f"], a["i"])
        if key in vistas:
            continue
        vistas.add(key); n += 1
        if n > 10:
            break
        print(f"   {a['f']}:{a['i']}  familia que V_141 no ve = {a['tok']}")
        print(f"      {a['linea'].strip()[:175]}")

    json.dump({"apariciones": len(apariciones), "reproduce_449": repro,
               "cota_144_P3": len(vacias), "pct": round(pct, 1),
               "por_token_invisibles": dict(collections.Counter(a["tok"] for a in vacias)),
               "por_fichero_invisibles": dict(collections.Counter(a["f"] for a in vacias)),
               "controles": f"{ok}/4",
               "celdas_vacias": sorted({f"{a['f']}:{a['i']}" for a in vacias})},
              open("compose/code/p144-pertenencia/vocab144.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
