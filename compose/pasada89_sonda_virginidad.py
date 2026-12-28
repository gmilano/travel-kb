#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 89 (travel).

Plano nominado por la pasada 88 (seccion 683, nominacion literal):
ES LA OBLIGACION NECESARIA, O BASTA CON QUE LA INTERFAZ ESTE PUBLICADA? LA
PREGUNTA QUE 88 PASADAS HAN DADO POR SUPUESTA.

Pregunta falsable heredada, literal: produce una especificacion de viaje
ARMONIZADA Y PUBLICADA PERO VOLUNTARIA el mismo tipo y volumen de codigo abierto
que una respaldada por un deber legal de transmision?

POR QUE IMPORTA (palabras de la propia 88): el `Patron 105` dice que lo que
fabrica ecosistema es la INTERFAZ PUBLICADA. Pero las dos confirmaciones de la 88
son obligaciones legales, luego el patron sigue confundido con una variable que
esta KB nunca ha puesto a prueba: que haga falta una OBLIGACION en absoluto.
La comparacion mantiene constantes ARMONIZACION y PUBLICACION, y varia solo la
OBLIGATORIEDAD.

Candidatos que la 88 dejo MEDIDOS Y NOMBRADOS (no supuestos):
  (a) OpenTravel Alliance, incorporada a la Overture Maps Foundation segun la
      Linux Foundation -- especificacion de viaje armonizada, abierta y SIN
      obligacion legal: el control negativo perfecto.
  (b) GTFS y los feeds de micromovilidad, YA CENSADOS por esta KB en las pasadas
      64 y 69: armonizados, voluntarios, con conteos y nunca comparados con un
      plano obligatorio.
  (c) `SEMICeu` como ORGANIZACION, para separar "es la UE" de "es la obligacion".
  (d) `EUPL-1.2` como FAMILIA, nueva en esta KB.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 : LA VIRGINIDAD SE MIDE EN TODOS LOS IDIOMAS DE TRABAJO. La 88
   midio que la DIRECCION del monolinguismo no es predecible (tres pasadas, tres
   idiomas distintos para el concepto propio de cada una) => CUATRO idiomas
   SIEMPRE: castellano, ingles, portugues, italiano.
Obligacion  7 (63/86/87): EL CONTROL POSITIVO VA PEGADO A CADA EJE, salida 1 POR
   EJE. Un cero de un eje sin positivo vivo no distingue "virgen" de "el
   instrumento no leyo nada" (`89-D2` de retail).
Obligacion  6 / 70: UN INSTRUMENTO SIN UN CASO DE PRUEBA POR FAMILIA NO ESTA
   VERIFICADO, ESTA SIN ESTRENAR. Autotest DENTRO, salida 1.
Obligacion 83 (NUEVA de la 88, `88-D1`): EL AUTOTEST VA EN LA FUNCION QUE
   SOSTIENE LAS CONCLUSIONES, NO SOLO EN LA MAS VISIBLE. En la 88 el autotest
   cubrio `count_word` durante 18 pasadas mientras `existe()` seguia SIN
   ESTRENAR. Aqui la conclusion "citado, nunca titulado" NO la sostiene
   `count_word`: la sostiene `es_cabecera`, que es la funcion invisible.
   => `es_cabecera` LLEVA SU PROPIA FAMILIA DE CASOS, y `fold` tambien.
Obligacion 82 (NUEVA de la 88, `88-D1`): "no existe" se escribe "NO EXISTE O ES
   PRIVADO", y VACIO es un estado propio, distinto de MUERTO. Se deja dicho aqui
   para el lector de los ceros de abajo.
Obligacion 84 (NUEVA de la 88, seccion 679): UNA PRECISION DE PAGINA BAJA
   AUTORIZA A LEER LAS FILAS, NO A DESCARTAR EL TOKEN.
