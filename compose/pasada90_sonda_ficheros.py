#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de FICHEROS -- pasada 90 (travel). El predicado de `90-P2`, en codigo.

POR QUE EXISTE ESTE INSTRUMENTO, Y ES LA OBLIGACION 89 HECHA CODIGO.
La 89 sello `89-P6` con el predicado *"que CONSUMA O IMPLEMENTE su propio
padron"* y `89-D3` midio que esa disyuncion admitia DOS LECTURAS, de modo que la
prediccion NO SE PUDO PUNTUAR LIMPIAMENTE. La obligacion 89 que sale de ahi dice:
UN PREDICADO DE UNA PREDICCION NOMBRA EL ARTEFACTO, NO UNA RELACION AMBIGUA.
=> `90-P2` nombra un predicado COMPROBABLE POR FICHERO, y este instrumento es
ese predicado ejecutable:

  "contiene el repositorio al menos un fichero de codigo fuente -- .py, .js,
   .ts, .java, .xsl, .rs, .go -- que analice, valide, sirva o genere una carga
   util NeTEx, SIRI o GTFS?"

CANAL: `gh api repos/{slug}` es HTTP 403 en esta sesion (16 pasadas midiendolo),
y `contents` tambien, de modo que NO SE PUEDE LISTAR EL ARBOL POR API. Lo que SI
responde es `git clone --depth 1`, y es lo que se usa: el arbol se lee del disco.
Obligacion 82: un clon que falla NO ES AUSENCIA DE FICHERO -- se distingue
CLON-FALLIDO de SIN-FICHERO, que son veredictos opuestos.

Obligacion 7 / 63 / 86 / 87: EL CONTROL POSITIVO VA PEGADO.
  `entur/netex-gtfs-converter-java` ES un convertidor NeTEx->GTFS, luego TIENE
  que salir CONTIENE. Si sale NO CONTIENE, la sonda no esta midiendo nada y el
  "no contiene" de los candidatos no vale: es el defecto `89-D2` de `retail`
  (tres aserciones negativas pasando mientras el instrumento no leia fichero
  alguno). Y va un control NEGATIVO inventado al lado.
Obligacion 70 / 83: autotest DENTRO, una familia por rama, sobre la funcion que
  sostiene la conclusion -- que aqui es `analiza_carga_util`, no el clon.
