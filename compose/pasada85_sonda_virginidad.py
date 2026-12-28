#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 85 (travel).

Plano nominado por la pasada 84 (seccion 639, nominacion literal):
EL PELDANO DE 10^3, QUE SIGUE SIN UN SOLO CASO.
El patron 98 quedo publicado con TRES peldanos y una cifra en cada uno salvo el
de en medio: clase 10^1-10^2 (47 agentes de Changi, cero codigo), clase 10^4
(20.000 agentes de carga CASS, codigo del PRINCIPAL) y clase >=10^5 (parte
usuaria europea, codigo del OBLIGADO). La banda que nomino la 83 era 10^3-10^4
y lo medido cayo en su borde SUPERIOR.

Pregunta falsable heredada, literal: existe una obligacion de viaje con
poblacion obligada de clase 10^3 EXACTA y, si existe, quien escribe su codigo
-- el principal, el obligado, o nadie?

Candidatos que la 84 dejo MEDIDOS Y NOMBRADOS (mismo emisor, IATA/CASS, para que
el contraste con los 20.000 se mida con el EMISOR CONSTANTE):
  - 221 GSSA
  - 245 aerolineas CASS de exportacion
  - 89 operaciones CASS de exportacion
Candidatos que esta pasada ANADE para buscar el 10^3 exacto (otros emisores):
  - ATOL del CAA britanico, "seller of travel" estatal de EE.UU., operador de
    viaje combinado de la UE, titular de licencia de explotacion aerea.

Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion 10 / 82-L1 : se mide EN LOS DOS IDIOMAS **y en el INDICE DE CABECERAS**.
Obligacion 6 / 127-R4 : toda cabecera no-cero se LEE antes de contarla.
Obligacion 6 (nueva 61): TOKEN CON GUION ENTRECOMILLADO -- aqui se anota cuales
                        de estos terminos son HOMOGRAFOS conocidos antes de
                        gastar una busqueda en ellos (`arc`, `bsp`, `aoc`, `bond`).
"""
import re, subprocess, unicodedata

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

# PELD=vocabulario del peldano; CASS=candidatos nombrados por la 84;
# UK/US/UE/AIR=candidatos nuevos de 10^3; GEN=homografo conocido;
# CTL=control inventado -- si aparece, la sonda esta rota.
TERMS = [
    ("peldano de 10",                "PELD"),
    ("clase 10",                     "PELD"),
    ("poblacion obligada",           "PELD"),
    ("obligated population",         "PELD"),
    ("umbral de poblacion",          "PELD"),
    ("gssa",                         "CASS"),
    ("general sales agent",          "CASS"),
    ("agente general de ventas",     "CASS"),
    ("cass",                         "CASS"),
    ("atol",                         "UK"),
    ("air travel organiser",         "UK"),
    ("air travel organisers licence","UK"),
    ("caa",                          "UK"),
    ("civil aviation authority",     "UK"),
    ("seller of travel",             "US"),
    ("vendedor de viajes",           "US"),
    ("arc accredited",               "US"),
    ("travel agency register",       "US"),
    ("package travel",               "UE"),
    ("viaje combinado",              "UE"),
    ("insolvency protection",        "UE"),
    ("proteccion por insolvencia",   "UE"),
    ("garantia por insolvencia",     "UE"),
    ("tour operator",                "UE"),
    ("operador turistico",           "UE"),
    ("agencia de viajes",            "UE"),
    ("operating licence",            "AIR"),
    ("licencia de explotacion",      "AIR"),
    ("air operator certificate",     "AIR"),
    ("certificado de operador aereo","AIR"),
    ("aerodrome certificate",        "AIR"),
    ("arc",                          "GEN"),
    ("bsp",                          "GEN"),
    ("aoc",                          "GEN"),
    ("bond",                         "GEN"),
    ("bonded",                       "GEN"),
    ("licence",                      "GEN"),
    ("licencia",                     "GEN"),
    ("operator",                     "GEN"),
    ("atol seller of travel qqq",    "CTL"),
    ("gssa peldano zzyzx",           "CTL"),
    ("viaje combinado inexistente xyz", "CTL"),
]

def count_word(needle, hay):
    """anclaje a palabra en los DOS extremos. `.*` nunca `[^\\n]` (89-D6 de retail)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

print("=" * 90)
print(f"SONDA DE VIRGINIDAD -- pasada 85 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 90)
print(f"{'termino':<36}{'sentido':<8}{'prosa':>7}{'cabecera':>10}  veredicto")
print("-" * 90)

verde = rojo = 0
cab_no_cero = []
for term, sense in TERMS:
    tf = fold(term)
    prosa = sum(count_word(tf, v) for v in CORPUS_F.values())
    cab = [(p, n, l) for p, n, l, lf in HEAD_F if count_word(tf, lf)]
    if sense == "CTL":
        ok = (prosa == 0 and not cab)
        verde += ok; rojo += (not ok)
        ver = "OK control muerto" if ok else "*** ROJO: CONTROL VIVO ***"
    elif prosa == 0:
        ver = "VIRGEN"
    elif not cab:
        ver = "citado, nunca titulado"
    else:
        ver = f"OCUPADO ({len(cab)} cabecera/s) -- LEER"
    if cab and sense != "CTL":
        cab_no_cero.append((term, cab))
    print(f"{term:<36}{sense:<8}{prosa:>7}{len(cab):>10}  {ver}")

print("-" * 90)
print(f"controles inventados: VERDE {verde} / ROJO {rojo}")

print()
print("=" * 90)
print("OBLIGACION 6 / 127-R4: TODA CABECERA NO-CERO SE LEE ANTES DE CONTARLA")
print("=" * 90)
if not cab_no_cero:
    print("  ninguna cabecera no-cero: nada que leer.")
for term, cab in cab_no_cero:
    print(f"\n  '{term}' -- {len(cab)} cabecera/s:")
    for p, n, l in cab[:5]:
        print(f"    {p}:{n}  {l[:100]}")
    if len(cab) > 5:
        print(f"    ... y {len(cab)-5} mas")

print()
print("=" * 90)
print("REPARTO DE IDIOMA (obligacion 10): el par es/en del MISMO concepto")
print("=" * 90)
PARES = [("poblacion obligada", "obligated population"),
         ("viaje combinado", "package travel"),
         ("proteccion por insolvencia", "insolvency protection"),
         ("agencia de viajes", "travel agency"),
         ("licencia de explotacion", "operating licence"),
         ("agente general de ventas", "general sales agent")]
for es, en in PARES:
    a = sum(count_word(fold(es), v) for v in CORPUS_F.values())
    b = sum(count_word(fold(en), v) for v in CORPUS_F.values())
    print(f"  {es:<30} {a:>5}   |   {en:<28} {b:>5}")
