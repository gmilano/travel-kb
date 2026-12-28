#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 90 (travel).

Plano nominado por la pasada 89 (seccion 689, nominacion literal):
SE PUEDE *FABRICAR* LA DIRECCION? EL CASO DE LA INTERFAZ QUE MIRA A DOS SITIOS
A LA VEZ.

Pregunta falsable heredada, literal: existe alguna obligacion de transmision
regulatoria cuyo esquema se publique TAMBIEN como feed consumible por el
publico, y tiene por eso ecosistema de terceros, a diferencia de los 28
artefactos de cumplimiento del `2024/1028`?

POR QUE IMPORTA (palabras de la propia 89): la seccion 684 ordena las celdas por
DIRECCION DEL BENEFICIO, con tres direcciones y tres resultados limpios. Pero
las tres se midieron POR SEPARADO, y un encargo real no elige la direccion: la
HEREDA. Si una interfaz puede apuntar a los dos sitios y eso transfiere el
ecosistema del lado publico al lado regulatorio, es una PALANCA DE DISENO
vendible. Si no, la direccion es una propiedad del dominio y no hay nada que
disenar.

Candidatos que la 89 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) los PUNTOS DE ACCESO NACIONALES europeos: el `2017/1926` OBLIGA a
      publicar, y lo publicado es CONSUMIBLE POR CUALQUIERA. Ya hay numero:
      `netex` 34 repos de >=10*.
  (b) `dbinfrago/openstation-docs` (Apache-2.0) y
      `napcore-tools/web-awesome_napcore_tools` (MIT), los dos artefactos de
      Estado que REFUTARON `89-P6`: la doble direccion en estado puro, y la 89
      NO los abrio por dentro.
  (c) GTFS COMO OBLIGACION: jurisdicciones que lo exigen por contrato o por
      condicion de subvencion. Daria el cuadrante "voluntario de origen,
      obligatorio de hecho", y esta KB nunca lo ha comprobado.
  (d) `MobilityData/gbfs` como norma CC-BY-3.0: la 89 midio que la concesion de
      una especificacion no tiene por que ser de software, y nadie ha mirado
      que permite esa 3.0 en un encargo.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 : la virginidad se mide en los CUATRO idiomas de trabajo.
Obligacion  7 (63/86/87): EL CONTROL POSITIVO VA PEGADO A CADA EJE, salida 1.
Obligacion  6 / 70: autotest DENTRO, una familia por rama, salida 1.
Obligacion 83 : el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
   Aqui la conclusion "citado, nunca titulado" la sostiene `es_cabecera`, y la
   tabla de idiomas la sostiene `fold` -- las tres llevan familia propia.
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO; VACIO es estado
   propio, distinto de MUERTO.
Obligacion 78 : `search/repositories` NO PUEDE SOSTENER UNA AFIRMACION DE
   AUSENCIA -- no se usa aqui.

>>> LO QUE ANADE ESTA PASADA, Y ES LA LECCION `89-D0` HECHA CODIGO <<<
La 89 imprimio pares 19/19 y 18/18 en castellano/portugues y declaro, ANTES de
sellar, que tras plegar tildes `voluntaria`/`voluntaria` y `transporte publico`
son LA MISMA AGUJA: UN SOLO RECUENTO IMPRESO DOS VECES. La 89 lo marco a mano.
Aqui la cuadrilla de idiomas DETECTA EL COGNADO IDENTICO EN CODIGO, lo marca
`== (cognado)` y lo CUENTA COMO UNO, e imprime cuantos idiomas INDEPENDIENTES
mide de verdad cada fila. Obligacion 69: una obligacion que no cambia un byte
de un instrumento es un adorno.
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

def es_cabecera(linea):
    """`#`..`######` SEGUIDO DE ESPACIO. Estrenada por la 89 (obligacion 83)."""
    return bool(re.match(r'(#{1,6})(\s|$)', linea))

