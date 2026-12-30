#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 (travel) — REGLA DE PERTENENCIA del corpus de cuerpos. Mide `133-P3`.

Nominacion 2 de la 132. CERO RED: solo cuerpos ya cacheados.

🔴 El filo que el sobre se puso: una regla escrita DESPUES de ver el residuo es una
regla ajustada al resultado. Por eso la regla se enuncia SIN NOMBRAR NI UN FICHERO:

  R1 (PERTENENCIA)  un cuerpo pertenece al corpus de CONCESIONES si su NOMBRE
                    promete una concesion. Un nombre de documentacion no la promete.
  R2 (POBLACION)    un cuerpo procedente del repositorio que esta KB usa como
                    CONJUNTO DE VALIDACION no es poblacion de medida (`Patron 267`).
  R3 (CLASES)       dentro del corpus, un cuerpo cae en exactamente una clase:
                      CONCESION   nombra familia Y otorga
                      PUNTERO     nombra familia y NO otorga (remite a otro sitio)
                      PROCEDENCIA no nombra familia y no otorga: avisa de autoria
                      RESIDUO     ninguna de las anteriores  <- esto es lo que se cuenta

🔑 Los PUNTEROS son ACIERTOS del lector, no fallos. Quedan DENTRO del corpus y
   contados como aciertos; no se les saca del denominador para adelgazar el residuo.
"""
import json, os, re, glob, importlib.util, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

# R1: nombres que PROMETEN una concesion (sin nombrar ningun fichero concreto)
PROMETE = re.compile(r'(^|__)(licen[cs]e|licen[cs]ing|copying|unlicense)'
                     r'([._-][a-z0-9.]*)?$', re.I)
# R1 (negativo): nombres de DOCUMENTACION -- no prometen concesion
DOCUMENTA = re.compile(r'(^|__)(readme|changelog|contributing|authors|notice)'
                       r'([._-][a-z0-9.]*)?$', re.I)
# R2: el repositorio que esta KB usa como conjunto de validacion
VALIDACION = re.compile(r'^spdx_license-list-data__', re.I)
# R3: una PROCEDENCIA avisa de autoria sin nombrar familia ni otorgar
PROCEDENCIA = re.compile(r'copyright\s*\(c\)|\(c\)\s*\d{4}|^\s*copyright\b', re.I | re.M)

dirs = sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
cuerpos = {}
for d in dirs:
    for p in sorted(glob.glob(os.path.join(d, "*"))):
        if os.path.isfile(p):
            cuerpos[os.path.basename(p)] = p      # mismo nombre => mismo objeto

clas = collections.Counter(); detalle = collections.defaultdict(list)
for nom, ruta in sorted(cuerpos.items()):
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    base = nom.rsplit("__", 1)[-1]
    if VALIDACION.match(nom):
        c = "VALIDACION"
    elif DOCUMENTA.search(base) or not PROMETE.search(base):
        c = "NO_MIEMBRO"
    else:
        fam, _ = L.familia(txt)
        ok, v, q, neg = L.concede(txt)
        if fam and ok:          c = "CONCESION"
        elif fam and not ok:    c = "PUNTERO"
        elif q:                 c = "PUNTERO"
        elif PROCEDENCIA.search(txt) and not fam: c = "PROCEDENCIA"
        else:                   c = "RESIDUO"
    clas[c] += 1
    detalle[c].append(nom)

print(f"cuerpos cacheados totales: {len(cuerpos)}  (de {len(dirs)} directorios)")
for c in ["CONCESION", "PUNTERO", "PROCEDENCIA", "RESIDUO", "NO_MIEMBRO", "VALIDACION"]:
    print(f"  {c:12s} {clas[c]:4d}")
print(f"\n133-P3: RESIDUO = {clas['RESIDUO']}  (bar sellado: < 3)")
for n in detalle["RESIDUO"]:
    print("   residuo:", n)
json.dump({"n_cuerpos": len(cuerpos), "clases": dict(clas),
           "detalle": {k: v for k, v in detalle.items()}},
          open(os.path.join(AQUI, "pasada133_membresia.json"), "w",
               encoding="utf-8"), indent=1, ensure_ascii=False)
