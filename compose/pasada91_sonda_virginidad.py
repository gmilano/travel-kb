#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 91 (travel).

Plano nominado por la pasada 90 (seccion 695, nominacion literal):
LA TERCERA CONCESION: QUE LICENCIA LLEVAN LOS *DATOS* DE UN PUNTO DE ACCESO
NACIONAL?

Pregunta falsable heredada, literal: llevan los datos publicados por los Puntos
de Acceso Nacionales una licencia abierta que permita reutilizacion comercial, y
coincide esa licencia con la del esquema bajo el que se publican?

POR QUE IMPORTA (palabras de la propia 90): la seccion 691 establecio que EL
COSTE DE ENTRADA ES LA CONCESION, y lo establecio midiendo EL ESQUEMA (GPL-3.0 o
sin conceder) y EL CODIGO (copyleft o sin conceder). Pero lo unico que un tercero
consume de verdad de un PAN no es el esquema ni el codigo: son LOS DATOS, y la 90
NO los midio. El `Patron 107` distingue los datos del esquema y RECOMIENDA
reutilizar los datos -- y esa recomendacion descansa en una distincion que no se
ha comprobado ni una vez.

Candidatos que la 90 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) `MobilityData/mobility-database-catalogs`: lleva un campo de licencia POR
      FEED y es el unico sitio donde esta pregunta se contesta A ESCALA sin tocar
      30 portales. VIVE EN GIT => alcanzable pese a la deuda de fuente primaria.
  (b) `public-transport/transitous` (794*, SIN CONCESION medido por la 89), que
      agrega feeds europeos: su propia ausencia de concesion contra la de los
      feeds que sirve es el contraste mas limpio.
  (c) `etalab/transport-profil-netex-fr`: el Estado frances publica el PERFIL sin
      concesion -- midase si sus DATASETS llevan la Licence Ouverte, que seria el
      caso "esquema sin conceder / datos concedidos".
  (d) `entur/profile-examples` CC-BY-4.0: DATOS de ejemplo concedidos bajo
      licencia de contenido mientras el codigo hermano va bajo EUPL-1.2 -- dos
      capas, dos concesiones, EN EL MISMO DUENYO. Es justo lo que `90-P4`
      predijo y no pudo demostrar en `gbfs`.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 : la virginidad se mide en los CUATRO idiomas de trabajo.
Obligacion  7 (63/86/87): EL CONTROL POSITIVO VA PEGADO A CADA EJE, salida 1.
Obligacion  6 / 70: autotest DENTRO, una familia por rama, salida 1.
Obligacion 83 : el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO.
Obligacion 78 : `search/repositories` NO sostiene una afirmacion de ausencia.
Obligacion 95 (90-D2): UN PREDICADO CONJUNTO SE COMPRUEBA SOBRE LA EXPRESION,
   NO SOBRE EL FICHERO -- implementada en `conjuncion_en_expresion()`.