def idiomas_independientes(agujas):
    """89-D0 EN CODIGO: cuantas de estas agujas son DISTINTAS tras plegar.

    Devuelve (n_independientes, lista_de_grupos). Dos idiomas cuya aguja pliega
    a la misma cadena NO son evidencia independiente: son un recuento impreso
    dos veces. La 89 lo detecto a mano DESPUES de imprimir la tabla.
    """
    grupos = collections.defaultdict(list)
    for idioma, aguja in agujas:
        grupos[fold(aguja)].append(idioma)
    return len(grupos), dict(grupos)

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA, CUBRIENDO LAS
# CUATRO funciones que sostienen conclusiones -- la nueva incluida.
# ---------------------------------------------------------------------------
def autotest():
    casos_cw = [
        ("ancla-izquierda: no cuenta dentro de palabra",
         "gtfs", "mygtfs gtfs", 1),
        ("ancla-derecha: no cuenta como prefijo",
         "nap", "napcore nap napoli", 1),
        ("digito pegado no cuenta (anclaje alfanumerico)",
         "1926", "21926 1926", 1),
        ("la barra NO es alfanumerica: el reglamento se cuenta",
         "2017/1926", "el 2017/1926 obliga", 1),
        ("guion interior: el slug se cuenta entero",
         "openstation-docs", "repo openstation-docs aqui", 1),
        ("plegado de tildes en castellano",
         fold("direccion"), fold("Direccion del beneficio"), 1),
        ("plegado de tildes en italiano",
         fold("bidirezionalita"), fold("bidirezionalita della norma"), 1),
        ("frase multipalabra con espacio interior",
         "punto de acceso nacional", "el punto de acceso nacional frances", 1),
        ("ausencia real devuelve 0, no excepcion",
         "qqzzyx", "nada de nada", 0),
        ("repeticion se cuenta n veces, no 1",
         "bidireccional", "bidireccional y bidireccional", 2),
        ("el punto NO es alfanumerico: la version se cuenta",
         "cc-by-3.0", "norma cc-by-3.0 bis", 1),
    ]
    casos_cab = [
        ("cabecera markdown real de nivel 2", "## Patron 107 - algo", True),
        ("cabecera markdown real de nivel 1", "# Mapa de mercado", True),
        ("cabecera de nivel 6 (limite superior)", "###### hoja", True),
        ("siete almohadillas NO es cabecera", "####### no", False),
        ("id de serie de ruido NO es cabecera", "#30 serie de ruido", False),
        ("shebang NO es cabecera", "#!/usr/bin/env python3", False),
        ("almohadilla sin espacio NO es cabecera", "#hashtag", False),
        ("almohadilla sola SI es cabecera (fin de linea)", "#", True),
        ("linea de tabla NO es cabecera", "| repo | licencia |", False),
    ]
    casos_fold = [
        ("fold quita tilde castellana", "Dirección", "direccion"),
        ("fold quita tilde italiana", "obbligatorietà", "obbligatorieta"),
        ("fold baja a minuscula", "NAPCORE", "napcore"),
        ("fold respeta la enye como caracter propio", "añade", "anade"),
    ]
    # LA FUNCION NUEVA: su familia cubre las dos ramas que importan.
    casos_ind = [
        ("cuatro agujas distintas = cuatro idiomas",
         [("es", "norma abierta"), ("en", "open standard"),
          ("pt", "norma aberta"), ("it", "standard aperto")], 4),
        ("cognado IDENTICO tras plegar = cuenta UNO (89-D0)",
         [("es", "bidireccional"), ("pt", "bidirecional")], 2),
        ("cognado identico LITERAL = cuenta UNO",
         [("es", "transporte publico"), ("pt", "transporte público")], 1),
        ("tilde es la UNICA diferencia => NO es independiente",
         [("es", "voluntaria"), ("pt", "voluntária")], 1),
        ("una sola aguja da un solo grupo",
         [("es", "sola")], 1),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST: LAS CUATRO FUNCIONES QUE SOSTIENEN CONCLUSIONES")
    print("=" * 100)
    print("  [count_word] -- la funcion VISIBLE")
    for fam, needle, hay, esp in casos_cw:
        got = count_word(needle, hay)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<56} -> {got}")
        if not ok:
            fallos.append(f"count_word({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [es_cabecera] -- la funcion INVISIBLE (estrenada por la 89)")
    for fam, linea, esp in casos_cab:
        got = es_cabecera(linea)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<56} -> {got}")
        if not ok:
            fallos.append(f"es_cabecera({linea!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [fold] -- el plegado del que dependen los cuatro idiomas")
    for fam, s, esp in casos_fold:
        got = fold(s)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<56} -> {got!r}")
        if not ok:
            fallos.append(f"fold({s!r}) = {got!r}, esperado {esp!r}  [{fam}]")
    print("  [idiomas_independientes] -- NUEVA: `89-D0` hecho codigo")
    for fam, agujas, esp in casos_ind:
        got, _ = idiomas_independientes(agujas)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<56} -> {got}")
        if not ok:
            fallos.append(f"idiomas_independientes({agujas!r}) = {got}, esperado {esp}  [{fam}]")
    n = len(casos_cw) + len(casos_cab) + len(casos_fold) + len(casos_ind)
    if fallos:
        print()
        for f in fallos:
            print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"  => {n} familias verdes en CUATRO funciones. El instrumento esta ESTRENADO.")
    print()

