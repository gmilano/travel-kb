#!/usr/bin/env python3
"""Censo PREVIO de la pasada 142 (`travel`).

139-D3: un bar sobre una poblacion que nadie conto mide la poblacion.
Cuenta las CELDAS ENTREGABLES que AFIRMAN AUSENCIA DE CONCESION y extrae su slug.

Se corre ANTES de sellar el sobre. CERO RED.
"""
import re, sys, json, collections

FICHEROS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# Vocabulario de AUSENCIA medido en el propio corpus (NO la grafia «SIN CONCESION»,
# que aparece 3 veces en toda la KB: ver 142-D1).
AUSENCIA = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia"
    r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+licencia"
    r"|SIN\s+ARCHIVO\s+DE\s+LICENCIA)",
    re.IGNORECASE)

# Un slug es owner/repo detras de github.com/ . Se recortan sufijos de ruta.
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")

# 89-D7 / 141: una ruta `dir/fichero.tsv` tiene la MISMA FORMA que un slug.
# Aqui el ancla es literal `github.com/`, asi que esa trampa no aplica, pero se
# filtran las rutas de GitHub que NO son repositorios.
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}

def limpia(repo: str) -> str:
    for suf in (".git",):
        if repo.endswith(suf):
            repo = repo[: -len(suf)]
    return repo

def main():
    filas_ausencia = 0
    celdas = []           # (fichero, linea, slug)
    por_fichero = collections.Counter()
    slugs = collections.Counter()
    total_filas_con_slug = 0

    for f in FICHEROS:
        for n, linea in enumerate(open(f, encoding="utf-8"), 1):
            if not linea.startswith("|"):
                continue
            if "github.com/" in linea:
                total_filas_con_slug += 1
            if not AUSENCIA.search(linea):
                continue
            encontrados = []
            for owner, repo in SLUG.findall(linea):
                if owner.lower() in NO_REPO:
                    continue
                encontrados.append(f"{owner}/{limpia(repo)}")
            if not encontrados:
                continue
            filas_ausencia += 1
            por_fichero[f] += 1
            for s in dict.fromkeys(encontrados):
                celdas.append((f, n, s))
                slugs[s] += 1

    salida = {
        "filas_entregables_con_slug": total_filas_con_slug,
        "filas_que_afirman_ausencia_y_traen_slug": filas_ausencia,
        "por_fichero": dict(por_fichero),
        "celdas": len(celdas),
        "slugs_distintos": len(slugs),
        "slugs_multicelda": sum(1 for v in slugs.values() if v > 1),
        "top20": slugs.most_common(20),
    }
    print(json.dumps(salida, indent=1, ensure_ascii=False))
    with open("compose/code/p142-reuse/censo142.json", "w", encoding="utf-8") as fh:
        json.dump({**salida, "lista": sorted(slugs)}, fh, indent=1, ensure_ascii=False)
    with open("compose/code/p142-reuse/poblacion142.tsv", "w", encoding="utf-8") as fh:
        for fich, n, s in celdas:
            fh.write(f"{s}\t{fich}\t{n}\n")

if __name__ == "__main__":
    main()
