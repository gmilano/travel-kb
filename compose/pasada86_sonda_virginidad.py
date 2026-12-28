#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 86 (travel).

Plano nominado por la pasada 85 (seccion 648, nominacion literal):
ROMPER LA CONFUSION ENTRE "PADRON CON API" Y "REGION".

Pregunta falsable heredada, literal: existe un padron de poblacion obligada del
viaje CON API publica y CERO repositorios, o uno SIN API con ecosistema abierto?
Basta UNO de los dos para separar las variables.

Candidatos que la 85 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) registros de operador turistico nordicos y de Paises Bajos
      (`rejsegarantifonden`, `SGR reisgarantie`) -- ya medidos a 0 de CODIGO por
      la pasada 15; falta saber si tienen API.
  (b) padron de Cadastur de OTRA categoria obligada (guias, 47.819) -- comparte
      API y REGION con las agencias, luego mantiene constantes las dos variables
      confundidas mientras cambia el OFICIO.
  (c) registros de agencia de viaje de Mexico y Colombia -- la celda LATAM que
      `G85-1` dejo sin medir.

Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion 10 / 82-L1 : se mide EN LOS DOS IDIOMAS y en el INDICE DE CABECERAS.
Obligacion 6 / 127-R4 : toda cabecera no-cero se LEE antes de contarla.
Obligacion 1 (nueva 62, `85-D1`): UN CONTROL NEGATIVO CUYA SALIDA COINCIDE CON LA
   DE LOS DATOS NO ES UN CONTROL. Aqui se aplica DENTRO del instrumento: los
   controles inventados (CTL) deben dar 0 Y ADEMAS debe haber al menos un
   termino POSITIVO distinto de cero, o la sonda se declara NO CONCLUYENTE --
   que es exactamente el defecto `89-D2` de retail (tres aserciones negativas
   pasaron mientras el instrumento no leia fichero alguno).
"""
import re, subprocess, unicodedata, sys

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def blob(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout

CORPUS = {p: blob(p) for p in FILES}
TOTAL_B = sum(len(v.encode()) for v in CORPUS.values())
HEAD = [(p, i + 1, l) for p, v in CORPUS.items()
        for i, l in enumerate(v.splitlines()) if l.startswith("#")]

def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

CORPUS_F = {p: fold(v) for p, v in CORPUS.items()}
HEAD_F = [(p, n, l, fold(l)) for p, n, l in HEAD]

# API  = el eje que esta pasada viene a separar de la region
# NORD = candidato (a): esquemas nordicos / NL, 0 de codigo ya medido
# GUIA = candidato (b): otra categoria obligada del MISMO padron con API
# LAT  = candidato (c): la celda LATAM sin medir
# MED  = concepto ya medido por la 85 -- debe salir OCUPADO (control positivo)
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    ("api publica",                      "API"),
    ("public api",                       "API"),
    ("padron legible",                   "API"),
    ("machine readable",                 "API"),
    ("legible por maquina",              "API"),
    ("datos abiertos",                   "API"),
    ("open data",                        "API"),
    ("rest api",                         "API"),
    ("dados abertos",                    "API"),
    ("rejsegarantifonden",               "NORD"),
    ("sgr reisgarantie",                 "NORD"),
    ("garantiefonds",                    "NORD"),
    ("reisgarantie",                     "NORD"),
    ("resegarantilagen",                 "NORD"),
    ("kammarkollegiet",                  "NORD"),
    ("reisegarantifondet",               "NORD"),
    ("pakkereiser",                      "NORD"),
    ("guia de turismo",                  "GUIA"),
    ("guia turistico",                   "GUIA"),
    ("tour guide",                       "GUIA"),
    ("tourist guide",                    "GUIA"),
    ("guia de turismo registrado",       "GUIA"),
    ("guiamento",                        "GUIA"),
    ("registro nacional de turismo",     "LAT"),
    ("rnt",                              "LAT"),
    ("prestadores de servicios turisticos", "LAT"),
    ("confecamaras",                     "LAT"),
    ("sectur",                           "LAT"),
    ("registro nacional de turistas",    "LAT"),
    ("fontur",                           "LAT"),
    ("mincit",                           "LAT"),
    # control POSITIVO: lo que la 85 midio y publico. Si esto diera 0, el
    # instrumento no esta leyendo el corpus (89-D2 de retail).
    ("cadastur",                         "MED"),
    ("poblacion obligada",               "MED"),
    ("atol",                             "MED"),
    ("padron",                           "MED"),
    # controles inventados
    ("rejsegarantifonden qqzzyx",        "CTL"),
    ("registro nacional de turismo zzyzx", "CTL"),
    ("api publica inexistente xyz",      "CTL"),
]

def count_word(needle, hay):
    """anclaje a palabra en los DOS extremos. `.*` nunca `[^\\n]` (89-D6 de retail)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

