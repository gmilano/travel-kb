#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 87 (travel).

Plano nominado por la pasada 86 (seccion 661, nominacion literal):
SEPARAR EL ENDPOINT DE LA POBLACION, QUE ES LA CONFUSION QUE QUEDA.

Pregunta falsable heredada, literal: existe un padron de obligados del viaje con
ENDPOINT y poblacion de clase <=10^3, o uno SIN endpoint y poblacion >=10^5?
Basta UNO de los dos para separar las variables.
Obligacion 68 (nueva de la 86): busquese ADEMAS, y PREFERENTEMENTE, una
COMPARACION QUE MANTENGA LA POBLACION CONSTANTE Y VARIE EL ENDPOINT -- que es lo
que funciono en la 86 y lo que la busqueda de excepciones no dio.

Candidatos que la 86 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) OTRAS categorias obligadas de Cadastur -- comparten endpoint y pais y
      VARIAN la poblacion (guias 47.819 contra agencias 50.494, ambas 10^4:
      hace falta una categoria PEQUENA del mismo padron).
  (b) padron de guias de turismo de un pais SIN endpoint, para cruzar con (a).
  (c) registros de operador turistico de Portugal (RNAVT) y Espana, no tocados
      por esta KB y en la region donde el endpoint falta.
  (d) `prhost/fnrh-sdk` apunta a la API FNRH del MinTur brasileno -- un padron de
      HUESPEDES, no de prestadores: poblacion de clase >=10^6 CON endpoint, que
      si se confirma mueve la tabla dos ordenes de magnitud. El mas barato.

Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion 14 (heredada 10): EN LOS DOS IDIOMAS y en el INDICE DE CABECERAS.
   Pagada CINCO veces; la 86 midio `api publica` 27 contra `public api` 0.
   ESTA PASADA ANADE EL PORTUGUES, porque (a) y (d) son brasilenos y (c) es
   portugues: un par es/en no cubre `hospedes` ni `agentes de viagens`.
Obligacion 7 (nueva 63/86): EL CONTROL POSITIVO VA PEGADO A CADA CERO, NO UNA
   VEZ AL FINAL. Aqui: cada SENTIDO (eje) lleva su propio control positivo y se
   declara NO CONCLUYENTE POR EJE, no globalmente -- endurecimiento sobre la 86,
   que tenia los 4 positivos en una sola bolsa.
Obligacion 69 (nueva de la 86): UNA OBLIGACION ESCRITA EN PROSA NO CAMBIA UN
   INSTRUMENTO: HAY QUE EDITAR EL INSTRUMENTO. Por eso lo de arriba esta en el
   codigo de abajo y no solo en este comentario.
Obligacion 73 (nueva de la 86, `86-D3`): UNA MISMA CADENA SE COMPRUEBA DE UNA
   SOLA MANERA DENTRO DEL MISMO GUION -- aqui `count_word` y nada mas.
"""
import re, subprocess, unicodedata, sys, collections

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

# HOSP = candidato (d): el padron de HUESPEDES (poblacion >=10^6 con endpoint)
# CATE = candidato (a): otras categorias obligadas del MISMO padron Cadastur
# IBER = candidato (c): Portugal y Espana, region sin endpoint
# POBL = el eje POBLACION, que es lo que esta pasada viene a separar
# MED  = ya medido por la 86 -- control POSITIVO, debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- (d) padron de huespedes -------------------------------------------
    ("fnrh",                              "HOSP"),
    ("prhost",                            "HOSP"),
    ("ficha nacional de registro de hospedes", "HOSP"),
    ("hospedes",                          "HOSP"),
    ("huespedes",                         "HOSP"),
    ("guest registry",                    "HOSP"),
    ("registro de huespedes",             "HOSP"),
    ("meios de hospedagem",               "HOSP"),
    # --- (a) otras categorias obligadas del mismo padron --------------------
    ("acampamento turistico",             "CATE"),
    ("parque tematico",                   "CATE"),
    ("organizadora de eventos",           "CATE"),
    ("transportadora turistica",          "CATE"),
    ("casa de espetaculos",               "CATE"),
    ("prestador de infraestrutura",       "CATE"),
    ("categoria obligada",                "CATE"),
    # --- (c) Iberia: la region donde falta el endpoint ----------------------
    ("rnavt",                             "IBER"),
    ("registo nacional de agentes de viagens", "IBER"),
    ("turismo de portugal",               "IBER"),
    ("agentes de viagens",                "IBER"),
    ("turespana",                         "IBER"),
    ("registro de agencias de viajes",    "IBER"),
    ("codigo identificativo",             "IBER"),
    # --- el eje POBLACION ---------------------------------------------------
    ("clase de poblacion",                "POBL"),
    ("orden de magnitud",                 "POBL"),
    ("poblacion pequena",                 "POBL"),
    ("population class",                  "POBL"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) --------------------
    ("cadastur",                          "MED"),   # positivo de CATE y HOSP
    ("endpoint",                          "MED"),   # positivo del eje que se separa
    ("poblacion obligada",                "MED"),   # positivo de POBL
    ("atol",                              "MED"),   # positivo de IBER/EMEA
    # --- controles inventados ----------------------------------------------
    ("fnrh qqzzyx",                       "CTL"),
    ("rnavt zzyzx",                       "CTL"),
    ("clase de poblacion inexistente xyz", "CTL"),
]

# cada EJE declara cual de los MED es su control positivo pegado (obligacion 7)
POSITIVO_DE_EJE = {"HOSP": "cadastur", "CATE": "cadastur",
                   "IBER": "atol", "POBL": "poblacion obligada"}

def count_word(needle, hay):
    """anclaje a palabra en los DOS extremos. `.*` nunca `[^\\n]` (89-D6 de retail)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