"""

import os, re, subprocess, sys, tempfile, shutil

EXT_CODIGO = {".py", ".js", ".ts", ".java", ".xsl", ".rs", ".go"}

# Marcas de ANALISIS/VALIDACION/SERVICIO/GENERACION de una carga util, no de
# mera MENCION del nombre del estandar. La diferencia es el punto del predicado:
# un README que dice "NeTEx" no analiza NeTEx.
MARCAS = [
    # analisis / lectura de la carga
    r'\bparse[A-Za-z_]*\s*\(', r'\bunmarshal', r'\bdeserializ',
    r'XMLStreamReader', r'DocumentBuilder', r'etree', r'lxml',
    r'xml\.etree', r'SAXParser', r'xsl:template',
    # validacion
    r'\bvalidate[A-Za-z_]*\s*\(', r'\bxsd\b', r'XMLSchema',
    # generacion / servicio
    r'\bmarshal', r'\bserializ', r'writeGtfs', r'GtfsWriter',
    r'\bzipfile\b', r'ZipOutputStream',
]
RE_MARCAS = [re.compile(m, re.I) for m in MARCAS]

# 🔴 `90-D1`, DEFECTO HALLADO POR EL AUTOTEST ANTES DE TOCAR LA RED Y ARREGLADO
# ANTES DE DAR UN SOLO VEREDICTO. La primera version anclaba el nombre del
# estandar a palabra en los dos extremos -- `\b(netex|siri|gtfs)\b` -- que es LA
# REGLA CORRECTA PARA LA PROSA y la que `count_word` usa en la sonda de
# virginidad. EN CODIGO ES LA REGLA EQUIVOCADA, y falla justo donde vive la
# evidencia:
#     `NetexParser`   -> `netex` seguido de `P`  => \b no pega
#     `parseNetex(f)` -> `netex` precedido de `e` => \b no pega
#     `validate_gtfs` -> `_` ES CARACTER DE PALABRA => \b no pega
#     `writeGtfs`     -> idem
# Es decir: el anclaje de prosa borra TODA forma CamelCase Y TODA forma
# snake_case, que son las dos unicas formas en que un programa escribe el nombre
# de un estandar. Medido: de 6 formas reales, `\b` reconocia 2.
# 🔑 Y lo que lo hace peor que un descuido: el fallo es SILENCIOSO Y DIRECCIONAL.
# Habria devuelto "NO CONTIENE" para los dos candidatos de `90-P2` Y TAMBIEN
# para el control positivo, y sin el control positivo pegado el veredicto
# "el Estado no programa" se habria publicado como hallazgo.
# => La regla correcta no es el anclaje a palabra, es COMPONENTE DE TOKEN:
# el nombre cuenta si no le sigue una minuscula (lo que excluye `Sirius` y
# `sirius`) y si no viene pegado por la izquierda a una letra minuscula salvo en
# frontera CamelCase (inicial mayuscula).
RE_ESTANDAR_BRUTA = re.compile(r'(netex|siri|gtfs)', re.I)


def es_componente_de_token(texto, m):
    """`90-D1`: frontera de TOKEN, no de PALABRA. Ver el comentario de arriba."""
    i, j = m.start(), m.end()
    sig = texto[j] if j < len(texto) else ""
    ant = texto[i - 1] if i > 0 else ""
    if sig.islower():                 # `Sirius`, `sirius` -> NO es el estandar
        return False
    if ant.isalpha() and not m.group(0)[0].isupper():
        return False                  # pegado por la izquierda sin frontera camel
    return True


def nombra_estandar(texto):
    """Devuelve la primera aparicion que sea COMPONENTE DE TOKEN, o None."""
    for m in RE_ESTANDAR_BRUTA.finditer(texto):
        if es_componente_de_token(texto, m):
            return m.group(0)
    return None


def analiza_carga_util(texto):
    """LA FUNCION QUE SOSTIENE LA CONCLUSION (obligacion 83).

    Verdadero solo si el fichero NOMBRA un estandar del plano Y ADEMAS hace algo
    con una carga util. Nombrarlo a secas no cuenta -- esa es exactamente la
    confusion que `90-P2` quiere resolver: el Estado publica el MAPA de la
    interfaz, no una implementacion de la interfaz.
    """
    if nombra_estandar(texto) is None:
        return False, None
    for rm in RE_MARCAS:
        m = rm.search(texto)
        if m:
            return True, m.group(0)
    return False, None


def autotest():
    casos = [
        ("java que deserializa NeTEx -> CONTIENE",
         'public void read(){ NetexParser p = new NetexParser(); p.parseNetex(f); }', True),
        ("python que valida GTFS con xsd -> CONTIENE",
         'def check(f):\n    validate_gtfs(f)  # gtfs\n', True),
        ("xsl que transforma SIRI -> CONTIENE",
         '<xsl:template match="siri:ServiceDelivery"/>', True),
        ("go que escribe un zip GTFS -> CONTIENE",
         'func W(){ // gtfs\n zipfile.Create() }', True),
        ("MENCIONA NeTEx pero no hace nada -> NO CONTIENE (el punto del predicado)",
         '# This document describes the NeTEx profile used by the station data.', False),
        ("hace parse pero de OTRA cosa -> NO CONTIENE (el estandar no esta)",
         'def f(x):\n    return parseJson(x)\n', False),
        ("fichero vacio -> NO CONTIENE, sin excepcion",
         '', False),
        ("nombra el estandar DENTRO de una palabra -> NO CONTIENE (anclaje)",
         'def f():\n    return parseSirius(x)  # sirius\n', False),
        # --- LAS FAMILIAS DE `90-D1`: las formas que el anclaje de prosa borraba
        ("CamelCase pegado a la derecha -> CONTIENE (`NetexParser`)",
         'NetexParser p = new NetexParser(); p.parseNetex(f);', True),
        ("snake_case con guion bajo -> CONTIENE (`_` ES caracter de palabra)",
         'def c(f):\n    validate_gtfs(f)\n', True),
        ("CamelCase pegado a la izquierda -> CONTIENE (`writeGtfs`)",
         'func W(){ writeGtfs(zipfile.Create()) }', True),
        ("minuscula pegada sin frontera camel -> NO CONTIENE (`misiri`)",
         'x = misiri_parse(y)', False),
    ]
    print("=" * 104)
    print("OBLIGACION 70/83 -- AUTOTEST DE `analiza_carga_util`, LA FUNCION QUE SOSTIENE EL VEREDICTO")
    print("=" * 104)
    fallos = []
    for fam, texto, esp in casos:
        got, ev = analiza_carga_util(texto)
        ok = got == esp
        if not ok:
            fallos.append(fam)
        print(f"  {'OK ' if ok else '*** FALLO'} {fam:<66} -> {got}"
              f"{'  evidencia=' + repr(ev) if ev else ''}")
    print("-" * 104)
    if fallos:
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S: la sonda NO esta verificada. ***")
        sys.exit(1)
    print(f"VERDE: {len(casos)} familias. `analiza_carga_util` esta ESTRENADA.\n")


autotest()

# slug -> por que esta en la poblacion
POBLACION = [
    ("dbinfrago/openstation-docs",
     "CANDIDATO (b) -- artefacto de Estado que refuto 89-P6 (DB InfraGO, Apache-2.0)"),
    ("napcore-tools/web-awesome_napcore_tools",
     "CANDIDATO (b) -- el otro artefacto de Estado (catalogo PAN, MIT)"),
    ("entur/netex-gtfs-converter-java",
     "*** CONTROL POSITIVO *** ES un convertidor: TIENE que salir CONTIENE"),
    ("MobilityData/gbfs",
     "CANDIDATO (d) -- 90-P4: tiene CODIGO ademas del TEXTO de la norma?"),
    ("zzz-noexiste/control-inventado-90",
     "*** CONTROL NEGATIVO INVENTADO *** tiene que salir CLON-FALLIDO, no SIN-FICHERO"),
]

base = tempfile.mkdtemp(prefix="p90_ficheros_")
print("=" * 104)
print("SONDA DE FICHEROS -- el predicado de `90-P2`, repo por repo")
print("=" * 104)
resultados = []
for slug, motivo in POBLACION:
    destino = os.path.join(base, slug.replace("/", "__"))
    r = subprocess.run(["git", "clone", "--depth", "1", "-q",
                        f"https://github.com/{slug}", destino],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0 or not os.path.isdir(destino):
        # OBLIGACION 82: un clon fallido NO es ausencia de fichero.
        print(f"\n  {slug}\n    {motivo}\n    VEREDICTO: CLON-FALLIDO -- NO ES 'SIN FICHERO' (rc={r.returncode})")
        resultados.append((slug, "CLON-FALLIDO", 0, 0, None))
        continue
    n_total = n_codigo = 0
    aciertos = []
    for raiz, dirs, ficheros in os.walk(destino):
        if ".git" in dirs:
            dirs.remove(".git")
        for f in ficheros:
            n_total += 1
            ext = os.path.splitext(f)[1].lower()
            if ext not in EXT_CODIGO:
                continue
            n_codigo += 1
            ruta = os.path.join(raiz, f)
            try:
                texto = open(ruta, encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            hit, ev = analiza_carga_util(texto)
            if hit:
                aciertos.append((os.path.relpath(ruta, destino), ev))
    ver = "CONTIENE" if aciertos else "NO CONTIENE"
    print(f"\n  {slug}")
    print(f"    {motivo}")
    print(f"    ficheros totales: {n_total:>5}   ficheros de codigo ({'/'.join(sorted(EXT_CODIGO))}): {n_codigo}")
    print(f"    VEREDICTO: {ver}")
    for ruta, ev in aciertos[:6]:
        print(f"       + {ruta}   (marca: {ev!r})")
    if len(aciertos) > 6:
        print(f"       ... y {len(aciertos)-6} ficheros mas")
    if not aciertos and n_codigo == 0:
        print("       (CERO ficheros de codigo: el repositorio no trae programa alguno)")
    # que ficheros SI trae, para que el 'no contiene' sea legible
    exts = {}
    for raiz, dirs, ficheros in os.walk(destino):
        if ".git" in dirs:
            dirs.remove(".git")
        for f in ficheros:
            e = os.path.splitext(f)[1].lower() or "(sin extension)"
            exts[e] = exts.get(e, 0) + 1
    top = sorted(exts.items(), key=lambda kv: -kv[1])[:8]
    print("       composicion: " + ", ".join(f"{e} x{n}" for e, n in top))
    resultados.append((slug, ver, n_total, n_codigo, aciertos))

print()
print("=" * 104)
print("VEREDICTO DE LA SONDA (y lectura del control positivo ANTES de los candidatos)")
print("=" * 104)
pos = [r for r in resultados if r[0] == "entur/netex-gtfs-converter-java"]
neg = [r for r in resultados if r[0].startswith("zzz-noexiste/")]
if pos and pos[0][1] != "CONTIENE":
    print("  *** ROJO: EL CONTROL POSITIVO NO CONTIENE. La sonda no mide nada y los")
    print("  *** 'NO CONTIENE' de los candidatos NO SON AFIRMABLES (89-D2 de retail).")
    sys.exit(1)
if neg and neg[0][1] != "CLON-FALLIDO":
    print("  *** ROJO: el control inventado no dio CLON-FALLIDO.")
    sys.exit(1)
print("  OK  control positivo = CONTIENE, control inventado = CLON-FALLIDO.")
print("  => los veredictos de los candidatos SON afirmables.\n")
for slug, ver, nt, nc, ac in resultados:
    print(f"  {ver:<14} {slug:<46} ficheros={nt:>5} codigo={nc:>4}")
shutil.rmtree(base, ignore_errors=True)
