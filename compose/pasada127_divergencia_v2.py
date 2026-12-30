#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- `127-P4` EXTENDIDA y con DOS UNIDADES DE COMPARACION.

Dos arreglos sobre la v1:
  127-D4  el bar sellado dice «>= 30 filas» y el TSV que nombra tiene 29.
          Se AMPLIA el corpus con filas publicadas en `repos/foundations.md`.
  127-D5  la «linea de titulo» incluia la linea de COPYRIGHT, asi que la grafia de
          un NOMBRE PROPIO contaba como divergencia de licencia (AxelUser/carry-fit:
          «Aleksey» vs «Alexey», MIT en las dos, 1071 B en las dos).
          Se compara por DOS unidades y se publican las dos. `Patrón 244`.
"""
import subprocess, os, json, csv, re, sys

R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v3 as L

EXTRA = [("Project-OSRM/osrm-backend", "master", "LICENSE.TXT"),
         ("komoot/photon", "master", "LICENSE"),
         ("valhalla/valhalla", "master", "COPYING"),
         ("motis-project/motis", "master", "LICENSE"),
         ("embabel/tripper", "main", "LICENSE"),
         ("jpatokal/openflights", "master", "data/LICENSE")]


def titulo2(txt):   # unidad v1: primeras 2 lineas NO VACIAS (incluye copyright)
    return " \u00b7 ".join([l.strip() for l in txt.splitlines() if l.strip()][:2])[:110]


def raw(slug, rama, ruta):
    r = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}",
                        "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, ruta)],
                       capture_output=True, text=True)
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2 or p[1].strip() != "200":
        return None
    return p[0] if len(p[0].strip()) >= 20 else None


def ramas(slug):
    r = subprocess.run(["git", "ls-remote", "--heads", "https://github.com/%s.git" % slug],
                       capture_output=True, text=True, timeout=45)
    return sorted({l.split("refs/heads/")[1].strip()
                   for l in r.stdout.splitlines() if "refs/heads/" in l}) if r.returncode == 0 else []


filas = [(f["slug"], f["rama"], f["ruta"]) for f in
         csv.DictReader(open(os.path.join(R, "pasada125_cardinalidad.tsv"), encoding="utf-8"),
                        delimiter="\t") if f["concede"] == "CONCESION"] + EXTRA
print("corpus: %d filas (29 del TSV + %d de foundations) -- el bar pedia >= 30\n" % (len(filas), len(EXTRA)))
print("%-44s %-6s %-6s %-22s %s" % ("slug/ruta", "ramas", "otras", "dif. por TITULO", "dif. por FAMILIA"))
print("-" * 118)

barridas, dif_tit, dif_fam, err = 0, [], [], []
for slug, rama_pub, ruta in filas:
    hs = ramas(slug)
    base = raw(slug, rama_pub, ruta) if hs else None
    if base is None:
        err.append({"slug": slug, "ruta": ruta, "motivo": "no releible" if hs else "sin ramas"})
        continue
    barridas += 1
    fam_base = L.familia(base)[0]
    t_base = titulo2(base)
    dt, df = [], []
    for h in [x for x in hs if x != rama_pub][:6]:
        otro = raw(slug, h, ruta)
        if otro is None:
            continue
        if titulo2(otro) != t_base:
            dt.append({"rama": h, "titulo": titulo2(otro)})
        f2 = L.familia(otro)[0]
        if f2 != fam_base:
            df.append({"rama": h, "familia": f2, "familia_pub": fam_base})
    if dt: dif_tit.append({"slug": slug, "ruta": ruta, "titulo_pub": t_base, "ramas": dt})
    if df: dif_fam.append({"slug": slug, "ruta": ruta, "familia_pub": fam_base, "ramas": df})
    print("%-44s %-6d %-6d %-22s %s" % ((slug + "/" + ruta)[:44], len(hs),
          len([x for x in hs if x != rama_pub]),
          ("🔴 %d ramas" % len(dt)) if dt else "-",
          ("🔴 %d ramas" % len(df)) if df else "-"))

out = {"corpus": len(filas), "barridas": barridas,
       "divergen_por_TITULO": len(dif_tit), "divergen_por_FAMILIA": len(dif_fam),
       "detalle_titulo": dif_tit, "detalle_familia": dif_fam, "errores": err}
print()
print("barridas=%d  ·  divergen por TITULO=%d  ·  divergen por FAMILIA=%d  ·  errores=%d"
      % (barridas, len(dif_tit), len(dif_fam), len(err)))
print()
print("🔑 LA UNIDAD DECIDE EL NUMERO:", len(dif_tit), "por titulo vs", len(dif_fam), "por familia.")
json.dump(out, open(os.path.join(R, "pasada127_divergencia_v2.json"), "w"),
          ensure_ascii=False, indent=1)
