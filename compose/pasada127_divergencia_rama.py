#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- `127-P4`: barrer `Patrón 234` (divergencia por RAMA) sobre
las filas YA PUBLICADAS. Nominacion 3 de la 124, 4 de la 125, 4 de la 126:
NO INTENTADA TRES PASADAS SEGUIDAS.

Pregunta sellada: en cuantas filas con licencia publicada existe el MISMO fichero en
OTRA rama, y en cuantas de esas el TITULO DIFIERE?
Bar: barrer >= 30 filas; >= 1 con titulo distinto.
"""
import subprocess, os, sys, json, csv, re

R = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(R, "pasada125_cardinalidad.tsv")


def titulo(txt):
    return " \u00b7 ".join([l.strip() for l in txt.splitlines() if l.strip()][:2])[:110]


def raw(slug, rama, ruta):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, ruta)
    r = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True)
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2 or p[1].strip() != "200":
        return None
    return p[0] if len(p[0].strip()) >= 20 else None


def ramas(slug):
    r = subprocess.run(["git", "ls-remote", "--heads",
                        "https://github.com/%s.git" % slug],
                       capture_output=True, text=True, timeout=45)
    if r.returncode != 0:
        return []
    return sorted({l.split("refs/heads/")[1].strip()
                   for l in r.stdout.splitlines() if "refs/heads/" in l})


filas = [f for f in csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t")
         if f["concede"] == "CONCESION"]
print("filas publicadas a barrer: %d" % len(filas))
print()
print("%-44s %-16s %-6s %-6s %s" % ("slug/ruta", "rama publicada", "ramas", "otras", "veredicto"))
print("-" * 116)

barridas, con_otra, difieren, sin_otra_rama, err = 0, [], [], 0, []
for f in filas:
    slug, rama_pub, ruta = f["slug"], f["rama"], f["ruta"]
    try:
        hs = ramas(slug)
    except Exception as e:
        err.append({"slug": slug, "error": str(e)[:60]}); continue
    if not hs:
        err.append({"slug": slug, "error": "ls-remote sin ramas"}); continue
    base = raw(slug, rama_pub, ruta)
    if base is None:
        err.append({"slug": slug, "error": "no se pudo releer la rama publicada"}); continue
    barridas += 1
    otras = [h for h in hs if h != rama_pub]
    if not otras:
        sin_otra_rama += 1
        print("%-44s %-16s %-6d %-6d %s" % ((slug + "/" + ruta)[:44], rama_pub,
                                            len(hs), 0, "rama unica"))
        continue
    hallazgos = []
    for h in otras[:6]:                      # tope: 6 ramas por repo
        otro = raw(slug, h, ruta)
        if otro is None:
            continue
        mismo_titulo = titulo(otro) == titulo(base)
        hallazgos.append({"rama": h, "bytes": len(otro.encode()),
                          "titulo": titulo(otro), "mismo_titulo": mismo_titulo})
    existe = [x for x in hallazgos if True]
    dif = [x for x in hallazgos if not x["mismo_titulo"]]
    if existe:
        con_otra.append({"slug": slug, "ruta": ruta, "rama_pub": rama_pub,
                         "titulo_pub": titulo(base), "otras": hallazgos})
    if dif:
        difieren.append({"slug": slug, "ruta": ruta, "rama_pub": rama_pub,
                         "titulo_pub": titulo(base), "divergentes": dif})
    print("%-44s %-16s %-6d %-6d %s" % (
        (slug + "/" + ruta)[:44], rama_pub, len(hs), len(existe),
        ("🔴 TITULO DIFIERE en %d" % len(dif)) if dif else
        ("mismo titulo en %d" % len(existe) if existe else "no existe en otras")))

out = {"filas_publicadas": len(filas), "filas_barridas": batch if (batch := barridas) else 0,
       "rama_unica": sin_otra_rama,
       "con_el_fichero_en_OTRA_rama": len(con_otra),
       "con_TITULO_DIVERGENTE": len(difieren),
       "divergentes": difieren, "errores": err}
print()
print("barridas=%d · rama unica=%d · el fichero existe en otra rama=%d · TITULO DIFIERE=%d · errores=%d"
      % (barridas, sin_otra_rama, len(con_otra), len(difieren), len(err)))
json.dump(out, open(os.path.join(R, "pasada127_divergencia_rama.json"), "w"),
          ensure_ascii=False, indent=1)
