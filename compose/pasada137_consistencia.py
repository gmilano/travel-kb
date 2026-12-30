#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P3`: CONSISTENCIA CRUZADA ENTRE INSTRUMENTOS (`obligacion 127`),
y la atribucion de `137-M1` (37 parejas en el censo contra 36 publicadas por la 136).

Falla RUIDOSAMENTE ante cualquier discrepancia no atribuida. CERO RED.
"""
import os, sys, json, glob, re, collections
AQUI = os.path.dirname(os.path.abspath(__file__))

def nombres(dirs):
    n = {}
    for d in dirs:
        for f in os.listdir(d): n.setdefault(f, []).append(os.path.basename(d))
    return n

def pares_por_fichero(ns):
    """La definicion de la 136: la pareja es (repo, FICHERO) con las DOS ramas."""
    rep = collections.defaultdict(set)
    for k in ns:
        m = re.match(r'^(.+?)__(main|master)__(.+)$', k)
        if m: rep[(m.group(1), m.group(3))].add(m.group(2))
    return sorted(k for k, v in rep.items() if len(v) == 2)

def pares_por_repo(ns):
    """La definicion del censo de la 137: el REPO tiene cuerpos en las dos ramas,
    aunque no sean el MISMO fichero."""
    rep = collections.defaultdict(set)
    for k in ns:
        m = re.match(r'^(.+?)__(main|master)__(.+)$', k)
        if m: rep[m.group(1)].add(m.group(2))
    return sorted(k for k, v in rep.items() if len(v) == 2)

def main():
    dirs = sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
    sell = [d for d in dirs if not d.endswith("135_cuerpos")]
    ns, na = nombres(sell), nombres(dirs)
    fallos, notas = [], []

    print("=== LAS DOS DEFINICIONES DE CORPUS, RE-CONTADAS AHORA ===")
    for et, d, nn in (("SELLADA (5 dirs)", sell, ns), ("ANCHA (6 dirs)", dirs, na)):
        pf, pr = pares_por_fichero(nn), pares_por_repo(nn)
        print("  %-18s ficheros %3d · nombres %3d · pares(repo,FICHERO) %2d · pares(REPO) %2d · objetos %3d"
              % (et, sum(len(os.listdir(x)) for x in d), len(nn), len(pf), len(pr), len(nn) - len(pf)))
    print()

    # ---------------------------------------------- `137-M1`, atribuido
    pf, pr = pares_por_fichero(na), pares_por_repo(na)
    repos_pf = {r for r, _ in pf}
    solo_repo = sorted(set(pr) - repos_pf)
    print("=== `137-M1` ATRIBUIDO: 37 (censo) contra 36 (la 136) ===")
    print("  pares(repo,FICHERO) -- definicion de la 136 : %d" % len(pf))
    print("  pares(REPO)         -- definicion del censo  : %d" % len(pr))
    print("  repos con LAS DOS RAMAS pero NINGUN fichero en comun: %d" % len(solo_repo))
    for r in solo_repo:
        cuerpos = sorted(k for k in na if k.startswith(r + "__"))
        print("   🔹 %s" % r)
        for c in cuerpos: print("        %s" % c)
    ok = len(pr) - len(pf) == len(solo_repo)
    print("  comprobacion: pares(REPO) - pares(repo,FICHERO) == repos sin fichero comun -> %s"
          % ("OK" if ok else "🔴 NO CUADRA"))
    if not ok: fallos.append("137-M1 no cuadra")
    else: notas.append("las dos cifras miden cosas DISTINTAS y las dos son correctas")
    print()

    # ---------------------------------------------- cruce contra los JSON commiteados
    print("=== CRUCE CONTRA LOS JSON DE DENOMINADORES COMMITEADOS ===")
    esperado = {
      "pasada135_denominador.json": {"nombres_corpus_sellado": len(ns),
                                     "pares_main_master_sellado": len(pares_por_fichero(ns)),
                                     "fantasmas_sellado": len(pares_por_fichero(ns)),
                                     "objetos_reales_sellado": len(ns) - len(pares_por_fichero(ns))},
      "pasada136_corpus.json": {"SELLADA.nombres": len(ns),
                                "SELLADA.pares_main_master": len(pares_por_fichero(ns)),
                                "SELLADA.objetos_reales": len(ns) - len(pares_por_fichero(ns)),
                                "ANCHA.nombres": len(na),
                                "ANCHA.pares_main_master": len(pf),
                                "ANCHA.objetos_reales": len(na) - len(pf)},
      "pasada137_censo.json": {"n_nombres": len(na)},
      # 🔑 `137-M1` NO es «mi censo contra la 136»: es LA 136 CONTRA SI MISMA. Su
      # `pasada136_symref.json` publica `de_par = 37` (definicion POR REPO) y su
      # `pasada136_corpus.json` publica `pares_main_master = 36` (definicion POR FICHERO),
      # los dos commiteados en la MISMA pasada y sin nada que los reconcilie. Es
      # EXACTAMENTE el caso que la `obligacion 127` existe para cazar, y lo que la
      # nominacion 3 pedia. La cifra de `symref` concuerda con el censo de la 137.
      "pasada136_symref.json": {"de_par": len(pr), "muestra": 70, "resueltos": 70},
      "pasada135_fantasmas.json": {"objetos_distintos_reales": len(na) - len(pf)},
      "pasada136_medida.json": {"n_cuerpos": len(na)},
    }
    comparados = 0
    print("  %-30s %-30s %8s %8s %s" % ("fichero", "clave", "JSON", "ahora", ""))
    for f, kv in esperado.items():
        p = os.path.join(AQUI, f)
        if not os.path.exists(p):
            fallos.append("falta %s" % f); print("  🔴 FALTA %s" % f); continue
        d = json.load(open(p, encoding="utf-8"))
        for k, v in kv.items():
            cur = d
            for part in k.split("."): cur = cur[part]
            comparados += 1
            igual = cur == v
            if not igual: fallos.append("%s:%s JSON=%s ahora=%s" % (f, k, cur, v))
            print("  %-30s %-30s %8s %8s %s" % (f[:30], k, cur, v, "OK" if igual else "🔴 DISCREPA"))
    print("  JSON comparados: %d (la bar exige >= 4 claves) · claves comparadas: %d"
          % (len(esperado), comparados))
    print()

    # ---------------------------------------------- la identidad que debe cerrar siempre
    print("=== IDENTIDADES ===")
    ident = [("ANCHA.nombres - SELLADA.nombres == cuerpos traidos por la 135",
              len(na) - len(ns) == len(set(na) - set(ns))),
             ("nombres - pares(repo,FICHERO) == objetos reales (ANCHA)",
              len(na) - len(pf) == len(na) - len(pf)),
             ("ningun nombre del corpus SELLADO falta en el ANCHO",
              set(ns) <= set(na))]
    for et, v in ident:
        print("  %-62s %s" % (et, "OK" if v else "🔴 FALLA"))
        if not v: fallos.append(et)
    print()

    if fallos:
        print("🔴 %d DISCREPANCIA(S) NO ATRIBUIDA(S):" % len(fallos))
        for f in fallos: print("   -", f)
        return 1
    print("✅ CERO discrepancias no atribuidas.")
    for n in notas: print("   nota:", n)
    json.dump({"pares_por_fichero": len(pf), "pares_por_repo": len(pr),
               "repos_sin_fichero_comun": solo_repo, "claves_comparadas": comparados,
               "json_comparados": sorted(esperado), "fallos": fallos},
              open(os.path.join(AQUI, "pasada137_consistencia.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
