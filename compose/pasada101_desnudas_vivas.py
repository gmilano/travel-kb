#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Las celdas de familia desnuda, RE-DERIVADAS EN EL FICHERO VIVO -- pasada 101.

🔴 POR QUE NO SE HEREDA LA LISTA: la nominacion 1 entrega 83 pares
   (fichero, linea, familia, repo). Auditados (`pasada101_auditoria_filas.py`),
   **solo 11 de 83 apuntan hoy a una fila que sostenga la afirmacion**: hay un
   desfase CONSTANTE de **+38** en `agents/trending.md` y **+28** en
   `repos/trending.md`, que es el tamano del bloque que la PROPIA 100 antepuso a
   esos dos ficheros despues de medir.
   ⇒ Es la obligacion 85 (`88-D4`) en una forma nueva: la 85 obliga a medir la
   frontera de un bloque DENTRO del insertador; esto dice que **un numero de
   linea PUBLICADO en un corpus append-only con PREPEND caduca al escribirse**.

Esta pasada no edita por numero de linea heredado: **re-deriva la lista viva** y
edita por CONTENIDO con conteo de coincidencias (obligacion 113).
"""
import re, json, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

FAM = carga("compose/pasada99_familias_publicadas.py", "fam101")
DES = carga("compose/pasada100_desnudas.py", "des101")

# las 7 familias VERSIONADAS de la 100 (MIT/ISC/Unlicense/WTFPL/ODbL fuera:
# no tienen version que omitir -- `100-D2`)
VERSIONADAS = {"Apache", "GPL", "AGPL", "LGPL", "EUPL", "MPL", "BSD", "CC BY"}

repos = json.load(open("compose/pasada100_version_resultado.json",
                       encoding="utf-8"))["repos"]
leidas = {k: v for k, v in repos.items()
          if isinstance(v, dict) and v.get("familia_version")}

RE_SLUG = re.compile(r'(?:github\.com/|[`\[])([A-Za-z0-9][\w.-]*/[\w.-]+)')

if __name__ == "__main__":
    celdas, tablas = FAM.celdas_de_columna_licencia()
    print(f"tablas con columna de licencia: {tablas} · celdas: {len(celdas)}")
    print(f"repositorios con version LEIDA por la 100: {len(leidas)} de {len(repos)}\n")

    vivas, porfam = [], collections.Counter()
    for c, f, i in celdas:
        v = FAM.valor_declarado(c)
        if not v or len(v) > 60: continue
        fam, _ = DES.desnuda(v)
        if not fam or fam not in VERSIONADAS: continue
        porfam[fam] += 1
        linea = open(f, encoding="utf-8").read().split("\n")[i-1]
        slugs = [s for s in RE_SLUG.findall(linea) if "/" in s]
        vivas.append({"fichero": f, "linea": i, "familia": fam,
                      "valor": v, "slugs": slugs})

    tot = sum(porfam.values())
    print("="*78)
    print(f"`101-M1` CELDAS DE FAMILIA DESNUDA VERSIONADA, HOY: {tot}")
    print(f"   (la 100 publica `100-M3` = 95 · reproduce: {'SI' if tot==95 else 'NO'})")
    print("="*78)
    for fam, n in porfam.most_common(): print(f"     {fam:<10} {n:>3}")

    # --- union con la version LEIDA -------------------------------------
    editables, sin_slug, sin_version = [], 0, collections.Counter()
    for r in vivas:
        if not r["slugs"]: sin_slug += 1; continue
        hit = None
        for s in r["slugs"]:
            if s in leidas: hit = s; break
        if not hit:
            sin_version[r["slugs"][0]] += 1; continue
        fv = leidas[hit]["familia_version"]
        # la version leida debe pertenecer a la MISMA familia que la celda
        if not fv.lower().startswith(r["familia"].lower().replace(" ", "")[:3]):
            sin_version[hit] += 1; continue
        editables.append({**r, "slug": hit, "version": fv,
                          "ruta": leidas[hit].get("ruta"),
                          "bytes": leidas[hit].get("bytes"),
                          "sha12": leidas[hit].get("sha12")})

    print(f"\n  celdas sin slug en su fila .............. {sin_slug}")
    print(f"  celdas cuyo repo NO tiene version leida .. {sum(sin_version.values())}"
          f" ({len(sin_version)} repos distintos)")
    print(f"\n  🥇 `101-M2` CELDAS EDITABLES HOY (ancla viva + version leida"
          f" + misma familia): **{len(editables)}**")
    pf = collections.Counter(e["familia"] for e in editables)
    for fam, n in pf.most_common(): print(f"     {fam:<10} {n:>3} -> ", end="")
    print()
    for fam in pf:
        vs = collections.Counter(e["version"] for e in editables if e["familia"]==fam)
        print(f"     {fam:<10} {dict(vs)}")
    print(f"\n  ficheros tocados: "
          f"{dict(collections.Counter(e['fichero'] for e in editables))}")
    json.dump({"m1_desnudas": tot, "por_familia": dict(porfam),
               "editables": editables},
              open("compose/pasada101_desnudas_vivas.json", "w"),
              indent=1, ensure_ascii=False)
    print("  escrito compose/pasada101_desnudas_vivas.json")