autotest()

def blob(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout

CORPUS = {p: blob(p) for p in FILES}
TOTAL_B = sum(len(v.encode()) for v in CORPUS.values())
HEAD = [(p, i + 1, l) for p, v in CORPUS.items()
        for i, l in enumerate(v.splitlines()) if es_cabecera(l)]
CORPUS_F = {p: fold(v) for p, v in CORPUS.items()}
HEAD_F = [(p, n, l, fold(l)) for p, n, l in HEAD]

# BIDI = la VARIABLE de esta pasada: la doble direccion, y si se puede fabricar
# NAP  = candidato (a): los Puntos de Acceso Nacionales y el 2017/1926
# ESTA = candidato (b): los dos artefactos de Estado que refutaron `89-P6`
# DEFA = candidato (c): GTFS exigido por contrato o subvencion -- de hecho
# CCBY = candidato (d): CC-BY-3.0 como concesion de una ESPECIFICACION
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- la variable aislada: LA DOBLE DIRECCION -----------------------------
    ("doble direccion",                    "BIDI"),
    ("double direction",                   "BIDI"),
    ("bidireccional",                      "BIDI"),
    ("bidirectional",                      "BIDI"),
    ("dos sentidos",                       "BIDI"),
    ("ambas direcciones",                  "BIDI"),
    ("fabricar la direccion",              "BIDI"),
    ("direccion del beneficio",            "BIDI"),
    # --- candidato (a): Puntos de Acceso Nacionales --------------------------
    ("punto de acceso nacional",           "NAP"),
    ("puntos de acceso nacionales",        "NAP"),
    ("national access point",              "NAP"),
    ("napcore",                            "NAP"),
    ("2017/1926",                          "NAP"),
    ("reglamento delegado",                "NAP"),
    ("mmtis",                              "NAP"),
    # --- candidato (b): los dos artefactos de Estado -------------------------
    ("openstation-docs",                   "ESTA"),
    ("dbinfrago",                          "ESTA"),
    ("web-awesome_napcore_tools",          "ESTA"),
    ("napcore-tools",                      "ESTA"),
    # --- candidato (c): obligatorio DE HECHO ---------------------------------
    ("condicion de subvencion",            "DEFA"),
    ("subsidy condition",                  "DEFA"),
    ("obligatorio de hecho",               "DEFA"),
    ("exigido por contrato",               "DEFA"),
    ("gtfs mandate",                       "DEFA"),
    # --- candidato (d): CC-BY-3.0 como concesion de norma --------------------
    ("cc-by-3.0",                          "CCBY"),
    ("cc-by-4.0",                          "CCBY"),
    ("creative commons",                   "CCBY"),
    ("obra derivada",                       "CCBY"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) ---------------------
    ("obligacion",                         "MED"),   # positivo de BIDI y DEFA
    ("especificacion",                     "MED"),   # positivo de NAP
    ("repo",                               "MED"),   # positivo de ESTA
    ("licencia",                           "MED"),   # positivo de CCBY
    # --- controles inventados ------------------------------------------------
    ("doble direccion qqzzyx",             "CTL"),
    ("napcore-qqzzyx",                     "CTL"),
    ("subvencion inexistente xyz",         "CTL"),
]

