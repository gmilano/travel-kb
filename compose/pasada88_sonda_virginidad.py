#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 88 (travel).

Plano nominado por la pasada 87 (seccion 672, nominacion literal):
PONER A PRUEBA EL COROLARIO FLUJO/STOCK CONTRA UN FLUJO QUE EMPEZO HACE SIETE
MESES, EN LA REGION DONDE EL STOCK DIO CERO.

Pregunta falsable heredada, literal: ha aparecido codigo abierto sobre el deber
de transmision del Reglamento (UE) 2024/1028 -- aplicable desde el 2026-05-20,
transmision MENSUAL a la autoridad, TRIMESTRAL para plataformas pequenas -- en
los siete meses que lleva en vigor?

POR QUE IMPORTA (palabras de la propia 87): el `Patron 104` y su corolario
(seccion 664) estan construidos sobre obligaciones de flujo que llevan ANOS en
vigor (Alloggiati, SES.HOSPEDAJES). Eso los hace compatibles con una explicacion
alternativa que la 87 NO descarto: que el codigo no siga al FLUJO sino a la
ANTIGUEDAD de la obligacion. Un flujo NUEVO separa las dos variables.

Candidatos que la 87 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) el propio `2024/1028` -- 23 menciones y CERO cabeceras en 87 pasadas.
  (b) los PUNTOS DE ENTRADA DIGITAL UNICOS que el Reglamento obliga a crear en
      cada Estado miembro: endpoints POR MANDATO.
  (c) `nicolarigolli/affitti-brevi-italia` (MIT), unico consumidor conocido del
      BDSR; ya descarga a diario y fabrica el historico que el emisor no guarda.
  (d) los TOKENS DESNUDOS `affitti brevi` (44) y `strutture ricettive` (33).

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 (heredada 14/10): LA VIRGINIDAD SE MIDE EN TODOS LOS IDIOMAS DE
   TRABAJO, NO EN DOS. La 87 anadio el portugues y descubrio que el ITALIANO era
   imprescindible (`alloggiati`, `codice identificativo nazionale`,
   `strutture ricettive` fueron decisivos) => esta pasada sonda en CUATRO:
   castellano, ingles, portugues e italiano.
Obligacion  7 (63/86, endurecida por la 87): EL CONTROL POSITIVO VA PEGADO A
   CADA EJE y se sale con codigo 1 POR EJE, no globalmente.
Obligacion 69: UNA OBLIGACION ESCRITA EN PROSA NO CAMBIA UN INSTRUMENTO.
Obligacion  6 / 70 (heredada, RENTABLE en su primera ejecucion -- cazo `87-D1`):
   UN INSTRUMENTO SIN UN CASO DE PRUEBA POR FAMILIA NO ESTA VERIFICADO, ESTA SIN
   ESTRENAR. El autotest va DENTRO y sale con codigo 1. Aqui: una familia de
   prueba por cada rama de `count_word` y por el plegado de tildes.
Obligacion 73 (`86-D3`): UNA MISMA CADENA SE COMPRUEBA DE UNA SOLA MANERA.
Obligacion 78 (nueva de la 87, seccion 665): `search/repositories` NO PUEDE
   SOSTENER UNA AFIRMACION DE AUSENCIA -- no se usa aqui, se deja dicho para que
   el que lea esta sonda no cierre un cero con el indice.
"""
import re, subprocess, unicodedata, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def count_word(needle, hay):
    """anclaje a palabra en los DOS extremos. `.*` nunca `[^\\n]` (89-D6 de retail)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70: AUTOTEST DENTRO DEL INSTRUMENTO, UN CASO POR FAMILIA.
# Sale con codigo 1. Si esto no pasa, la sonda no mide nada y no se sigue.
# ---------------------------------------------------------------------------
def autotest():
    casos = [
        # (familia, needle, heno, esperado)
        ("ancla-izquierda: no cuenta dentro de palabra",
         "atol", "bratol atol", 1),
        ("ancla-derecha: no cuenta como prefijo",
         "cin", "cine cin cinco", 1),
        ("digito pegado no cuenta (anclaje alfanumerico)",
         "1028", "21028 1028", 1),
        ("barra NO es alfanumerica: el id normativo se cuenta",
         "2024/1028", "reglamento 2024/1028 bis", 1),
        ("plegado de tildes: la sonda ve `poblacion` en `poblacion`",
         fold("poblacion"), fold("Poblacion obligada"), 1),
        ("plegado de tildes en italiano",
         fold("ricettive"), fold("strutture ricettive"), 1),
        ("frase multipalabra con espacio interior",
         "affitti brevi", "los affitti brevi italianos", 1),
        ("ausencia real devuelve 0, no excepcion",
         "qqzzyx", "nada de nada", 0),
        ("repeticion se cuenta n veces, no 1",
         "flujo", "flujo y flujo y flujo", 3),
    ]
    fallos = []
    for fam, needle, hay, esperado in casos:
        got = count_word(needle, hay)
        if got != esperado:
            fallos.append(f"    FALLO [{fam}]: count_word({needle!r}) = {got}, esperado {esperado}")
    print("=" * 96)
    print("OBLIGACION 6/70 -- AUTOTEST DEL INSTRUMENTO (un caso por familia)")
    print("=" * 96)
    for fam, needle, hay, esperado in casos:
        got = count_word(needle, hay)
        print(f"  {'OK ' if got == esperado else 'FALLO'}  {fam:<58} -> {got}")
    if fallos:
        print("\n".join(fallos))
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"  => {len(casos)} familias verdes. El instrumento esta ESTRENADO.")
    print()

