#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 93 (travel).

Plano nominado por la pasada 92 (seccion 706, nominacion literal):
ES UN FALLO DE DISENO O UN FALLO DE RELLENO? EL ESQUEMA DECIDE QUE SE PUEDE
ARREGLAR CON UN PR.

Pregunta falsable heredada, literal: define el esquema del catalogo
(`schemas/*.json`) algun formato, validacion o enumeracion para el campo de
licencia -- y si no lo define, lo definio ALGUNA VEZ en los 57 puntos de la
serie?

POR QUE IMPORTA (palabras de la propia 92): la seccion 701 mide 0 identificadores
SPDX en 57 puntos mensuales y la 702 mide el suelo norteamericano plano durante
cinco anyos. Pero la 92 midio EL DATO y no miro EL ESQUEMA, y de eso dependen dos
encargos completamente distintos: si el esquema NO valida ni pide SPDX, el 0 % es
un fallo de DISENO y se arregla con UN PR al esquema y a la guia de contribucion
(coste: dias); si el esquema SI admite o valida SPDX y nadie lo usa, es un fallo
de RELLENO y hay que convencer a 327 proveedores uno a uno (coste: anyos, o nunca).

Candidatos que la 92 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) los propios `schemas/*.json` del catalogo, que ya tienen historia git:
      `git log` sobre ellos contesta las DOS mitades de la pregunta sin una sola
      llamada de red.
  (b) `CONTRIBUTING.md` del mismo repositorio, tambien con historia, que dice
      que se le pide a quien aporta una ficha.
  (c) el esquema de `transitous`, que SI consigue 1.514/4.315 = 35,09 %: el
      contraste entre dos esquemas con resultados opuestos es la comparacion mas
      limpia del plano.
  (d) `G92-1`: por que `au-nsw` declara 131/131 y Japon 3/670. Si la causa fuera
      el esquema, Australia y Japon tendrian el MISMO resultado -- asi que la
      respuesta esta en el PROCESO de aportacion y no en el formato.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 : la virginidad se mide en los CUATRO idiomas de trabajo.
Obligacion  7 (63/86/87): EL CONTROL POSITIVO VA PEGADO A CADA EJE, salida 1.
Obligacion  6 / 70: autotest DENTRO, una familia por rama, salida 1.
Obligacion 83 : el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO.
Obligacion 95 (90-D2): un predicado CONJUNTO se comprueba sobre LA EXPRESION.
Obligacion 97 (90-D1): en codigo se ancla a TOKEN; se imprimen LAS DOS columnas.
Obligacion 104 (91)  : `proporcion()` devuelve CADENA con denominador, no numero.
Obligacion 108 (92-D1): un campo se indexa POR NOMBRE, nunca por rebanada --
  aqui no hay una sola rebanada posicional sobre una tupla de medida.

