#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 (travel) — RELEE la concesion de las filas YA PUBLICADAS como «sin concesion».

Nominacion 1 de la 132. Mide `133-P1` y `133-P2`.

🔴 `133-P2` exige aislar el arreglo `re.S` de `132-D1`. `v5` cambio DOS cosas
respecto de `v4` (el verbo de ODbL **y** `re.S`), asi que comparar v4 con v5
NO aisla nada. Aqui se corre la MISMA lista de patrones de v5 dos veces:
   - `re.M`        -> como se comportaba antes del arreglo
   - `re.M | re.S` -> como se comporta despues
La diferencia es atribuible a `re.S` Y A NADA MAS.

🔴 No usa el campo `license` de la API (asercion de tercero, `131`, `132`).
🔴 No usa `curl github.com/<slug>` como existencia (`131-D2`: 403 universal).
🔴 Barre 15 grafias x 2 ramas (`89-D9` de retail: LICENCE britanico, COPYING).
"""
import json, os, re, sys, subprocess, importlib.util
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

DESTINO = os.path.join(AQUI, "pasada133_cuerpos")
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "COPYING", "COPYING.txt", "LICENSE-MIT", "license",
           "license.md", "License", "License.md", "NOTICE", "README.md"]
RAMAS = ["main", "master"]

def concede_con(txt, banderas):
    """concede() de v5 con las banderas que se le pasen. Aisla re.S."""
    v = [n for n, p in L.VERBO_OTORGA if re.search(p, txt, banderas)]
    q = [n for n, p in L.PUNTERO if re.search(p, txt, banderas)]
    neg = [n for n, p in L.NIEGA if re.search(p, txt, banderas)]
    return (bool(v) and not neg), v, q, neg

def raw(slug, rama, ruta):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{ruta}"
    p = subprocess.run(["curl", "-s", "-o", "-", "-w", "\n@@%{http_code}",
                        "--max-time", "25", url], capture_output=True, text=True)
    sal = p.stdout
    if "\n@@" not in sal:
        return None, "sin_codigo"
    cuerpo, _, cod = sal.rpartition("\n@@")
    return (cuerpo if cod.strip() == "200" else None), cod.strip()

def una(slug):
    reg = {"probadas": 0, "encontrados": [], "veredicto": None}
    for rama in RAMAS:
        for g in GRAFIAS:
            reg["probadas"] += 1
            cuerpo, cod = raw(slug, rama, g)
            if cuerpo is None:
                continue
            fam, via = L.familia(cuerpo)
            ok_S,  v_S,  q_S,  n_S  = concede_con(cuerpo, re.M | re.S)
            ok_M,  v_M,  q_M,  n_M  = concede_con(cuerpo, re.M)
            reg["encontrados"].append({
                "rama": rama, "fichero": g, "bytes": len(cuerpo.encode()),
                "familia": fam, "via": via,
                "CONCEDE_conS": ok_S, "CONCEDE_sinS": ok_M,
                "DELTA_reS": ok_S and not ok_M,
                "verbos_conS": v_S, "verbos_sinS": v_M,
                "niega_conS": n_S, "punteros": q_S,
            })
            nom = f"{slug.replace('/','_')}__{rama}__{g.replace('/','_')}"
            with open(os.path.join(DESTINO, nom), "w", encoding="utf-8") as fh:
                fh.write(cuerpo)
        if any(e["rama"] == rama and e["fichero"] != "README.md"
               for e in reg["encontrados"]):
            break
    conc = [e for e in reg["encontrados"] if e["CONCEDE_conS"]]
    reg["veredicto"] = ("CONCEDE:" + ",".join(sorted({str(e["familia"]) for e in conc}))
                        ) if conc else "SIN_CONCESION_LOCALIZABLE"
    reg["ATRIBUIBLE_A_reS"] = any(e["DELTA_reS"] for e in reg["encontrados"])
    return slug, reg

if __name__ == "__main__":
    print("=== AUTOTEST (controles obligatorios) ===", flush=True)
    L.autotest()
    slugs = [s.strip() for s in open(sys.argv[1], encoding="utf-8") if s.strip()]
    print(f"=== {len(slugs)} slugs, {len(GRAFIAS)}x{len(RAMAS)} rejilla ===", flush=True)
    out = {}
    with ThreadPoolExecutor(max_workers=16) as ex:
        for i, (slug, reg) in enumerate(ex.map(una, slugs), 1):
            out[slug] = reg
            marca = " <<< reS" if reg["ATRIBUIBLE_A_reS"] else ""
            print(f"{i:4d}/{len(slugs)} {slug:48s} {reg['veredicto']}{marca}", flush=True)
    # 🔴 `133-D1`: la version anterior escribia SIEMPRE el mismo nombre, asi que
    # una segunda invocacion con otra lista DESTRUIA el resultado de la primera
    # en silencio. El nombre de salida deriva ahora de la lista de entrada.
    etiqueta = os.path.splitext(os.path.basename(sys.argv[1]))[0]
    salida = os.path.join(AQUI, f"pasada133_concesiones_{etiqueta}.json")
    with open(salida, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    rec = [s for s, r in out.items() if r["veredicto"].startswith("CONCEDE")]
    res = [s for s, r in out.items() if r["ATRIBUIBLE_A_reS"]]
    print(f"\n133-P1: {len(rec)} de {len(slugs)} dan CONCEDE al releer el fichero")
    print(f"133-P2: {len(res)} atribuibles a re.S -> {sorted(res)}")