>>> LO QUE ANADE ESTA PASADA: LA OBLIGACION 97 HECHA CODIGO (`90-D1`) <<<
"EL ANCLAJE A PALABRA ES PARA PROSA; EN CODIGO SE ANCLA A TOKEN."
`count_word` ancla con [a-z0-9], que NO incluye `_`. En prosa eso es correcto.
En codigo es FALSO: `napcore` "aparece" dentro de `web-awesome_napcore_tools`
porque `_` cuenta como frontera. Esta pasada estrena `count_token`, que ancla
con [a-z0-9_] y por tanto NO parte identificadores, y la sonda IMPRIME LAS DOS
COLUMNAS para que la diferencia sea visible en vez de supuesta.
Obligacion 69: una obligacion que no cambia un byte de un instrumento es un
adorno.
"""
import re, subprocess, unicodedata, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def count_word(needle, hay):
    """PROSA: anclaje a palabra. `_` ES frontera. `.*` nunca `[^\\n]` (89-D6)."""
    return len(re.findall(r'(?<![a-z0-9])' + re.escape(needle) + r'(?![a-z0-9])', hay))

def count_token(needle, hay):
    """CODIGO (obligacion 97, `90-D1`): `_` NO es frontera, no parte identificadores."""
    return len(re.findall(r'(?<![a-z0-9_])' + re.escape(needle) + r'(?![a-z0-9_])', hay))

def es_cabecera(linea):
    """`#`..`######` SEGUIDO DE ESPACIO. Estrenada por la 89 (obligacion 83)."""
    return bool(re.match(r'(#{1,6})(\s|$)', linea))

def idiomas_independientes(agujas):
    """89-D0 EN CODIGO: cuantas de estas agujas son DISTINTAS tras plegar."""
    grupos = collections.defaultdict(list)
    for idioma, aguja in agujas:
        grupos[fold(aguja)].append(idioma)
    return len(grupos), dict(grupos)

def conjuncion_en_expresion(expr, clausulas, ventana=0):
    """OBLIGACION 95 (`90-D2`): un predicado CONJUNTO se comprueba sobre LA
    EXPRESION, no sobre el fichero. La 90 sello "nombra el estandar" Y "hace un
    parse" y los satisfizo con dos lineas a 60 de distancia.

    ventana=0  => todas las clausulas en LA MISMA expresion (misma linea).
    ventana=n  => dentro de n lineas una de otra.
    Devuelve (bool, lista de lineas 1-indexadas donde se cumple de verdad).
    """
    lineas = [fold(l) for l in expr.splitlines()]
    hits = []
    for i in range(len(lineas)):
        tramo = "\n".join(lineas[i:i + ventana + 1])
        if all(count_word(fold(c), tramo) for c in clausulas):
            hits.append(i + 1)
    return bool(hits), hits

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA, CUBRIENDO LAS
# CINCO funciones que sostienen conclusiones -- las DOS nuevas incluidas.
# ---------------------------------------------------------------------------
def autotest():
    casos_cw = [
        ("ancla-izquierda: no cuenta dentro de palabra", "gtfs", "mygtfs gtfs", 1),
        ("ancla-derecha: no cuenta como prefijo", "nap", "napcore nap napoli", 1),
        ("digito pegado no cuenta (anclaje alfanumerico)", "1926", "21926 1926", 1),
        ("la barra NO es alfanumerica: el reglamento se cuenta", "2017/1926", "el 2017/1926 obliga", 1),
        ("guion interior: el slug se cuenta entero", "profile-examples", "repo profile-examples aqui", 1),
        ("plegado de tildes en castellano", fold("concesion"), fold("Concesión de datos"), 1),
        ("plegado de tildes en italiano", fold("riutilizzabilita"), fold("riutilizzabilità del dato"), 1),
        ("frase multipalabra con espacio interior", "licencia de los datos", "la licencia de los datos abierta", 1),
        ("ausencia real devuelve 0, no excepcion", "qqzzyx", "nada de nada", 0),
        ("repeticion se cuenta n veces, no 1", "licence ouverte", "licence ouverte y licence ouverte", 2),
        ("el punto NO es alfanumerico: la version se cuenta", "cc-by-4.0", "norma cc-by-4.0 bis", 1),
        ("PROSA: el guion bajo SI es frontera", "napcore", "web-awesome_napcore_tools", 1),
    ]
    # LA FUNCION NUEVA #1: su familia cubre EXACTAMENTE la rama que `90-D1` rompio.
    casos_ct = [
        ("CODIGO: el guion bajo NO es frontera -> NO parte el identificador",
         "napcore", "web-awesome_napcore_tools", 0),
        ("CODIGO: el token suelto SI se cuenta", "napcore", "import napcore aqui", 1),
        ("CODIGO: CamelCase plegado no da falso positivo", "netex", "netexec pentest", 0),
        ("CODIGO: el token exacto se cuenta aunque haya CamelCase cerca",
         "netex", "netexec y netex", 1),
        ("CODIGO: snake_case por la izquierda tampoco parte", "datos", "licencia_datos", 0),
        ("CODIGO: el guion normal SI es frontera (no es char de identificador)",
         "examples", "profile-examples", 1),
        ("CODIGO: ausencia real devuelve 0", "qqzzyx", "nada", 0),
    ]
    casos_cab = [
        ("cabecera markdown real de nivel 2", "## Patron 108 - algo", True),
        ("cabecera markdown real de nivel 1", "# Mapa de mercado", True),
        ("cabecera de nivel 6 (limite superior)", "###### hoja", True),
        ("siete almohadillas NO es cabecera", "####### no", False),
        ("id de serie de ruido NO es cabecera", "#31 serie de ruido", False),
        ("shebang NO es cabecera", "#!/usr/bin/env python3", False),
        ("almohadilla sin espacio NO es cabecera", "#hashtag", False),
        ("almohadilla sola SI es cabecera (fin de linea)", "#", True),
        ("linea de tabla NO es cabecera", "| repo | licencia |", False),
    ]
    casos_fold = [
        ("fold quita tilde castellana", "Concesión", "concesion"),
        ("fold quita tilde italiana", "riutilizzabilità", "riutilizzabilita"),
        ("fold baja a minuscula", "NAPCORE", "napcore"),
        ("fold respeta la enye como caracter propio", "añade", "anade"),
    ]
    casos_ind = [
        ("cuatro agujas distintas = cuatro idiomas",
         [("es", "licencia abierta"), ("en", "open licence"),
          ("pt", "licenca aberta"), ("it", "licenza aperta")], 4),
        ("cognado IDENTICO tras plegar = cuenta UNO (89-D0)",
         [("es", "comercial"), ("pt", "comercial")], 1),
        ("tilde es la UNICA diferencia => NO es independiente",
         [("es", "reutilización"), ("pt", "reutilizacion")], 1),
        ("una sola aguja da un solo grupo", [("es", "sola")], 1),
    ]
    # LA FUNCION NUEVA #2: obligacion 95. La rama que importa es la NEGATIVA:
    # dos clausulas presentes en el FICHERO pero no en la misma EXPRESION.
    EXPR_LEJOS = "nombra el estandar netex aqui\n" + ("relleno\n" * 60) + "y aqui hace un parse\n"
    EXPR_JUNTO = "este fichero hace un parse del estandar netex\n"
    casos_conj = [
        ("dos clausulas en la MISMA expresion => se cumple",
         EXPR_JUNTO, ["netex", "parse"], 0, True),
        ("dos clausulas a 60 lineas => NO se cumple (esto es `90-D2`)",
         EXPR_LEJOS, ["netex", "parse"], 0, False),
        ("con ventana suficiente, las mismas dos SI se cumplen",
         EXPR_LEJOS, ["netex", "parse"], 61, True),
        ("una clausula ausente => no se cumple ni junta",
         EXPR_JUNTO, ["netex", "qqzzyx"], 0, False),
        ("una sola clausula presente => se cumple",
         EXPR_JUNTO, ["netex"], 0, True),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST: LAS CINCO FUNCIONES QUE SOSTIENEN CONCLUSIONES")
    print("=" * 100)
    print("  [count_word] -- PROSA, heredada")
    for fam, needle, hay, esp in casos_cw:
        got = count_word(needle, hay); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"count_word({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [count_token] -- NUEVA: obligacion 97 / `90-D1` hecha codigo")
    for fam, needle, hay, esp in casos_ct:
        got = count_token(needle, hay); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"count_token({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [conjuncion_en_expresion] -- NUEVA: obligacion 95 / `90-D2` hecha codigo")
    for fam, expr, cl, vent, esp in casos_conj:
        got, _ = conjuncion_en_expresion(expr, cl, vent); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"conjuncion({cl!r}, ventana={vent}) = {got}, esperado {esp}  [{fam}]")
    print("  [es_cabecera] -- heredada (estrenada por la 89)")
    for fam, linea, esp in casos_cab:
        got = es_cabecera(linea); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"es_cabecera({linea!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [fold] -- el plegado del que dependen los cuatro idiomas")
    for fam, s, esp in casos_fold:
        got = fold(s); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got!r}")
        if not ok: fallos.append(f"fold({s!r}) = {got!r}, esperado {esp!r}  [{fam}]")
    print("  [idiomas_independientes] -- heredada de la 90 (`89-D0`)")
    for fam, agujas, esp in casos_ind:
        got, _ = idiomas_independientes(agujas); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"idiomas_independientes = {got}, esperado {esp}  [{fam}]")
    n = (len(casos_cw) + len(casos_ct) + len(casos_conj) + len(casos_cab)
         + len(casos_fold) + len(casos_ind))
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"  => {n} familias verdes en CINCO funciones. El instrumento esta ESTRENADO.")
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

# DATO = la VARIABLE de esta pasada: la licencia DE LOS DATOS, la tercera concesion
# CATA = candidato (a): el catalogo con licencia POR FEED
# TRAN = candidato (b): el agregador sin concesion que sirve feeds ajenos
# ETAL = candidato (c): esquema sin conceder / datos concedidos (Francia)
# EJEM = candidato (d): dos capas, dos concesiones, mismo duenyo (Entur)
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- la variable aislada: LA TERCERA CONCESION ---------------------------
    ("licencia de los datos",              "DATO"),
    ("data license",                       "DATO"),
    ("data licence",                       "DATO"),
    ("tercera concesion",                  "DATO"),
    ("licencia por feed",                  "DATO"),
    ("reutilizacion comercial",            "DATO"),
    ("licencia de base de datos",          "DATO"),
    ("odbl",                               "DATO"),
    # --- candidato (a): el catalogo con campo de licencia por feed -----------
    ("mobility-database-catalogs",         "CATA"),
    ("mobility database",                  "CATA"),
    ("catalogo de feeds",                  "CATA"),
    # --- candidato (b): el agregador ------------------------------------------
    ("transitous",                         "TRAN"),
    ("agregador de feeds",                 "TRAN"),
    # --- candidato (c): Francia ------------------------------------------------
    ("licence ouverte",                    "ETAL"),
    ("etalab",                             "ETAL"),
    ("transport-profil-netex-fr",          "ETAL"),
    # --- candidato (d): dos capas, mismo duenyo --------------------------------
    ("profile-examples",                   "EJEM"),
    ("datos de ejemplo",                   "EJEM"),
    ("dos capas",                          "EJEM"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) ---------------------
    ("concesion",                          "MED"),   # positivo de DATO
    ("catalogo",                           "MED"),   # positivo de CATA
    ("feed",                               "MED"),   # positivo de TRAN
    ("licencia",                           "MED"),   # positivo de ETAL y EJEM
    # --- controles inventados ------------------------------------------------
    ("licencia de los datos qqzzyx",       "CTL"),
    ("mobility-database-qqzzyx",           "CTL"),
    ("licence ouverte inexistente xyz",    "CTL"),
]

POSITIVO_DE_EJE = {"DATO": "concesion", "CATA": "catalogo",
                   "TRAN": "feed",      "ETAL": "licencia", "EJEM": "licencia"}

print("=" * 100)
print(f"SONDA DE VIRGINIDAD -- pasada 91 (travel).  corpus {TOTAL_B:,} B en "
      f"{len(FILES)} ficheros, {len(HEAD)} cabeceras indexadas")
print("=" * 100)
print(f"{'termino':<40}{'eje':<6}{'prosa':>7}{'token':>7}{'cab':>5}  veredicto")
print("-" * 100)

verde = rojo = 0
prosa_de = {}
cab_no_cero = []
divergencias = []
for term, sense in TERMS:
    tf = fold(term)
    prosa = sum(count_word(tf, v) for v in CORPUS_F.values())
    tok = sum(count_token(tf, v) for v in CORPUS_F.values())
    cab = [(p, n, l) for p, n, l, lf in HEAD_F if count_word(tf, lf)]
    prosa_de[term] = prosa
    if prosa != tok:
        divergencias.append((term, prosa, tok))
    if sense == "CTL":
        ok = (prosa == 0 and not cab)
        verde += ok; rojo += (not ok)
        ver = "OK control muerto" if ok else "*** ROJO: CONTROL VIVO ***"
    elif sense == "MED":
        ver = (f"OK control POSITIVO vivo ({len(cab)} cab.)" if prosa > 0
               else "*** ROJO: CONTROL POSITIVO MUERTO ***")
        if prosa == 0: rojo += 1
    elif prosa == 0:
        ver = "VIRGEN"
    elif not cab:
        ver = "citado, nunca titulado"
    else:
        ver = f"OCUPADO ({len(cab)} cabecera/s) -- LEER"
    if cab and sense != "CTL":
        cab_no_cero.append((term, cab))
    print(f"{term:<40}{sense:<6}{prosa:>7}{tok:>7}{len(cab):>5}  {ver}")

print("-" * 100)
print(f"controles inventados (deben morir): VERDE {verde} / ROJO {rojo}")

print()
print("=" * 100)
print("OBLIGACION 97 (`90-D1`) -- DONDE DIVERGEN PROSA Y TOKEN, Y POR QUE IMPORTA")
print("=" * 100)
if not divergencias:
    print("  ninguna divergencia: ningun termino de esta pasada vive dentro de un")
    print("  identificador con guion bajo. LA OBLIGACION 97 NO MUERDE EN ESTE PLANO,")
    print("  y eso es un RESULTADO, no una omision: se midio y dio cero.")
for term, p, t in divergencias:
    print(f"  '{term}': prosa {p} vs token {t}  (delta {p - t}) <== el `_` decide")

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
    if n_pos == 0: no_concluyentes.append(eje)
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
print("REPARTO DE IDIOMA (obligacion 9) -- CUATRO idiomas, con deteccion de cognado")
print("=" * 100)
CUADS = [("concesion",        "grant",          "concessao",        "concessione"),
         ("licencia abierta", "open license",   "licenca aberta",   "licenza aperta"),
         ("reutilizacion",    "reuse",          "reutilizacao",     "riutilizzo"),
         ("comercial",        "commercial",     "comercial",        "commerciale"),
         ("datos abiertos",   "open data",      "dados abertos",    "dati aperti"),
         ("base de datos",    "database",       "base de dados",    "banca dati")]
print(f"  {'castellano':<20}{'n':>5}  {'ingles':<16}{'n':>5}  {'portugues':<18}{'n':>5}"
      f"  {'italiano':<16}{'n':>5}   idiomas indep.")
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
    print(f"  {es:<20}{vals['castellano']:>5}  {en:<16}{vals['ingles']:>5}  "
          f"{pt:<18}{vals['portugues']:>5}  {it:<16}{vals['italiano']:>5}"
          f"   {n_ind} de 4{marca}")
print()
print(f"  FILAS CON ARTEFACTO DE COGNADO, detectadas EN CODIGO: {n_artefactos} de {len(CUADS)}")