>>> LO QUE ANADE ESTA PASADA: LA OBLIGACION 106 HECHA CODIGO (de la 92) <<<
"UN EXTREMO DE SERIE EXIGE DENOMINADOR MINIMO DECLARADO EN EL SOBRE."
`92-D3` es el defecto que mas valio de la pasada anterior: DOS predicciones
selladas (`92-P1(b)` y `92-P2`) se rompieron contra un primer punto de DOS
fichas, donde `1/2 = 50,00 %`. Una comparacion "primer punto contra HEAD" NO
ESTA DEFINIDA si el primer punto es un commit semilla. Esta pasada estrena
`extremo_de_serie()`, que NO DEVUELVE UNA PROPORCION cuando el denominador esta
por debajo del umbral SELLADO: devuelve INPUNTUABLE con el umbral dentro de la
cadena, de modo que es IMPOSIBLE publicar un extremo de serie de esta pasada sin
que el lector vea contra que n se midio.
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
    """CODIGO (obligacion 97, `90-D1`): `_` NO es frontera."""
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
    EXPRESION, no sobre el fichero. Heredada de la 91 SIN REESCRIBIRLA."""
    lineas = [fold(l) for l in expr.splitlines()]
    hits = []
    for i in range(len(lineas)):
        tramo = "\n".join(lineas[i:i + ventana + 1])
        if all(count_word(fold(c), tramo) for c in clausulas):
            hits.append(i + 1)
    return bool(hits), hits

def proporcion(num, den, etiqueta=""):
    """OBLIGACION 104 HECHA CODIGO (nueva de la 91, estrenada aqui).

    "UNA PROPORCION SE PUBLICA CON SU DENOMINADOR PEGADO."

    NO devuelve un float: devuelve la CADENA PUBLICABLE, de modo que un
    porcentaje de esta pasada no puede imprimirse separado de su denominador.
    La rama que importa es `den == 0`: eso NO es 0 %, es un HUECO (obligacion 59
    / `91-P3` clausula 3), y se escribe asi.
    """
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

N_MIN_SELLADO = 100   # SELLADO EN EL SOBRE DE LA 93, no elegido despues (obligacion 106)

def extremo_de_serie(num, den, n_min=N_MIN_SELLADO, etiqueta=""):
    """OBLIGACION 106 HECHA CODIGO (nueva de la 92, `92-D3`, estrenada aqui).

    "UN EXTREMO DE SERIE EXIGE DENOMINADOR MINIMO DECLARADO EN EL SOBRE."

    `92-P1(b)` y `92-P2` comparaban "el primer punto contra HEAD" y las dos
    cayeron contra un primer punto de DOS fichas (`1/2 = 50,00 %`), no contra el
    mundo. Esta funcion hace imposible repetirlo: por debajo de `n_min` NO
    devuelve una proporcion, devuelve INPUNTUABLE con el umbral pegado.
    `den == 0` sigue siendo HUECO, que es un estado DISTINTO de INPUNTUABLE:
    HUECO es "no hay denominador", INPUNTUABLE es "lo hay y es demasiado
    pequenyo para sostener una comparacion de extremos".
    """
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    if den < n_min:
        return (f"{pre}INPUNTUABLE ({num}/{den}: denominador < n_min={n_min} "
                f"sellado en el sobre)")
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA, CUBRIENDO LAS
# SEIS funciones que sostienen conclusiones -- la NUEVA incluida.
# ---------------------------------------------------------------------------
def autotest():
    casos_cw = [
        ("ancla-izquierda: no cuenta dentro de palabra", "gtfs", "mygtfs gtfs", 1),
        ("ancla-derecha: no cuenta como prefijo", "nap", "napcore nap napoli", 1),
        ("digito pegado no cuenta (anclaje alfanumerico)", "1926", "21926 1926", 1),
        ("la barra NO es alfanumerica: la ruta se cuenta", "gtfs/realtime", "en gtfs/realtime hay", 1),
        ("guion interior: el slug se cuenta entero", "osm-to-netex", "repo osm-to-netex aqui", 1),
        ("plegado de tildes en castellano", fold("evolucion"), fold("Evolución del campo"), 1),
        ("plegado de tildes en italiano", fold("riutilizzabilita"), fold("riutilizzabilità"), 1),
        ("frase multipalabra con espacio interior", "serie temporal", "la serie temporal del campo", 1),
        ("ausencia real devuelve 0, no excepcion", "qqzzyx", "nada de nada", 0),
        ("repeticion se cuenta n veces, no 1", "primer commit", "primer commit y primer commit", 2),
        ("el punto NO es alfanumerico: el campo se cuenta", "urls.license", "campo urls.license aqui", 1),
        ("PROSA: el guion bajo SI es frontera", "license", "urls_license_field", 1),
    ]
    casos_ct = [
        ("CODIGO: el guion bajo NO es frontera -> NO parte el identificador",
         "license", "urls_license_field", 0),
        ("CODIGO: el token suelto SI se cuenta", "license", "campo license aqui", 1),
        ("CODIGO: prefijo pegado no da falso positivo", "reuse", "reusexyz", 0),
        ("CODIGO: el token exacto se cuenta aunque haya prefijo cerca",
         "reuse", "reusexyz y reuse", 1),
        ("CODIGO: snake_case por la izquierda tampoco parte", "commit", "primer_commit", 0),
        ("CODIGO: el guion normal SI es frontera (no es char de identificador)",
         "netex", "osm-to-netex", 1),
        ("CODIGO: ausencia real devuelve 0", "qqzzyx", "nada", 0),
    ]
    casos_cab = [
        ("cabecera markdown real de nivel 2", "## Patron 111 - algo", True),
        ("cabecera markdown real de nivel 1", "# Mapa de mercado", True),
        ("cabecera de nivel 6 (limite superior)", "###### hoja", True),
        ("siete almohadillas NO es cabecera", "####### no", False),
        ("id de serie de ruido NO es cabecera", "#32 serie de ruido", False),
        ("shebang NO es cabecera", "#!/usr/bin/env python3", False),
        ("almohadilla sin espacio NO es cabecera", "#hashtag", False),
        ("almohadilla sola SI es cabecera (fin de linea)", "#", True),
        ("linea de tabla NO es cabecera", "| repo | licencia |", False),
    ]
    casos_fold = [
        ("fold quita tilde castellana", "Evolución", "evolucion"),
        ("fold quita tilde italiana", "riutilizzabilità", "riutilizzabilita"),
        ("fold baja a minuscula", "REUSE", "reuse"),
        ("fold respeta la enye como caracter propio", "añade", "anade"),
    ]
    casos_ind = [
        ("cuatro agujas distintas = cuatro idiomas",
         [("es", "serie temporal"), ("en", "time series"),
          ("pt", "serie temporal pt"), ("it", "serie storica")], 4),
        ("cognado IDENTICO tras plegar = cuenta UNO (89-D0)",
         [("es", "comercial"), ("pt", "comercial")], 1),
        ("tilde es la UNICA diferencia => NO es independiente",
         [("es", "evolución"), ("pt", "evolucion")], 1),
        ("una sola aguja da un solo grupo", [("es", "sola")], 1),
    ]
    EXPR_LEJOS = "nombra el campo license aqui\n" + ("relleno\n" * 60) + "y aqui da la fecha\n"
    EXPR_JUNTO = "este commit fecha el campo license\n"
    casos_conj = [
        ("dos clausulas en la MISMA expresion => se cumple",
         EXPR_JUNTO, ["license", "fecha"], 0, True),
        ("dos clausulas a 60 lineas => NO se cumple (esto es `90-D2`)",
         EXPR_LEJOS, ["license", "fecha"], 0, False),
        ("con ventana suficiente, las mismas dos SI se cumplen",
         EXPR_LEJOS, ["license", "fecha"], 61, True),
        ("una clausula ausente => no se cumple ni junta",
         EXPR_JUNTO, ["license", "qqzzyx"], 0, False),
        ("una sola clausula presente => se cumple",
         EXPR_JUNTO, ["license"], 0, True),
    ]
    # LA FUNCION NUEVA: obligacion 104. La rama que importa es DENOMINADOR CERO.
    casos_prop = [
        ("proporcion normal lleva el denominador PEGADO", 10, 1381,
         "10/1381 = 0.72 %"),
        ("el 100 % tambien lleva denominador", 131, 131, "131/131 = 100.00 %"),
        ("el 0 % con denominador vivo NO es un hueco", 0, 3795, "0/3795 = 0.00 %"),
        ("DENOMINADOR CERO NO ES 0 %, ES HUECO (obligacion 59)", 0, 0,
         "HUECO (0 fichas: sin denominador no hay proporcion)"),
        ("numerador > 0 con denominador 0 tambien es HUECO, no error", 5, 0,
         "HUECO (0 fichas: sin denominador no hay proporcion)"),
        ("la etiqueta se antepone sin romper el formato", 3, 670,
         "Japon: 3/670 = 0.45 %"),
    ]
    # OBLIGACION 106 HECHA CODIGO -- la rama que `92-D3` compro cara
    casos_ext = [
        ("el primer punto de `92-P1(b)` (n=2) es INPUNTUABLE, NO 50 %", 1, 2,
         "INPUNTUABLE (1/2: denominador < n_min=100 sellado en el sobre)"),
        ("n justo por debajo del umbral sigue siendo INPUNTUABLE", 40, 99,
         "INPUNTUABLE (40/99: denominador < n_min=100 sellado en el sobre)"),
        ("n EXACTAMENTE en el umbral SI puntua (frontera inclusiva)", 50, 100,
         "50/100 = 50.00 %"),
        ("un extremo grande puntua normal", 1034, 2650,
         "1034/2650 = 39.02 %"),
        ("DENOMINADOR CERO sigue siendo HUECO, estado DISTINTO de INPUNTUABLE",
         0, 0, "HUECO (0 fichas: sin denominador no hay proporcion)"),
        ("0 sobre denominador grande es 0 %, ni hueco ni inpuntuable", 0, 2650,
         "0/2650 = 0.00 %"),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST: LAS SIETE FUNCIONES QUE SOSTIENEN CONCLUSIONES")
    print("=" * 100)
    print("  [count_word] -- PROSA, heredada")
    for fam, needle, hay, esp in casos_cw:
        got = count_word(needle, hay); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"count_word({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [count_token] -- obligacion 97, heredada de la 91")
    for fam, needle, hay, esp in casos_ct:
        got = count_token(needle, hay); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"count_token({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [proporcion] -- NUEVA: obligacion 104 hecha codigo, con la rama DEN=0")
    for fam, n, d, esp in casos_prop:
        et = "Japon" if fam.startswith("la etiqueta") else ""
        got = proporcion(n, d, et); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got!r}")
        if not ok: fallos.append(f"proporcion({n},{d}) = {got!r}, esperado {esp!r}  [{fam}]")
    print("  [extremo_de_serie] -- NUEVA: obligacion 106 hecha codigo (`92-D3`)")
    for fam, n, d, esp in casos_ext:
        got = extremo_de_serie(n, d); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got!r}")
        if not ok: fallos.append(f"extremo_de_serie({n},{d}) = {got!r}, esperado {esp!r}  [{fam}]")
    print("  [conjuncion_en_expresion] -- obligacion 95, heredada de la 91")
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
    n = (len(casos_cw) + len(casos_ct) + len(casos_prop) + len(casos_ext)
         + len(casos_conj) + len(casos_cab) + len(casos_fold) + len(casos_ind))
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"  => {n} familias verdes en SIETE funciones. El instrumento esta ESTRENADO.")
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

# ESQU = la VARIABLE de esta pasada: EL ESQUEMA y su validacion (candidato a)
# CONT = candidato (b): la GUIA DE CONTRIBUCION del mismo repositorio
# COMP = candidato (c): el esquema de `transitous`, el contraste limpio
# PROC = candidato (d): `G92-1`, Australia 131/131 vs Japon 3/670 => PROCESO
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- la variable aislada: EL ESQUEMA, NO EL DATO ------------------------
    ("esquema del catalogo",               "ESQU"),
    ("json schema",                        "ESQU"),
    ("validacion del campo",                "ESQU"),
    ("enumeracion spdx",                   "ESQU"),
    ("fallo de diseno",                    "ESQU"),
    ("fallo de relleno",                   "ESQU"),
    ("texto libre",                        "ESQU"),
    ("schemas/",                           "ESQU"),
    # --- candidato (b): la guia de contribucion -----------------------------
    ("contributing.md",                    "CONT"),
    ("guia de contribucion",               "CONT"),
    ("pull request al esquema",            "CONT"),
    # --- candidato (c): el contraste entre dos esquemas ----------------------
    ("spdx-identifier",                    "COMP"),
    ("contraste de esquemas",              "COMP"),
    ("transitous",                         "COMP"),
    # --- candidato (d): el proceso de aportacion, no el formato --------------
    ("au-nsw",                             "PROC"),
    ("proceso de aportacion",               "PROC"),
    ("japon",                              "PROC"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) ---------------------
    ("esquema",                            "MED"),   # positivo de ESQU
    ("licencia",                           "MED"),   # positivo de CONT
    ("feed",                               "MED"),   # positivo de COMP
    ("australia",                          "MED"),   # positivo de PROC
    # --- controles inventados ------------------------------------------------
    ("esquema del catalogo qqzzyx",        "CTL"),
    ("contributing-qqzzyx.md",             "CTL"),
    ("au-nsw-inexistente-xyz",             "CTL"),
]

POSITIVO_DE_EJE = {"ESQU": "esquema", "CONT": "licencia",
                   "COMP": "feed",    "PROC": "australia"}

print("=" * 100)
print(f"SONDA DE VIRGINIDAD -- pasada 93 (travel).  corpus {TOTAL_B:,} B en "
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
CUADS = [("serie temporal",    "time series",    "serie temporal",   "serie storica"),
         ("historia",          "history",        "historia",         "storia"),
         ("mejora",            "improvement",    "melhoria",         "miglioramento"),
         ("adopcion",          "adoption",       "adocao",           "adozione"),
         ("concesion",         "grant",          "concessao",        "concessione"),
         ("datos abiertos",    "open data",      "dados abertos",    "dati aperti")]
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