print("=" * 96)
print(f"SONDA DE VIRGINIDAD -- pasada 87 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 96)
print(f"{'termino':<42}{'eje':<7}{'prosa':>7}{'cabecera':>10}  veredicto")
print("-" * 96)

verde = rojo = 0
prosa_de = {}
cab_no_cero = []
for term, sense in TERMS:
    tf = fold(term)
    prosa = sum(count_word(tf, v) for v in CORPUS_F.values())
    cab = [(p, n, l) for p, n, l, lf in HEAD_F if count_word(tf, lf)]
    prosa_de[term] = prosa
    if sense == "CTL":
        ok = (prosa == 0 and not cab)
        verde += ok; rojo += (not ok)
        ver = "OK control muerto" if ok else "*** ROJO: CONTROL VIVO ***"
    elif sense == "MED":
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
    print(f"{term:<42}{sense:<7}{prosa:>7}{len(cab):>10}  {ver}")

print("-" * 96)
print(f"controles inventados (deben morir): VERDE {verde} / ROJO {rojo}")

# --- obligacion 7: el positivo PEGADO A CADA EJE, no una vez al final -------
print()
print("=" * 96)
print("OBLIGACION 7 (63/86, ENDURECIDA): UN CONTROL POSITIVO POR EJE, NO UNO GLOBAL")
print("=" * 96)
ejes = collections.defaultdict(list)
for term, sense in TERMS:
    if sense in POSITIVO_DE_EJE:
        ejes[sense].append(term)
no_concluyentes = []
for eje in sorted(ejes):
    pos = POSITIVO_DE_EJE[eje]
    n_pos = prosa_de[pos]
    ceros = [t for t in ejes[eje] if prosa_de[t] == 0]
    estado = "CONCLUYENTE" if n_pos > 0 else "*** NO CONCLUYENTE ***"
    if n_pos == 0:
        no_concluyentes.append(eje)
    print(f"  eje {eje:<6} {len(ceros):>2} de {len(ejes[eje]):>2} terminos a CERO  "
          f"| positivo pegado '{pos}' = {n_pos:<5} => {estado}")
if no_concluyentes:
    print(f"*** EJES NO CONCLUYENTES: {no_concluyentes} -- sus ceros no distinguen")
    print("*** 'virgen' de 'el instrumento no leyo nada' (89-D2 de retail).")
    sys.exit(1)

print()
print("=" * 96)
print("OBLIGACION 6 / 127-R4: TODA CABECERA NO-CERO SE LEE ANTES DE CONTARLA")
print("=" * 96)
if not cab_no_cero:
    print("  ninguna cabecera no-cero: nada que leer.")
for term, cab in cab_no_cero:
    print(f"\n  '{term}' -- {len(cab)} cabecera/s:")
    for p, n, l in cab[:6]:
        print(f"    {p}:{n}  {l[:104]}")
    if len(cab) > 6:
        print(f"    ... y {len(cab)-6} mas")

print()
print("=" * 96)
print("REPARTO DE IDIOMA (obligacion 14) -- esta pasada anade el PORTUGUES,")
print("porque los candidatos (a) y (d) son brasilenos y (c) es portugues.")
print("=" * 96)
TRIPLES = [("huespedes",            "guest",             "hospedes"),
           ("alojamiento",          "lodging",           "hospedagem"),
           ("agencia de viajes",    "travel agency",     "agentes de viagens"),
           ("padron",               "registry",          "cadastro"),
           ("poblacion obligada",   "obligated population", "poblacao obrigada"),
           ("punto de acceso",      "endpoint",          "ponto de acesso")]
print(f"  {'castellano':<24}{'n':>5}   {'ingles':<22}{'n':>5}   {'portugues':<22}{'n':>5}")
for es, en, pt in TRIPLES:
    a = sum(count_word(fold(es), v) for v in CORPUS_F.values())
    b = sum(count_word(fold(en), v) for v in CORPUS_F.values())
    c = sum(count_word(fold(pt), v) for v in CORPUS_F.values())
    print(f"  {es:<24}{a:>5}   {en:<22}{b:>5}   {pt:<22}{c:>5}")