print("=" * 94)
print(f"SONDA DE VIRGINIDAD -- pasada 86 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 94)
print(f"{'termino':<40}{'sentido':<8}{'prosa':>7}{'cabecera':>10}  veredicto")
print("-" * 94)

verde = rojo = 0
positivos_vivos = 0
cab_no_cero = []
for term, sense in TERMS:
    tf = fold(term)
    prosa = sum(count_word(tf, v) for v in CORPUS_F.values())
    cab = [(p, n, l) for p, n, l, lf in HEAD_F if count_word(tf, lf)]
    if sense == "CTL":
        ok = (prosa == 0 and not cab)
        verde += ok; rojo += (not ok)
        ver = "OK control muerto" if ok else "*** ROJO: CONTROL VIVO ***"
    elif sense == "MED":
        if prosa > 0:
            positivos_vivos += 1
        ver = (f"OK control POSITIVO vivo ({len(cab)} cab.)" if prosa > 0
               else "*** ROJO: CONTROL POSITIVO MUERTO ***")
        if prosa == 0:
            rojo += 1
    elif prosa == 0:
        ver = "VIRGEN"
    elif not cab:
        ver = "citado, nunca titulado"
    else:
        ver = f"OCUPADO ({len(cab)} cabecera/s) -- LEER"
    if cab and sense != "CTL":
        cab_no_cero.append((term, cab))
    print(f"{term:<40}{sense:<8}{prosa:>7}{len(cab):>10}  {ver}")

print("-" * 94)
print(f"controles inventados (deben morir): VERDE {verde} / ROJO {rojo}")
print(f"controles POSITIVOS vivos (obligacion 62): {positivos_vivos} de 4")
if positivos_vivos == 0:
    print("*** SONDA NO CONCLUYENTE: ningun positivo vivo => los ceros de arriba")
    print("*** no distinguen 'virgen' de 'el instrumento no leyo nada'.")
    sys.exit(1)

print()
print("=" * 94)
print("OBLIGACION 6 / 127-R4: TODA CABECERA NO-CERO SE LEE ANTES DE CONTARLA")
print("=" * 94)
if not cab_no_cero:
    print("  ninguna cabecera no-cero: nada que leer.")
for term, cab in cab_no_cero:
    print(f"\n  '{term}' -- {len(cab)} cabecera/s:")
    for p, n, l in cab[:6]:
        print(f"    {p}:{n}  {l[:104]}")
    if len(cab) > 6:
        print(f"    ... y {len(cab)-6} mas")

print()
print("=" * 94)
print("REPARTO DE IDIOMA (obligacion 10): el par es/en del MISMO concepto")
print("=" * 94)
PARES = [("datos abiertos", "open data"),
         ("api publica", "public api"),
         ("legible por maquina", "machine readable"),
         ("guia de turismo", "tour guide"),
         ("registro nacional de turismo", "national tourism registry"),
         ("padron", "registry")]
for es, en in PARES:
    a = sum(count_word(fold(es), v) for v in CORPUS_F.values())
    b = sum(count_word(fold(en), v) for v in CORPUS_F.values())
    print(f"  {es:<32} {a:>5}   |   {en:<30} {b:>5}")
