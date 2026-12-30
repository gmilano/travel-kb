#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- `135-D1` / `135-M2`. **NO ESTABA SELLADO.**

Los 46 pares (repo, fichero) presentes bajo `__main__` Y `__master__` son byte-identicos.
🔴 **La identidad de bytes NO basta**: `89-D4` de `retail` publico un recuento de contenido
DUPLICADO como si fuera un DOBLE RECUENTO y se paso 17x. Alli el cuerpo mas repetido era el
texto VERBATIM de la GPL-3.0, enviado por 45 repositorios distintos: 45 concesiones reales.

Aqui la clave es DISTINTA -- se agrupa por `(owner_repo, FICHERO)`, de modo que el mismo
repositorio y el mismo nombre de fichero. Queda UNA sola pregunta que decide si es fantasma:
**¿existe la rama `master` en ese repositorio?** Si no existe, el cuerpo archivado bajo
`__master__` no es un segundo objeto: es el MISMO, servido por un ALIAS.
"""
import os, glob, re, json, subprocess, concurrent.futures as cf
AQUI = os.path.dirname(os.path.abspath(__file__))

idx = {}
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for f in os.listdir(d): idx.setdefault(f, []).append(os.path.join(d, f))
pares = {}
for n in idx:
    m = re.match(r'^(.*?)__(main|master)__(.*)$', n)
    if m: pares.setdefault((m.group(1), m.group(3)), set()).add(m.group(2))
ambas = sorted(k for k, v in pares.items() if v == {"main", "master"})
repos = sorted({r for r, _ in ambas})

def heads(rep):
    """`owner_repo` -> slug es AMBIGUO: un `_` puede estar en el owner o en el repo.
    Se prueban todas las particiones y se acepta la que `ls-remote` resuelve (`89-D7`:
    una forma no es una prueba)."""
    partes = rep.split("_")
    for i in range(1, len(partes)):
        slug = "_".join(partes[:i]) + "/" + "_".join(partes[i:])
        o = subprocess.run(["git", "ls-remote", "--heads", "https://github.com/" + slug],
                           capture_output=True, text=True, timeout=120)
        if o.returncode == 0 and o.stdout.strip():
            return slug, {l.split("refs/heads/")[1] for l in o.stdout.splitlines()
                          if "refs/heads/" in l}
    return None, None

if __name__ == "__main__":
    res = {}
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for rep, (slug, hs) in zip(repos, ex.map(heads, repos)):
            res[rep] = {"slug": slug, "tiene_master": (hs is not None and "master" in hs),
                        "tiene_main": (hs is not None and "main" in hs),
                        "resuelto": hs is not None}
    fantasma = [r for r in repos if res[r]["resuelto"] and not res[r]["tiene_master"]]
    reales = [r for r in repos if res[r]["resuelto"] and res[r]["tiene_master"]]
    sinres = [r for r in repos if not res[r]["resuelto"]]
    print("repositorios con el par main+master en el corpus: %d" % len(repos))
    print("  · `master` NO EXISTE (el cuerpo __master__ es un FANTASMA): %d" % len(fantasma))
    print("  · `master` existe de verdad (dos ramas, mismo contenido):   %d" % len(reales))
    print("  · no resuelto por `ls-remote` (no se cuenta en ninguno):    %d" % len(sinres))
    for r in sinres: print("      ? %s" % r)
    print()
    ficheros_fantasma = [(rep, f) for (rep, f) in ambas if rep in fantasma]
    print("CUERPOS FANTASMA (ficheros `__master__` que duplican a `__main__`): %d" % len(ficheros_fantasma))
    print("de los %d nombres distintos del corpus => objetos distintos reales: %d"
          % (len(idx), len(idx) - len(ficheros_fantasma)))
    for rep, f in ficheros_fantasma[:14]:
        print("   · %s__master__%s  ==  __main__ (%s)" % (rep[:34], f[:26], res[rep]["slug"]))
    json.dump({"repos_con_par": len(repos), "master_fantasma": len(fantasma),
               "master_real": len(reales), "no_resueltos": sinres,
               "cuerpos_fantasma": len(ficheros_fantasma),
               "nombres_corpus": len(idx),
               "objetos_distintos_reales": len(idx) - len(ficheros_fantasma),
               "detalle": res, "lista_fantasma": [r + "__master__" + f for r, f in ficheros_fantasma]},
              open(os.path.join(AQUI, "pasada135_fantasmas.json"), "w"), ensure_ascii=False, indent=1)
