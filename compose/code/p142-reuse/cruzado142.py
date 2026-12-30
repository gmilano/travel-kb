#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CENSO (no es una cota sellada: no se puntua) — la clase de contradiccion a la que la regla
de `141-P1` es CIEGA POR CONSTRUCCION.

`141-P1` definio: dos celdas del mismo slug se contradicen si y solo si AMBOS conjuntos de
familias son NO VACIOS y su interseccion es vacia. Una celda que dice «sin licencia» tiene el
conjunto VACIO -> el par (ausencia, familia) NUNCA puede contarse. Esta es exactamente la clase
que `142-P1` acaba de encontrar a mano en `transmodel-api` y `transitous`.

CERO RED.
"""
import re, json, collections, importlib.util, os

AQUI = os.path.dirname(os.path.abspath(__file__))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
            "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# La regex de familias, COPIADA LITERAL de `censo_celdas.py` de la 140, como hizo la 141.
C140 = os.path.join(AQUI, "..", "p140-formas", "censo_celdas.py")
spec = importlib.util.spec_from_file_location("c140", C140)
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
FAM = M.FAM

AUSENCIA = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+licencia|ninguna\s+\(insignia\s+`?NONE)", re.IGNORECASE)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs","topics","search","features","apps","settings","about","pricing",
           "collections","sponsors","login","marketplace"}

def main():
    ausencia = collections.defaultdict(list)   # slug -> [(fichero,linea)]
    familia  = collections.defaultdict(list)   # slug -> [(fichero,linea,familias)]
    for f in FICHEROS:
        for n, ln in enumerate(open(f, encoding="utf-8"), 1):
            if not ln.startswith("|") or "github.com/" not in ln:
                continue
            slugs = {f"{o}/{r[:-4] if r.endswith('.git') else r}"
                     for o, r in SLUG.findall(ln) if o.lower() not in NO_REPO}
            if not slugs:
                continue
            fams = {m.upper().replace(" ", "-") for m in FAM.findall(ln)}
            es_aus = bool(AUSENCIA.search(ln))
            for s in slugs:
                if es_aus and not fams:
                    ausencia[s].append((f, n))
                elif fams:
                    familia[s].append((f, n, sorted(fams)))

    choque = sorted(set(ausencia) & set(familia))
    # separar el choque MISMO FICHERO del choque CRUZADO entre ficheros
    cruzado, mismo = [], []
    for s in choque:
        fa = {x[0] for x in ausencia[s]}
        ff = {x[0] for x in familia[s]}
        (cruzado if (ff - fa) else mismo).append(s)

    print("=== CENSO CRUZADO (NO ES UNA COTA: no se puntua) ===")
    print(f"slugs con AL MENOS UNA celda de AUSENCIA pura (sin familia): {len(ausencia)}")
    print(f"slugs con AL MENOS UNA celda que AFIRMA familia:              {len(familia)}")
    print(f"🔴 slugs que tienen LAS DOS COSAS a la vez:                    {len(choque)}")
    print(f"   de esos, con la celda de familia en OTRO fichero (CRUZADO): {len(cruzado)}")
    print(f"   de esos, sólo dentro del mismo fichero:                     {len(mismo)}")
    print(f"\n🔑 La regla sellada de `141-P1` exige AMBOS conjuntos NO VACIOS: los {len(choque)}"
          f" de arriba\n   tienen uno VACIO y por eso NINGUNO pudo entrar en sus 19.\n")

    print("=== LOS 12 MAS CITADOS DE LA CLASE (fichero:linea de las dos caras) ===")
    orden = sorted(choque, key=lambda s: -(len(ausencia[s]) + len(familia[s])))
    for s in orden[:12]:
        a = ausencia[s][0]; k = familia[s][0]
        print(f"  {s}")
        print(f"     AUSENCIA  {a[0]}:{a[1]}   (x{len(ausencia[s])} celdas)")
        print(f"     FAMILIA   {k[0]}:{k[1]}  -> {k[2]}   (x{len(familia[s])} celdas)")

    json.dump({"ausencia_pura": len(ausencia), "con_familia": len(familia),
               "choque": len(choque), "cruzado": len(cruzado), "mismo_fichero": len(mismo),
               "lista_choque": choque,
               "detalle": {s: {"ausencia": ausencia[s], "familia": familia[s]} for s in orden[:40]}},
              open(os.path.join(AQUI, "cruzado142.json"), "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