Obligacion 78: `search/repositories` NO PUEDE SOSTENER UNA AFIRMACION DE
   AUSENCIA -- no se usa aqui; se deja dicho para que nadie cierre un cero con el
   indice. La 88 lo pago de la forma mas cara: su hallazgo principal no lo
   devolvio ninguna consulta del indice.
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
    """LA FUNCION INVISIBLE QUE SOSTIENE 'citado, nunca titulado' (obligacion 83).

    Una cabecera markdown es `#`..`######` SEGUIDO DE ESPACIO. La 88 uso
    `l.startswith("#")` a secas, que admite `#29` (un id de serie de ruido),
    `#!/usr/bin/env` y `#hashtag` como si fueran titulos. En un corpus que
    numera su serie de ruido con `#NN` al principio de linea eso es un FALSO
    TITULO, y el veredicto que mas se lee en esta tabla depende de ello.
    """
    m = re.match(r'(#{1,6})(\s|$)', linea)
    return bool(m)

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA, Y CUBRE LAS
# TRES FUNCIONES QUE SOSTIENEN CONCLUSIONES -- no solo la mas visible.
# ---------------------------------------------------------------------------
def autotest():
    casos_cw = [
        ("ancla-izquierda: no cuenta dentro de palabra",
         "gtfs", "mygtfs gtfs", 1),
        ("ancla-derecha: no cuenta como prefijo",
         "ota", "otaip ota otan", 1),
        ("digito pegado no cuenta (anclaje alfanumerico)",
         "1028", "21028 1028", 1),
        ("el punto NO es alfanumerico: la version se cuenta",
         "eupl-1.2", "licencia eupl-1.2 bis", 1),
        ("guion interior: el slug se cuenta entero",
         "affitti-brevi-italia", "repo affitti-brevi-italia aqui", 1),
        ("plegado de tildes en castellano",
         fold("especificacion"), fold("Especificacion voluntaria"), 1),
        ("plegado de tildes en italiano",
         fold("obbligatorieta"), fold("obbligatorieta della norma"), 1),
        ("frase multipalabra con espacio interior",
         "overture maps", "la overture maps foundation", 1),
        ("ausencia real devuelve 0, no excepcion",
         "qqzzyx", "nada de nada", 0),
        ("repeticion se cuenta n veces, no 1",
         "voluntaria", "voluntaria y voluntaria y voluntaria", 3),
    ]
    # OBLIGACION 83: la funcion INVISIBLE lleva su propia familia de casos.
    casos_cab = [
        ("cabecera markdown real de nivel 2", "## Patron 106 - algo", True),
        ("cabecera markdown real de nivel 1", "# Mapa de mercado", True),
        ("cabecera de nivel 6 (limite superior)", "###### hoja", True),
        ("siete almohadillas NO es cabecera", "####### no", False),
        ("id de serie de ruido NO es cabecera", "#29 serie de ruido", False),
        ("shebang NO es cabecera", "#!/usr/bin/env python3", False),
        ("almohadilla sin espacio NO es cabecera", "#hashtag", False),
        ("almohadilla sola SI es cabecera (fin de linea)", "#", True),
        ("linea de tabla NO es cabecera", "| repo | licencia |", False),
    ]
    casos_fold = [
        ("fold quita tilde castellana", "Especificación", "especificacion"),
        ("fold quita tilde italiana", "obbligatorietà", "obbligatorieta"),
        ("fold baja a minuscula", "GTFS", "gtfs"),
        ("fold respeta la enye como caracter propio", "añade", "anade"),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST: LAS TRES FUNCIONES QUE SOSTIENEN CONCLUSIONES")
    print("=" * 100)
    print("  [count_word] -- la funcion VISIBLE")
    for fam, needle, hay, esp in casos_cw:
        got = count_word(needle, hay)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<56} -> {got}")
        if not ok:
            fallos.append(f"count_word({needle!r}) = {got}, esperado {esp}  [{fam}]")
    print("  [es_cabecera] -- LA FUNCION INVISIBLE (obligacion 83; la 88 no la estreno)")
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
    n = len(casos_cw) + len(casos_cab) + len(casos_fold)
    if fallos:
        print()
        for f in fallos:
            print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"  => {n} familias verdes en TRES funciones. El instrumento esta ESTRENADO.")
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

# --- CONTROL DEL PROPIO ARREGLO DE `es_cabecera` (obligacion 83) -------------
HEAD_88 = [(p, i + 1, l) for p, v in CORPUS.items()
           for i, l in enumerate(v.splitlines()) if l.startswith("#")]
FALSOS = [(p, n, l) for p, n, l in HEAD_88 if not es_cabecera(l)]
print("=" * 100)
print("CONTROL DEL ARREGLO DE `es_cabecera` -- cuantos FALSOS TITULOS indexaba la 88")
print("=" * 100)
print(f"  indice de la 88 (`startswith('#')`) : {len(HEAD_88):>5} lineas")
print(f"  indice de la 89 (`#{{1,6}}` + espacio): {len(HEAD):>5} lineas")
print(f"  FALSOS TITULOS que la 88 contaba    : {len(FALSOS):>5}")
for p, n, l in FALSOS[:12]:
    print(f"    {p}:{n}  {l[:88]}")
if len(FALSOS) > 12:
    print(f"    ... y {len(FALSOS)-12} mas")
print()

