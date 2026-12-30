#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- CENSO PREVIO AL SELLO (`obligacion 126`: una pregunta ya contestada no se
sella). Aqui se enumeran POBLACIONES (denominadores), no resultados.

Lo que SI se mide aqui: cuantos cuerpos llegan a familia por MENCION, y QUIENES son.
Lo que NO se mide aqui: si esos repositorios tienen ademas un fichero de concesion propio
-- esa es la incognita de `137-P1` y se sella sin respuesta.
"""
import os, sys, json, glob, importlib.util, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V8 = _carga("lector_concesion_v8.py", "V8")

def indice():
    """6 directorios de cuerpos. Clave = nombre de fichero (la convencion de esta KB)."""
    idx, dirs = {}, []
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        dirs.append((os.path.basename(d), len(os.listdir(d))))
        for f in sorted(os.listdir(d)): idx.setdefault(f, os.path.join(d, f))
    return idx, dirs

def parte(nom):
    """`owner_repo__branch__FICHERO` -> (prefijo_repo, rama, fichero). Heuristica
    DECLARADA: el separador es `__`; si no aparece dos veces, se devuelve None y el
    cuerpo se cuenta aparte en vez de inventarle una forma."""
    p = nom.split("__")
    if len(p) < 3: return None, None, nom
    return p[0], p[1], "__".join(p[2:])

def main():
    if not V8.autotest(verboso=False):
        print("🔴 los controles de v8 NO pasan: no se censa nada"); return 1
    idx, dirs = indice()
    print("=== DIRECTORIOS DE CUERPOS ===")
    for d, n in dirs: print("  %-26s %4d ficheros" % (d, n))
    print("  TOTAL ficheros en disco: %d" % sum(n for _, n in dirs))
    print("  nombres DISTINTOS (la clave): %d" % len(idx))
    print()

    via = collections.Counter(); men = []; sin_forma = []
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        r = V8.analiza(txt)
        via[r["via_familia"]] += 1
        pre, rama, fich = parte(nom)
        if pre is None: sin_forma.append(nom)
        if r["via_familia"] == "MENCIONADA":
            men.append({"cuerpo": nom, "prefijo": pre, "rama": rama, "fichero": fich,
                        "familia": r["familia_NOMBRADA"], "CONCEDE": r["CONCEDE"],
                        "NO_FACTURABLE": r["NO_FACTURABLE"], "bytes": r["bytes"]})

    print("=== VIA DE FAMILIA sobre los %d nombres (v8) ===" % len(idx))
    for k, n in via.most_common(): print("  %-14s %4d" % (k, n))
    print()
    print("=== POBLACION DE `137-P1`: familia por MENCION = %d ===" % len(men))
    print("  de ellos, el cuerpo es un README: %d" %
          sum(1 for m in men if "README" in (m["fichero"] or "").upper()))
    print("  repositorios DISTINTOS implicados: %d" % len({m["prefijo"] for m in men}))
    print()
    print("  %-52s %-16s %s" % ("cuerpo", "familia", "fichero"))
    for m in men: print("  %-52s %-16s %s" % (m["cuerpo"][:52], m["familia"], m["fichero"]))
    print()
    print("=== cuerpos cuyo nombre NO parte en `owner_repo__rama__fichero`: %d ===" % len(sin_forma))
    for n in sin_forma[:10]: print("   ", n)

    json.dump({"n_nombres": len(idx), "dirs": dirs, "via": dict(via),
               "mencionada": men, "sin_forma": sin_forma},
              open(os.path.join(AQUI, "pasada137_censo.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
