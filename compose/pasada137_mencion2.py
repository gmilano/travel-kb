#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-D1`: EL ARREGLO DE MI PROPIA CLASIFICACION ORDENADA.

`pasada137_mencion.py` clasifico los 38 en UNA cadena de prioridad y `TERCEROS` salio **0**.
Una clase que NO PUEDE disparar no es una clase: `CONCESION_PROPIA` iba primero y se comia
todo cuerpo de terceros cuyo repo tuviera ademas un LICENSE -- que son TODOS. Es la forma de
`89-D1` de `retail` (la primera rama del orden de prioridad no dispara nunca) y de `89-P1`
(una clase residual garantiza concentracion y el falsador no llega a dispararse).

🔑 Son DOS HECHOS ORTOGONALES y hay que medirlos en DOS COLUMNAS, no en una cadena:
  - del CUERPO:  que es este fichero? (README / NOTICE / TERCEROS / concesion)
  - del REPO:    tiene el repositorio concesion propia en el corpus?
La celda publicable sale del CRUCE, no de la prioridad.
"""
import os, sys, json, glob, importlib.util, collections, re
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V8 = _carga("lector_concesion_v8.py", "V8")
M1 = _carga("pasada137_mencion.py", "M1")

def tipo_cuerpo(f):
    """Del CUERPO, no del repo. Excluyente y exhaustivo sobre este corpus."""
    if re.search(r'THIRD[_-]?PARTY', f, re.I): return "TERCEROS"
    if re.search(r'^NOTICE', f, re.I):         return "NOTICE"
    if re.search(r'README', f, re.I):          return "README"
    if M1.CONCESION.match(f):                  return "CONCESION"
    return "OTRO"

def main():
    if not V8.autotest(verboso=False):
        print("🔴 controles de v8 NO pasan"); return 1
    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)
    por_repo = collections.defaultdict(list)
    for nom in sorted(idx):
        r, f = M1.clave_repo(nom, conocidos)
        por_repo[r].append((nom, f))

    # ---- CONTROL: cada tipo de cuerpo tiene que ser ALCANZABLE sobre este corpus.
    alcanz = collections.Counter(tipo_cuerpo(M1.clave_repo(n, conocidos)[1]) for n in idx)
    print("=== CONTROL DE ALCANZABILIDAD (ninguna clase puede ser inalcanzable) ===")
    for k in ("CONCESION", "README", "NOTICE", "TERCEROS", "OTRO"):
        print("  %-10s %4d  %s" % (k, alcanz[k], "OK" if alcanz[k] else "🔴 INALCANZABLE"))
    print()

    filas = []
    for nom, ruta in sorted(idx.items()):
        r = V8.analiza(open(ruta, encoding="utf-8", errors="replace").read())
        if r["via_familia"] != "MENCIONADA": continue
        repo, fich = M1.clave_repo(nom, conocidos)
        propios = sorted({f for _, f in por_repo[repo] if M1.CONCESION.match(f)})
        tc = tipo_cuerpo(fich)
        # La celda publicable sale del CRUCE de los dos hechos.
        if tc in ("TERCEROS", "NOTICE"):
            celda = "LICENCIA DE TERCEROS (no del repo)"
        elif propios and tc == "README":
            celda = "verificable: leer la concesion propia"
        elif propios and tc == "CONCESION":
            celda = "concesion propia, familia solo MENCIONADA en ella"
        else:
            celda = "DECLARACION DE README"
        filas.append({"cuerpo": nom, "repo": repo, "fichero": fich, "tipo_cuerpo": tc,
                      "familia": r["familia_NOMBRADA"], "concesion_propia": propios,
                      "celda_publicable": celda})

    print("=== CRUCE: tipo de CUERPO x concesion propia del REPO (los 38) ===")
    cr = collections.Counter((f["tipo_cuerpo"], bool(f["concesion_propia"])) for f in filas)
    print("  %-12s %-18s %s" % ("tipo cuerpo", "concesion propia?", "n"))
    for (t, p), n in sorted(cr.items()): print("  %-12s %-18s %d" % (t, "SI" if p else "NO", n))
    print()
    cc = collections.Counter(f["celda_publicable"] for f in filas)
    print("=== CELDA PUBLICABLE ===")
    for k, n in cc.most_common(): print("  %3d  %s" % (n, k))
    print()
    print("🔴 LOS CUERPOS DE TERCEROS, que la cadena de prioridad habia escondido:")
    print("  %-46s %-10s %s" % ("cuerpo", "familia", "que es en realidad"))
    for f in filas:
        if f["tipo_cuerpo"] in ("TERCEROS", "NOTICE"):
            print("  %-46s %-10s %s" % (f["cuerpo"][:46], str(f["familia"]), f["celda_publicable"]))
    print()
    print("Y LAS %d DECLARACIONES DE README SIN CONCESION PROPIA EN EL CORPUS:" % cc["DECLARACION DE README"])
    for f in filas:
        if f["celda_publicable"] == "DECLARACION DE README":
            print("  %-46s familia MENCIONADA: %s" % (f["cuerpo"][:46], f["familia"]))
    json.dump({"filas": filas, "cruce": {"%s|%s" % (t, p): n for (t, p), n in cr.items()},
               "celdas": dict(cc), "alcanzabilidad": dict(alcanz)},
              open(os.path.join(AQUI, "pasada137_mencion2.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