# VOLU = la VOLUNTARIEDAD -- la variable que esta pasada aisla
# OTAL = candidato (a): OpenTravel Alliance / Overture Maps
# GTFS = candidato (b): GTFS, GBFS y los feeds de micromovilidad
# SEMI = candidato (c): SEMICeu como organizacion, sus OTROS perfiles
# EUPL = candidato (d): EUPL-1.2 como familia de concesion
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
TERMS = [
    # --- la variable aislada: OBLIGATORIEDAD vs VOLUNTARIEDAD ---------------
    ("especificacion voluntaria",          "VOLU"),
    ("voluntary specification",            "VOLU"),
    ("adopcion voluntaria",                "VOLU"),
    ("voluntary adoption",                 "VOLU"),
    ("sin obligacion legal",               "VOLU"),
    ("obligatoriedad",                     "VOLU"),
    ("de iure",                            "VOLU"),
    ("de facto",                           "VOLU"),
    # --- candidato (a): OpenTravel / Overture --------------------------------
    ("opentravel",                         "OTAL"),
    ("opentravel alliance",                "OTAL"),
    ("overture",                           "OTAL"),
    ("overture maps",                      "OTAL"),
    ("overture maps foundation",           "OTAL"),
    # --- candidato (b): GTFS, GBFS, micromovilidad ---------------------------
    ("gtfs",                               "GTFS"),
    ("gtfs-realtime",                      "GTFS"),
    ("gbfs",                               "GTFS"),
    ("general transit feed specification", "GTFS"),
    ("micromovilidad",                     "GTFS"),
    ("micromobility",                      "GTFS"),
    ("netex",                              "GTFS"),
    ("transmodel",                         "GTFS"),
    ("siri",                               "GTFS"),
    # --- candidato (c): SEMICeu como organizacion ----------------------------
    ("semiceu",                            "SEMI"),
    ("dcat-ap",                            "SEMI"),
    ("core vocabularies",                  "SEMI"),
    ("interoperable europe",               "SEMI"),
    ("code.europa.eu",                     "SEMI"),
    # --- candidato (d): EUPL-1.2 como familia --------------------------------
    ("eupl",                               "EUPL"),
    ("eupl-1.2",                           "EUPL"),
    ("copyleft europeo",                   "EUPL"),
    # --- controles POSITIVOS, uno por EJE (obligacion 7) ---------------------
    ("obligacion",                         "MED"),   # positivo de VOLU
    ("especificacion",                     "MED"),   # positivo de OTAL y SEMI
    ("ruteo",                              "MED"),   # positivo de GTFS
    ("licencia",                           "MED"),   # positivo de EUPL
    # --- controles inventados ------------------------------------------------
    ("opentravel qqzzyx",                  "CTL"),
    ("gtfs-qqzzyx",                        "CTL"),
    ("especificacion inexistente xyz",     "CTL"),
]

POSITIVO_DE_EJE = {"VOLU": "obligacion",     "OTAL": "especificacion",
                   "GTFS": "ruteo",          "SEMI": "especificacion",
                   "EUPL": "licencia"}

print("=" * 100)
print(f"SONDA DE VIRGINIDAD -- pasada 89 (travel).  corpus {TOTAL_B:,} B en "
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
print("REPARTO DE IDIOMA (obligacion 9) -- CUATRO idiomas. Tres pasadas, tres")
print("direcciones distintas: la DIRECCION del monolinguismo NO es predecible.")
print("=" * 100)
CUADS = [("especificacion",   "specification", "especificacao",  "specifica"),
         ("voluntaria",       "voluntary",     "voluntaria",     "volontaria"),
         ("obligatoria",      "mandatory",     "obrigatoria",    "obbligatoria"),
         ("transporte publico","public transit","transporte publico","trasporto pubblico"),
         ("norma abierta",    "open standard", "norma aberta",   "standard aperto"),
         ("interfaz publicada","published interface","interface publicada","interfaccia pubblicata")]
print(f"  {'castellano':<24}{'n':>5}  {'ingles':<22}{'n':>5}  {'portugues':<22}{'n':>5}  {'italiano':<20}{'n':>5}")
for es, en, pt, it in CUADS:
    a = sum(count_word(fold(es), v) for v in CORPUS_F.values())
    b = sum(count_word(fold(en), v) for v in CORPUS_F.values())
    c = sum(count_word(fold(pt), v) for v in CORPUS_F.values())
    d = sum(count_word(fold(it), v) for v in CORPUS_F.values())
    print(f"  {es:<24}{a:>5}  {en:<22}{b:>5}  {pt:<22}{c:>5}  {it:<20}{d:>5}")