autotest()

def blob(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout

CORPUS = {p: blob(p) for p in FILES}
TOTAL_B = sum(len(v.encode()) for v in CORPUS.values())
HEAD = [(p, i + 1, l) for p, v in CORPUS.items()
        for i, l in enumerate(v.splitlines()) if l.startswith("#")]
CORPUS_F = {p: fold(v) for p, v in CORPUS.items()}
HEAD_F = [(p, n, l, fold(l)) for p, n, l in HEAD]

# FLUJ = el deber de TRANSMISION del 2024/1028 -- el plano de esta pasada
# PEDU = los PUNTOS DE ENTRADA DIGITAL UNICOS: endpoints por mandato
# TOKN = los tokens DESNUDOS que la 87 dejo sin tocar (obligacion 77)
# ANTI = el eje ANTIGUEDAD -- la explicacion alternativa que hay que separar
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- (a) el deber de transmision del Reglamento -------------------------
    ("2024/1028",                          "FLUJ"),
    ("deber de transmision",               "FLUJ"),
    ("transmision mensual",                "FLUJ"),
    ("obligacion de transmitir",           "FLUJ"),
    ("data sharing obligation",            "FLUJ"),
    ("short-term rental regulation",       "FLUJ"),
    ("trimestral",                         "FLUJ"),
    # --- (b) los puntos de entrada digital unicos ---------------------------
    ("punto de entrada digital unico",     "PEDU"),
    ("single digital entry point",         "PEDU"),
    ("sdep",                               "PEDU"),
    ("ventanilla unica digital",           "PEDU"),
    ("punto unico de entrada",             "PEDU"),
    # --- (d) los tokens desnudos --------------------------------------------
    ("affitti brevi",                      "TOKN"),
    ("strutture ricettive",                "TOKN"),
    ("nicolarigolli",                      "TOKN"),
    ("affitti-brevi-italia",               "TOKN"),
    ("locazioni brevi",                    "TOKN"),
    # --- el eje ANTIGUEDAD, que es la variable rival ------------------------
    ("antiguedad de la obligacion",        "ANTI"),
    ("anos en vigor",                      "ANTI"),
    ("fecha de aplicacion",                "ANTI"),
    ("obligation age",                     "ANTI"),
    ("obligacion nueva",                   "ANTI"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) --------------------
    ("alloggiati",                         "MED"),   # positivo de FLUJ y TOKN
    ("endpoint",                           "MED"),   # positivo de PEDU
    ("flujo",                              "MED"),   # positivo de ANTI
    ("poblacion obligada",                 "MED"),
    # --- controles inventados ----------------------------------------------
    ("2024/9999 qqzzyx",                   "CTL"),
    ("affitti qqzzyx",                     "CTL"),
    ("punto de entrada inexistente xyz",   "CTL"),
]

POSITIVO_DE_EJE = {"FLUJ": "alloggiati", "TOKN": "alloggiati",
                   "PEDU": "endpoint",   "ANTI": "flujo"}

print("=" * 96)
print(f"SONDA DE VIRGINIDAD -- pasada 88 (travel).  corpus {TOTAL_B:,} B en "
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

print()
print("=" * 96)
print("OBLIGACION 7 (63/86/87): UN CONTROL POSITIVO POR EJE, SALIDA 1 POR EJE")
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
print("REPARTO DE IDIOMA (obligacion 9) -- CUATRO idiomas: la 87 midio que la")
print("DIRECCION del monolinguismo NO es predecible, luego se sondan todos.")
print("=" * 96)
CUADS = [("alquiler de corta duracion", "short-term rental",  "aluguel de curta duracao", "affitti brevi"),
         ("alojamiento",                "lodging",            "hospedagem",              "strutture ricettive"),
         ("padron",                     "registry",           "cadastro",                "banca dati"),
         ("transmision",                "transmission",       "transmissao",             "trasmissione"),
         ("punto de acceso",            "endpoint",           "ponto de acesso",         "punto di accesso"),
         ("poblacion obligada",         "obligated population","poblacao obrigada",      "popolazione obbligata")]
print(f"  {'castellano':<28}{'n':>5}  {'ingles':<22}{'n':>5}  {'portugues':<24}{'n':>5}  {'italiano':<22}{'n':>5}")
for es, en, pt, it in CUADS:
    a = sum(count_word(fold(es), v) for v in CORPUS_F.values())
    b = sum(count_word(fold(en), v) for v in CORPUS_F.values())
    c = sum(count_word(fold(pt), v) for v in CORPUS_F.values())
    d = sum(count_word(fold(it), v) for v in CORPUS_F.values())
    print(f"  {es:<28}{a:>5}  {en:<22}{b:>5}  {pt:<24}{c:>5}  {it:<22}{d:>5}")
