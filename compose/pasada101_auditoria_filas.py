#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoria de la nominacion 1 -- pasada 101 (travel). LECTURA LOCAL, CERO RED.

OBLIGACION 111: una afirmacion HEREDADA es una hipotesis y se AUDITA antes de
sellar sobre ella. La 100 sello sobre la premisa "cero red" de su nominacion 1
y la premisa era FALSA (`100-D6`). Esta pasada hereda:

  "83 filas son corregibles" + 83 pares (fichero, linea, familia, repo)

y la pregunta que NADIE ha hecho es si esos numeros de linea SIGUEN apuntando a
la fila que dicen. La 100 MIDIO antes de insertar y ESCRIBIO despues; sus ocho
ficheros crecieron en la misma pasada. Es `retail` `89-G2` exactamente: *esta el
valor `recorded` EN la fila del slug, en el fichero que la tabla CITA?*

Clases de veredicto por fila:
  ANCLA_OK     la linea citada nombra el repo Y publica la familia desnuda
  DESPLAZADA   el repo+familia existe en el fichero, pero en OTRA linea
  YA_CORREGIDA la linea nombra el repo y YA trae version (p.ej. las 5 EUPL)
  AUSENTE      ni la linea ni el fichero sostienen la afirmacion
"""
import json, os, re, sys

RES = "compose/pasada100_version_resultado.json"
d = json.load(open(RES, encoding="utf-8"))
filas, repos = d["filas_corregibles"], d["repos"]

print(f"HEREDADO: {len(filas)} filas · {len(repos)} repositorios\n")

# --- 0. que guarda `repos`? (obligacion 116: re-derivar antes de usar) -----
k0 = sorted(repos)[0]
print(f"  forma de `repos`: {k0!r} -> {json.dumps(repos[k0], ensure_ascii=False)[:220]}")

con_version = {k: v for k, v in repos.items()
               if isinstance(v, dict) and v.get("version")}
print(f"  repositorios con `version` no vacia: {len(con_version)} de {len(repos)}\n")

cache = {}
def lineas(p):
    if p not in cache:
        cache[p] = open(p, encoding="utf-8").read().split("\n")
    return cache[p]

# una familia esta DESNUDA si aparece sin digito pegado detras
def desnuda(txt, fam):
    return re.search(rf'(?<![\w-]){re.escape(fam)}(?![\w./-]*\d)', txt) is not None
def versionada(txt, fam):
    return re.search(rf'(?<![\w-]){re.escape(fam)}[- ]?\d', txt) is not None

ver = {"ANCLA_OK": [], "DESPLAZADA": [], "YA_CORREGIDA": [], "AUSENTE": []}
for p, n, fam, slug in filas:
    ls = lineas(p)
    txt = ls[n-1] if 0 < n <= len(ls) else ""
    short = slug.split("/")[-1]
    if slug in txt or short in txt:
        if versionada(txt, fam) and not desnuda(txt, fam):
            ver["YA_CORREGIDA"].append((p, n, fam, slug)); continue
        if desnuda(txt, fam):
            ver["ANCLA_OK"].append((p, n, fam, slug)); continue
    hits = [i+1 for i, l in enumerate(ls)
            if (slug in l or short in l) and desnuda(l, fam)]
    if hits:
        ver["DESPLAZADA"].append((p, n, fam, slug, hits))
    else:
        ver["AUSENTE"].append((p, n, fam, slug))

print("  VEREDICTO POR FILA (la pregunta de `89-G2` de retail):")
for k in ("ANCLA_OK", "DESPLAZADA", "YA_CORREGIDA", "AUSENTE"):
    print(f"    {k:<13} {len(ver[k]):>3} de {len(filas)}")

if ver["DESPLAZADA"]:
    print("\n  🔴 DESPLAZADAS (la linea citada NO sostiene la afirmacion):")
    for p, n, fam, slug, hits in ver["DESPLAZADA"][:12]:
        print(f"     {p}:{n} dice `{fam}` de {slug} -> vive en {hits[:4]}"
              f" (desfase {hits[0]-n:+d})")
if ver["AUSENTE"]:
    print("\n  ⬜ AUSENTES:")
    for p, n, fam, slug in ver["AUSENTE"][:12]:
        print(f"     {p}:{n} `{fam}` {slug}")
if ver["YA_CORREGIDA"]:
    print("\n  ✅ YA CORREGIDAS por la 100:")
    for p, n, fam, slug in ver["YA_CORREGIDA"][:12]:
        print(f"     {p}:{n} `{fam}` {slug}")

# --- cuantas filas son EDITABLES de verdad: ancla o desplazada CON version -
editable = 0
for k in ("ANCLA_OK", "DESPLAZADA"):
    for f in ver[k]:
        slug = f[3]
        v = repos.get(slug) or {}
        if isinstance(v, dict) and v.get("version"):
            editable += 1
print(f"\n  🥇 FILAS CON ANCLA SOSTENIDA **Y** VERSION LEIDA DISPONIBLE: {editable}")
json.dump({k: v for k, v in ver.items()},
          open("compose/pasada101_auditoria_filas.json", "w"),
          indent=1, ensure_ascii=False)
print("  escrito compose/pasada101_auditoria_filas.json")
