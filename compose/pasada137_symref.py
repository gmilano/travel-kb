#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P4`: la rama por defecto de TODOS los slugs, no de 70.

Nominacion 4 de la 136 (que hizo 70 de 221 con 0 fallos). UNA sonda por slug:
`git ls-remote --symref <url> HEAD`.

Bar sellada: slugs enumerados VERIFICANDO el convenio de nombre (no asumiendo los 230),
>= 95 % de los resolubles resueltos, y los cuerpos archivados bajo una rama que NO es la
de su repositorio NOMBRADOS uno a uno.
Un slug que no resuelve porque el repositorio ya no existe NO es falsador: es hallazgo.
"""
import os, re, sys, json, glob, subprocess, collections
import concurrent.futures as cf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from pasada137_mencion import parte

def corpus():
    """clave_repo -> {rama: [ficheros]}, con los DOS convenios."""
    rep = collections.defaultdict(lambda: collections.defaultdict(list))
    conv_de = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)):
            k, rama, tipo, conv = parte(f)
            if not k or conv == "CANON":
                continue
            rep[k][rama].append(f)
            conv_de.setdefault(k, set()).add(conv)
    return rep, conv_de

def a_slug(clave):
    if "_" not in clave:
        return None
    owner, repo = clave.split("_", 1)
    return "%s/%s" % (owner, repo)

def symref(slug, timeout=30):
    url = "https://github.com/%s.git" % slug
    try:
        r = subprocess.run(["git", "ls-remote", "--symref", url, "HEAD"],
                           capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "TIMEOUT"
    if r.returncode != 0:
        return None, "ERROR: " + (r.stderr or "").strip().replace("\n", " ")[:140]
    m = re.search(r'^ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout, re.M)
    return (m.group(1), "OK") if m else (None, "SIN_SYMREF")

def main():
    rep, conv_de = corpus()
    slugs = {}
    sin_slug = []
    for k in rep:
        s = a_slug(k)
        (slugs.setdefault(s, k) if s else sin_slug.append(k))
    print("claves de repo: %d | slugs formables: %d | sin `_` (no formables): %d"
          % (len(rep), len(slugs), len(sin_slug)))
    print("convenios por clave: %s" % collections.Counter(
        tuple(sorted(v)) for v in conv_de.values()))

    res = {}
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        fut = {ex.submit(symref, s): s for s in sorted(slugs)}
        for i, f in enumerate(cf.as_completed(fut), 1):
            s = fut[f]
            try:
                res[s] = f.result()
            except Exception as e:
                res[s] = (None, "EXCEPCION: %s" % e)
            if i % 40 == 0:
                print("  ... %d/%d" % (i, len(slugs)), flush=True)

    ok = {s: v[0] for s, v in res.items() if v[1] == "OK"}
    malo = {s: v[1] for s, v in res.items() if v[1] != "OK"}
    # un repositorio que ya no existe: `ls-remote` da 'not found' / 'Repository not found'
    desaparecidos = {s: e for s, e in malo.items()
                     if re.search(r'not found|does not exist|404', e, re.I)}
    otros_fallos = {s: e for s, e in malo.items() if s not in desaparecidos}
    resolubles = len(res) - len(desaparecidos)
    tasa = len(ok) / resolubles if resolubles else 0

    # cuerpos archivados bajo una rama que NO es la del repositorio
    mal_archivados = []
    for s, rama in ok.items():
        k = slugs[s]
        for r_guardada, ficheros in rep[k].items():
            if r_guardada and r_guardada != rama:
                for fi in ficheros:
                    mal_archivados.append({"slug": s, "rama_guardada": r_guardada,
                                           "rama_por_defecto": rama, "fichero": fi})
    reparto = collections.Counter(ok.values())

    out = {"cota": "137-P4", "n_claves": len(rep), "n_slugs": len(slugs),
           "claves_sin_slug_formable": sin_slug,
           "n_resueltos": len(ok), "n_resolubles": resolubles,
           "tasa_resueltos_sobre_resolubles": round(tasa, 4),
           "bar": ">= 0.95", "bar_cumplida": tasa >= 0.95,
           "repositorios_DESAPARECIDOS": desaparecidos,
           "otros_fallos": otros_fallos,
           "reparto_de_ramas_por_defecto": dict(reparto.most_common()),
           "n_cuerpos_mal_archivados": len(mal_archivados),
           "cuerpos_mal_archivados": sorted(mal_archivados, key=lambda x: x["slug"]),
           "ramas_por_defecto": ok}
    with open(os.path.join(AQUI, "pasada137_symref.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)

    print("\nresueltos: %d / %d resolubles (%.1f%%)  bar >=95%% -> %s"
          % (len(ok), resolubles, tasa * 100, "CUMPLIDA" if tasa >= .95 else "NO"))
    print("reparto de ramas por defecto:", dict(reparto.most_common()))
    print("repositorios DESAPARECIDOS: %d" % len(desaparecidos))
    for s, e in sorted(desaparecidos.items()):
        print("   ·", s, "->", e[:90])
    print("otros fallos: %d" % len(otros_fallos))
    for s, e in sorted(otros_fallos.items()):
        print("   ·", s, "->", e[:110])
    print("\ncuerpos MAL ARCHIVADOS: %d" % len(mal_archivados))
    for m in sorted(mal_archivados, key=lambda x: x["slug"]):
        print("   · %-46s guardado=%-10s defecto=%-10s  %s"
              % (m["slug"], m["rama_guardada"], m["rama_por_defecto"], m["fichero"][:70]))

main()