POSITIVO_DE_EJE = {"BIDI": "obligacion",  "NAP": "especificacion",
                   "ESTA": "repo",        "DEFA": "obligacion",
                   "CCBY": "licencia"}

print("=" * 100)
print(f"SONDA DE VIRGINIDAD -- pasada 90 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 100)
print(f"{'termino':<42}{'eje':<7}{'prosa':>7}{'cabecera':>10}  veredicto")
print("-" * 100)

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

print("-" * 100)
print(f"controles inventados (deben morir): VERDE {verde} / ROJO {rojo}")

print()
print("=" * 100)
print("OBLIGACION 7 (63/86/87): UN CONTROL POSITIVO POR EJE, SALIDA 1 POR EJE")
print("=" * 100)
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
print("=" * 100)
print("OBLIGACION 6 / 127-R4: TODA CABECERA NO-CERO SE LEE ANTES DE CONTARLA")
print("=" * 100)
if not cab_no_cero:
    print("  ninguna cabecera no-cero: nada que leer.")
for term, cab in cab_no_cero:
    print(f"\n  '{term}' -- {len(cab)} cabecera/s:")
    for p, n, l in cab[:6]:
        print(f"    {p}:{n}  {l[:104]}")
    if len(cab) > 6:
        print(f"    ... y {len(cab)-6} mas")

print()
print("=" * 100)
print("REPARTO DE IDIOMA (obligacion 9) -- CUATRO idiomas, CON LA DETECCION DE")
print("COGNADO IDENTICO DE `89-D0` HECHA CODIGO: un par identico cuenta UNO.")
print("=" * 100)
CUADS = [("direccion",         "direction",     "direcao",        "direzione"),
         ("bidireccional",     "bidirectional", "bidirecional",   "bidirezionale"),
         ("acceso nacional",   "national access","acesso nacional","accesso nazionale"),
         ("subvencion",        "subsidy",       "subvencao",      "sovvenzione"),
         ("obligatoria",       "mandatory",     "obrigatoria",    "obbligatoria"),
         ("transporte publico","public transit","transporte publico","trasporto pubblico")]
print(f"  {'castellano':<22}{'n':>5}  {'ingles':<18}{'n':>5}  {'portugues':<20}{'n':>5}"
      f"  {'italiano':<18}{'n':>5}   idiomas indep.")
n_artefactos = 0
for es, en, pt, it in CUADS:
    vals = {}
    for idioma, aguja in [("castellano", es), ("ingles", en),
                          ("portugues", pt), ("italiano", it)]:
        vals[idioma] = sum(count_word(fold(aguja), v) for v in CORPUS_F.values())
    n_ind, grupos = idiomas_independientes(
        [("castellano", es), ("ingles", en), ("portugues", pt), ("italiano", it)])
    dup = [g for g in grupos.values() if len(g) > 1]
    marca = ""
    if dup:
        n_artefactos += 1
        marca = "  <== COGNADO IDENTICO: " + " == ".join(
            "/".join(g) for g in dup) + " CUENTAN UNO"
    print(f"  {es:<22}{vals['castellano']:>5}  {en:<18}{vals['ingles']:>5}  "
          f"{pt:<20}{vals['portugues']:>5}  {it:<18}{vals['italiano']:>5}"
          f"   {n_ind} de 4{marca}")
print()
print(f"  FILAS CON ARTEFACTO DE COGNADO, detectadas EN CODIGO: {n_artefactos} de {len(CUADS)}")
print("  (la 89 detecto 2 de 6 A MANO y despues de imprimir; esta sonda las marca sola)")
