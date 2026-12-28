#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad — pasada 84 (travel).

Plano nominado por la pasada 83 (seccion 630, nominacion literal):
LA ZONA INTERMEDIA DEL UMBRAL -- poblacion obligada de clase 10^3-10^4.
El patron 96 quedo publicado con un caso a cada lado del hueco y NINGUNO dentro:
clase 10^2 (47 agentes de Changi, cero codigo) y clase >=10^5 (parte usuaria de
la 81-82, con codigo). Candidatos que la 83 dejo NOMBRADOS, no supuestos:
  - transitarios / agentes de carga aerea IATA
  - operadores de asistencia en tierra ("ground handler" aviation = 1)
  - veterinarios habilitados para refrendo oficial (SENASICA MVRA, G83-5)

Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion 5 / 82-L1  : se mide EN LOS DOS IDIOMAS **y en el INDICE DE CABECERAS**.
Obligacion 6 / 127-R4 : toda cabecera no-cero se LEE antes de contarla.
Obligacion 1 / 83-L1  : una cota se publica con su PRECISION DE PAGINA, nunca
                        con su ratio -- aqui no hay cota de GitHub todavia, pero
                        se deja el hueco explicito para no rellenarlo luego.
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
    """minusculas sin tildes: `transitario` y `TRANSITARIO` son el mismo termino,
    y `asistencia en tierra` no puede depender de como se escribio un acento."""
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

CORPUS_F = {p: fold(v) for p, v in CORPUS.items()}
HEAD_F = [(p, n, l, fold(l)) for p, n, l in HEAD]

# sentido: CARGA=transitario/agente de carga; TIERRA=asistencia en tierra;
# VET=veterinario habilitado; POB=vocabulario del umbral; GEN=homografo conocido;
# CTL=control inventado -- si aparece, la sonda esta rota.
TERMS = [
    ("freight forwarder",            "CARGA"),
    ("forwarder",                    "CARGA"),
    ("transitario",                  "CARGA"),
    ("agente de carga",              "CARGA"),
    ("cargo agent",                  "CARGA"),
    ("iata cargo agent",             "CARGA"),
    ("cass",                         "CARGA"),
    ("agente acreditado",            "CARGA"),
    ("accredited agent",             "CARGA"),
    ("air waybill",                  "CARGA"),
    ("carta de porte",               "CARGA"),
    ("ground handling",              "TIERRA"),
    ("ground handler",               "TIERRA"),
    ("asistencia en tierra",         "TIERRA"),
    ("handling agent",               "TIERRA"),
    ("agente de asistencia",         "TIERRA"),
    ("groundhandling",               "TIERRA"),
    ("senasica",                     "VET"),
    ("mvra",                         "VET"),
    ("veterinario acreditado",       "VET"),
    ("veterinario habilitado",       "VET"),
    ("accredited veterinarian",      "VET"),
    ("official veterinarian",        "VET"),
    ("refrendo oficial",             "VET"),
    ("official endorsement",         "VET"),
    ("poblacion obligada",           "POB"),
    ("obligated population",         "POB"),
    ("umbral de poblacion",          "POB"),
    ("iata",                         "GEN"),
    ("cargo",                        "GEN"),
    ("handling",                     "GEN"),
    ("handler",                      "GEN"),
    ("agente",                       "GEN"),
    ("veterinary",                   "GEN"),
    ("forwarding",                   "GEN"),
    ("transitario acreditado iata xyz", "CTL"),
    ("ground handler mvra senasica qqq", "CTL"),
    ("zzyzx travel plane",           "CTL"),
]

def count_word(needle, hay):
    """anclaje a palabra en los DOS extremos. `.*` nunca `[^\\n]` (89-D6)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

print("=" * 86)
print(f"SONDA DE VIRGINIDAD -- pasada 84 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 86)
print(f"{'termino':<36}{'sentido':<8}{'prosa':>7}{'cabecera':>10}  veredicto")
print("-" * 86)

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

print("-" * 86)
print(f"controles inventados: VERDE {verde} / ROJO {rojo}")

print()
print("=" * 86)
print("OBLIGACION 6 / 127-R4: TODA CABECERA NO-CERO SE LEE ANTES DE CONTARLA")
print("=" * 86)
if not cab_no_cero:
    print("  ninguna cabecera no-cero: nada que leer.")
for term, cab in cab_no_cero:
    print(f"\n  '{term}' -- {len(cab)} cabecera/s:")
    for p, n, l in cab[:6]:
        print(f"    {p}:{n}  {l[:104]}")
    if len(cab) > 6:
        print(f"    ... y {len(cab)-6} mas")
