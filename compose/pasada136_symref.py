#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 136, cota `136-P4`: la rama por defecto con UNA sonda, no dos.

`135-D1` midio que `raw.githubusercontent.com` sirve `master` como ALIAS ASIMETRICO de la
rama por defecto aunque `master` no exista, y que por eso «x 2 ramas (main, master)»
duplicaba los repos cuyo defecto es `main`: 36 cuerpos fantasma. El arreglo que la
nominacion 2 pedia: preguntar UNA VEZ cual es la rama por defecto.

`git ls-remote --symref <url> HEAD` devuelve `ref: refs/heads/<rama>  HEAD` en UNA peticion.
"""
import os, re, json, sys, glob, subprocess, collections
import concurrent.futures as cf
AQUI = os.path.dirname(os.path.abspath(__file__))

def slugs_del_corpus():
    rep = collections.defaultdict(set)
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in os.listdir(d):
            m = re.match(r'^(.+?)__(main|master|[A-Za-z0-9._-]+)__(.+)$', f)
            if m: rep[m.group(1)].add(m.group(2))
    out = {}
    for k, ramas in rep.items():
        # el nombre de fichero usa `_` como separador owner/repo y el repo puede llevar `_`
        if "_" not in k: continue
        owner, repo = k.split("_", 1)
        out["%s/%s" % (owner, repo)] = sorted(ramas)
    return out

def symref(slug, timeout=25):
    """UNA sonda. Devuelve (rama_por_defecto, estado)."""
    url = "https://github.com/%s.git" % slug
    try:
        r = subprocess.run(["git", "ls-remote", "--symref", url, "HEAD"],
                           capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "TIMEOUT"
    if r.returncode != 0:
        err = (r.stderr or "").strip().replace("\n", " ")[:120]
        return None, "ERROR: " + err
    m = re.search(r'^ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout, re.M)
    if m: return m.group(1), "OK"
    return None, "SIN_SYMREF"

def main():
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    todos = slugs_del_corpus()
    # los que el corpus guarda con LAS DOS ramas son los que `135-D1` declaro fantasma:
    # son el conjunto que mas informacion da por sonda.
    con_par = sorted([s for s, r in todos.items() if set(r) >= {"main", "master"}])
    resto = sorted([s for s in todos if s not in con_par])
    muestra = (con_par + resto)[:lim]
    print("slugs del corpus: %d   con AMBAS ramas guardadas: %d   muestra: %d"
          % (len(todos), len(con_par), len(muestra)))
    res = {}
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        fut = {ex.submit(symref, s): s for s in muestra}
        for f in cf.as_completed(fut):
            s = fut[f]
            try: res[s] = f.result()
            except Exception as e: res[s] = (None, "EXC: %s" % e)
    ok = {s: v[0] for s, v in res.items() if v[1] == "OK"}
    fail = {s: v[1] for s, v in res.items() if v[1] != "OK"}
    # ACUERDO con la 135: la 135 dijo `master_real = 0` sobre 41 repos con par, es decir
    # que NINGUNO de los que el corpus guarda con las dos ramas tiene `master` de verdad.
    de_par = [s for s in muestra if s in con_par and s in ok]
    acuerdo = [s for s in de_par if ok[s] != "master"]
    desacuerdo = [s for s in de_par if ok[s] == "master"]
    print()
    print("%-46s %s" % ("slug", "rama por defecto (UNA sonda)"))
    for s in sorted(res):
        v = res[s]
        print("%-46s %s" % (s[:46], v[0] if v[1] == "OK" else "🔴 " + v[1][:60]))
    print()
    print("resueltos con UNA sonda      : %d de %d" % (len(ok), len(muestra)))
    print("sin resolver                 : %d   <-- falsador de 136-P4 si > 1" % len(fail))
    if de_par:
        print("de los guardados con PAR     : %d" % len(de_par))
        print("  defecto != master (acuerdo con la 135): %d  = %.1f %%"
              % (len(acuerdo), 100.0*len(acuerdo)/len(de_par)))
        print("  defecto == master (DESACUERDO)        : %d  %s" % (len(desacuerdo), desacuerdo))
    reparto = collections.Counter(ok.values())
    print("reparto de ramas por defecto :", dict(reparto))
    json.dump({"muestra": len(muestra), "resueltos": len(ok), "sin_resolver": fail,
               "ramas": ok, "de_par": len(de_par), "acuerdo": len(acuerdo),
               "desacuerdo": desacuerdo, "reparto": dict(reparto),
               "slugs_corpus": len(todos), "con_par": len(con_par)},
              open(os.path.join(AQUI, "pasada136_symref.json"), "w"),
              indent=1, ensure_ascii=False)
    return 0

if __name__ == "__main__":
    sys.exit(main())
