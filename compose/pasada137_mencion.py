#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P1`: QUE SE PUBLICA CUANDO LA FAMILIA VIENE POR `MENCION`.

`136-D2` degrado la PROCEDENCIA. Queda en pie el caso mas numeroso: 38 de 405 cuerpos
llegan a familia porque el texto la MENCIONA, y 28 de esos cuerpos son `README.md`.
Un README que dice «MIT» no es una concesion: es una DECLARACION SOBRE una concesion.

Tres clases, excluyentes y nombradas:
  CONCESION_PROPIA  -- el repositorio tiene ADEMAS, en este corpus, un cuerpo de concesion
                       propio (LICENSE/COPYING/LICENCE/...), asi que la celda se puede
                       apoyar en EL, no en la mencion.
  TERCEROS          -- el cuerpo es un THIRD_PARTY_LICENSES o un NOTICE: por definicion
                       nombra licencias AJENAS. Clasificarlo como la licencia del repo es
                       atribuirle la licencia de sus dependencias.
  DECLARACION_DE_README -- no hay concesion propia en el corpus y el cuerpo es un README.
                       La celda se marca como DECLARACION DE README, no como licencia.

CERO RED: los 405 cuerpos ya estan en el corpus.
"""
import os, sys, json, glob, importlib.util, collections, re
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V8 = _carga("lector_concesion_v8.py", "V8")

# Un fichero de CONCESION: el grant vive aqui. NO cuentan README ni NOTICE ni TERCEROS.
CONCESION = re.compile(r'^(LICEN[CS]E|COPYING|COPYRIGHT|UNLICENSE|MIT-LICEN[CS]E)'
                       r'(\.(md|txt|rst|html|template))?$', re.I)
TERCEROS  = re.compile(r'(THIRD[_-]?PARTY|NOTICE)', re.I)

def indice():
    idx = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)): idx.setdefault(f, os.path.join(d, f))
    return idx

def repos_con_rama(nombres):
    return {n.split("__")[0] for n in nombres if len(n.split("__")) >= 3}

def clave_repo(nom, conocidos):
    """Devuelve (repo, fichero). Dos convenciones conviven en este corpus:
       `owner_repo__rama__FICHERO` (212 nombres) y la ANTIGUA `owner_repo_FICHERO` (9).
       Para la antigua se usa el PREFIJO CONOCIDO MAS LARGO que case, y si ninguno casa
       se devuelve repo=None y el cuerpo se cuenta aparte -- nunca se le inventa forma."""
    p = nom.split("__")
    if len(p) >= 3: return p[0], "__".join(p[2:])
    cand = [r for r in conocidos if nom.startswith(r + "_")]
    if cand:
        r = max(cand, key=len); return r, nom[len(r) + 1:]
    return None, nom

def main():
    if not V8.autotest(verboso=False):
        print("🔴 controles de v8 NO pasan: no se mide nada"); return 1
    idx = indice(); conocidos = repos_con_rama(idx)

    # --------------------------------------------------- CONTROLES, antes de los datos
    # `89-D2` de retail / `135-D2` / `136-D1`: una negacion sola pasa sin leer nada.
    # Por eso hay POSITIVOS al lado de cada negativo, y se exige que TODOS pasen.
    ctrl = [("LICENSE",                 CONCESION, True,  "+ LICENSE es concesion"),
            ("LICENSE.md",              CONCESION, True,  "+ LICENSE.md es concesion"),
            ("COPYING",                 CONCESION, True,  "+ COPYING es concesion"),
            ("LICENCE",                 CONCESION, True,  "+ LICENCE britanico es concesion"),
            ("LICENSE.template",        CONCESION, True,  "+ LICENSE.template es concesion"),
            ("README.md",               CONCESION, False, "- README NO es concesion"),
            ("NOTICE.md",               CONCESION, False, "- NOTICE NO es concesion"),
            ("THIRD_PARTY_LICENSES",    CONCESION, False, "- THIRD_PARTY NO es concesion"),
            ("THIRD_PARTY_LICENSES",    TERCEROS,  True,  "+ THIRD_PARTY es de terceros"),
            ("NOTICE",                  TERCEROS,  True,  "+ NOTICE es de terceros"),
            ("LICENSE",                 TERCEROS,  False, "- LICENSE NO es de terceros")]
    print("=== CONTROLES de clasificacion de FICHERO (antes de tocar un dato) ===")
    mal = 0
    for f, pat, esp, et in ctrl:
        got = bool(pat.match(f) if pat is CONCESION else pat.search(f))
        ok = got == esp
        if not ok: mal += 1
        print("  %-34s %-5s %s" % (et, got, "OK" if ok else "🔴 FALLA"))
    pos = sum(1 for _, _, e, _ in ctrl if e)
    print("  %d controles, %d POSITIVOS, %d negativos -> %s" %
          (len(ctrl), pos, len(ctrl) - pos, "TODOS PASAN" if not mal else "🔴 %d FALLAN" % mal))
    if mal: return 1
    print()

    # --------------------------------------------------- que tiene cada repo en el corpus
    por_repo = collections.defaultdict(list)
    sin_repo = []
    for nom in sorted(idx):
        r, f = clave_repo(nom, conocidos)
        if r is None: sin_repo.append(nom)
        else: por_repo[r].append((nom, f))
    print("=== repos resueltos: %d · cuerpos sin repo atribuible: %d ===" %
          (len(por_repo), len(sin_repo)))
    for n in sin_repo: print("    (sin repo)", n)
    print()

    # --------------------------------------------------- los 38 por MENCION, clasificados
    filas = []
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        r = V8.analiza(txt)
        if r["via_familia"] != "MENCIONADA": continue
        repo, fich = clave_repo(nom, conocidos)
        propios = sorted({f for _, f in por_repo.get(repo, []) if CONCESION.match(f)})
        if propios:                       clase = "CONCESION_PROPIA"
        elif TERCEROS.search(fich or ""): clase = "TERCEROS"
        elif re.search(r'README', fich or "", re.I): clase = "DECLARACION_DE_README"
        elif CONCESION.match(fich or ""): clase = "CONCESION_SIN_TITULO"
        else:                             clase = "SIN_CLASIFICAR"
        filas.append({"cuerpo": nom, "repo": repo, "fichero": fich,
                      "familia": r["familia_NOMBRADA"], "CONCEDE": r["CONCEDE"],
                      "NO_FACTURABLE": r["NO_FACTURABLE"], "clase": clase,
                      "concesion_propia": propios})

    cl = collections.Counter(f["clase"] for f in filas)
    print("=== LOS %d POR MENCION, CLASIFICADOS ===" % len(filas))
    for k, n in cl.most_common(): print("  %-24s %3d" % (k, n))
    print("  SIN_CLASIFICAR: %d  (la bar exige 0)" % cl["SIN_CLASIFICAR"])
    print()
    print("  %-50s %-14s %-22s %s" % ("cuerpo", "familia", "clase", "concesion propia"))
    for f in filas:
        print("  %-50s %-14s %-22s %s" % (f["cuerpo"][:50], str(f["familia"])[:14],
              f["clase"], ",".join(f["concesion_propia"])[:40] or "-"))

    n_prop = cl["CONCESION_PROPIA"]
    print()
    print("=== BAR `137-P1`: >= 12 y <= 30 con concesion propia -> medido %d ===" % n_prop)
    print("    los 38 en UNA clase nombrada: %s" % ("SI" if cl["SIN_CLASIFICAR"] == 0 else "NO"))
    json.dump({"n": len(filas), "clases": dict(cl), "filas": filas,
               "sin_repo": sin_repo, "controles": len(ctrl), "positivos": pos},
              open(os.path.join(AQUI, "pasada137_mencion.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
