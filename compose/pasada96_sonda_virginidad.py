#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad -- pasada 96 (travel).

Plano nominado por la pasada 95 (nominaciones 1, 2, 3, 4 y 5, literales):

  1. `G95-1` -- REHACER LA TASA DE `feed_license` SOBRE `D3' = 80`, NO SOBRE 17.
     "El mejor hallazgo de esta pasada tiene el denominador mas pequenyo."
     Pregunta falsable heredada, LITERAL: *de los feeds abiertos que traen
     `feed_info.txt`, que proporcion publica `feed_license`, y es distinta por
     region?*  Y: "Estratifiquese por region desde el principio (`G95-4`/`G95-6`)
     y declarese `n_min_adopcion` ANTES de ver el dato."
  2. `G95-5` -- LEER LO QUE CONTIENE UN `feed_license`. "Se detecto la COLUMNA;
     nadie ha leido los VALORES." De si son URLs, SPDX o prosa libre depende si
     el `Patron 117` se automatiza o solo se semiautomatiza.
  3. `95-D1` -- ARREGLAR EL LECTOR ANTES DE USARLO: resolver la familia NOMBRADA
     primero y anyadir las TRES formas de Apache-2.0 (texto completo, cabecera
     corta, `NOTICE`).
  4. `95-D2` -- ANYADIR EL MANIFIESTO DEL ECOSISTEMA AL BARRIDO: `DESCRIPTION`,
     `package.json`, `pyproject.toml`, `Cargo.toml`, `pom.xml`.
  5. `G95-7` -- POR QUE `attributions.txt` TAMBIEN ESTA A CERO. Midase sobre 80.

🔴 EL RIESGO CENTRAL, DECLARADO ANTES DE MEDIR. La 95 midio el canal: el espejo
`urls.latest` del catalogo da 97,73 % de exito y el canal DIRECTO de operador da
11 de 225. Esta pasada depende ENTERAMENTE del espejo. Si el espejo cae, esta
pasada mide el proxy y no el mundo -- y eso se sella en el sobre como CLASE, con
control positivo pegado, en vez de descubrirse a mitad.

🔴 LO QUE ESTA PASADA NO REABRE (heredado "MEDIDO Y NO VIRGEN"): los tres
denominadores anidados y sus cifras (`D1` 6.958 / 2.650, `D2` 11 y 86, `D3` 5 y
80), la adopcion CERO de `licenses.txt` sobre `D3' = 80`, la existencia y la
NO-NORMATIVIDAD de `feed_license`, los nueve campos normativos de
`feed_info.txt`, el censo de 48 ficheros sobre `D3'`, el solape 3.614/3.615.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en este comentario):
Obligacion 25 / 62-L3 : se mide contra `git show HEAD:`, nunca el working tree.
Obligacion  9 : la virginidad se mide en los CUATRO idiomas de trabajo.
Obligacion  7 (63/86/87): EL CONTROL POSITIVO VA PEGADO A CADA EJE, salida 1.
Obligacion  6 / 70: autotest DENTRO, una familia por rama, salida 1.
Obligacion 83 : el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
Obligacion 97 (`90-D1`): prosa y token se miden POR SEPARADO. Aqui MUERDE y se
                declara de antemano: `feed_license`, `attributions.txt`,
                `package.json` y `pyproject.toml` son IDENTIFICADORES con `_` y
                con `.`, y `count_word` los partiria.
Obligacion 104: `proporcion()` devuelve la CADENA con denominador pegado.
Obligacion 106: `extremo_de_serie()` devuelve INPUNTUABLE por debajo de n_min.
Obligacion 114 (`93-D4`, confirmada tres veces): LAS OCHO FUNCIONES SE HEREDAN
                COMO CODIGO, por splice literal desde
                `compose/pasada95_sonda_virginidad.py`, SIN REESCRIBIRLAS.
Obligacion 113 (`93-D7`): el splice se ancla con `assert` de coincidencias --
                aqui se endurece a IGUALDAD DE BYTES contra el fichero fuente.
`94-D5`: se EJECUTA tras el splice, no solo `ast.parse`.
`95-D5` / `89-D1` de retail: NUNCA `grep -c ... || echo 0` en la cadena.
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

# ---------------------------------------------------------------------------
# OBLIGACION 114 + 113 ENDURECIDA: EL SPLICE SE COMPRUEBA, NO SE AFIRMA.
# Las siete funciones de arriba son los BYTES de
# `compose/pasada95_sonda_virginidad.py` lineas 61-142. Si alguien las toca aqui
# o alli, esto cae. `93-D7` pedia un conteo de coincidencias; la 95 lo cumplio
# con `assert` de conteo. Aqui se sube el liston a IGUALDAD DE BYTES, porque un
# conteo igual admite una funcion reescrita.
# ---------------------------------------------------------------------------
import pathlib

_AQUI = pathlib.Path(__file__).resolve()
_FUENTE = _AQUI.parent / "pasada95_sonda_virginidad.py"
_ESTE_BLOQUE = (55, 136)        # lineas 1-indexadas de ESTE fichero
_BLOQUE_FUENTE = (61, 142)      # lineas 1-indexadas de la FUENTE


def comprobar_splice():
    if not _FUENTE.exists():
        print(f"  🔴 SPLICE NO COMPROBABLE: no existe {_FUENTE.name}")
        sys.exit(1)
    aqui = _AQUI.read_text(encoding="utf-8").splitlines()
    alla = _FUENTE.read_text(encoding="utf-8").splitlines()
    a = "\n".join(aqui[_ESTE_BLOQUE[0] - 1:_ESTE_BLOQUE[1]])
    b = "\n".join(alla[_BLOQUE_FUENTE[0] - 1:_BLOQUE_FUENTE[1]])
    if a != b:
        print("  🔴 SPLICE ROTO: el bloque heredado NO es identico byte a byte.")
        for i, (x, y) in enumerate(zip(a.splitlines(), b.splitlines())):
            if x != y:
                print(f"     primera divergencia en la linea {i+1} del bloque:")
                print(f"       aqui : {x[:90]}")
                print(f"       alla : {y[:90]}")
                break
        sys.exit(1)
    # obligacion 113: ancla por CONTEO, ademas de por bytes.
    n_def = len(re.findall(r'^def ', a, re.M))
    # 🔴 `96-D1`, MEDIDO AQUI: el bloque heredado trae OCHO `def`, no siete.
    # `pasada95_sonda_virginidad.py` se describe a si mismo como "SIETE
    # funciones" en sus lineas 55, 241 y 291 y como "SEIS" en la 141: cuatro
    # autodescripciones del MISMO bloque, tres cifras distintas, ninguna
    # correcta. Sobrevivio porque NADIE CONTABA. Aqui se cuenta.
    assert n_def == 8, f"el bloque heredado debe traer 8 `def`, trae {n_def}"
    print(f"  ✅ SPLICE VERIFICADO POR BYTES contra {_FUENTE.name}:"
          f"{_BLOQUE_FUENTE[0]}-{_BLOQUE_FUENTE[1]} "
          f"({len(a.encode())} B, {n_def} funciones). NO REESCRITAS.")
    print(f"  🔴 `96-D1`: la fuente se llama a si misma 'SIETE funciones' "
          f"(lineas 55/241/291) y 'SEIS' (linea 141). Son {n_def}.")
    print(f"  🔴 `96-D2`: la fuente declara en su docstring 'el splice se ancla "
          f"con assert de coincidencias' (obligacion 113) y contiene CERO "
          f"`assert`. Idem `pasada94_sonda_virginidad.py`.")


# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA.
# La rama que esta pasada estrena y que MAS importa es la de obligacion 97: los
# nombres de esta pasada llevan `_` y `.`, y `count_word` los PARTE. Si el
# autotest no cubriera eso, la sonda diria "virgen" sobre un termino que la KB
# menciona en todas partes.
# ---------------------------------------------------------------------------
def autotest():
    n = 0
    print("=" * 100)
    print("AUTOTEST (obligacion 6/70/83) -- una familia por rama, OCHO funciones heredadas")
    print("=" * 100)
    comprobar_splice()

    # --- fold ---------------------------------------------------------------
    assert fold("Región") == "region", fold("Región")
    assert fold("ADOPCIÓN") == "adopcion"
    n += 1

    # --- count_word: `_` ES frontera en PROSA -------------------------------
    assert count_word("licencia", "la licencia y la licencias") == 1
    assert count_word("feed", "feed_license feed") == 2, \
        "en PROSA `_` es frontera, luego `feed_license` contiene la palabra `feed`"
    n += 1

    # --- count_token: `_` NO es frontera en CODIGO --------------------------
    # 🔑 LA RAMA DE ESTA PASADA. Si esto cae, toda la sonda miente.
    assert count_token("feed", "feed_license feed") == 1, \
        "en CODIGO `feed_license` NO es una mencion del token `feed`"
    assert count_token("feed_license", "feed_license feed") == 1
    assert count_token("attributions.txt", "attributions.txt") == 1
    n += 1

    # --- es_cabecera --------------------------------------------------------
    assert es_cabecera("## 726. titulo")
    assert es_cabecera("#")
    assert not es_cabecera("#sin espacio")
    assert not es_cabecera("texto ## no cabecera")
    n += 1

    # --- idiomas_independientes --------------------------------------------
    ni, _ = idiomas_independientes([("es", "censo"), ("pt", "censo"),
                                    ("en", "census"), ("it", "censimento")])
    assert ni == 3, ni
    n += 1

    # --- conjuncion_en_expresion -------------------------------------------
    ok, _ = conjuncion_en_expresion("tasa de feed_license por region", ["tasa", "region"])
    assert ok
    ok2, _ = conjuncion_en_expresion("tasa aqui\ny region alla", ["tasa", "region"], ventana=0)
    assert not ok2, "sin ventana, dos lineas NO son una expresion"
    ok3, _ = conjuncion_en_expresion("tasa aqui\ny region alla", ["tasa", "region"], ventana=1)
    assert ok3
    n += 1

    # --- proporcion / extremo_de_serie: HUECO != INPUNTUABLE != 0 % ---------
    assert "HUECO" in proporcion(0, 0)
    assert "6/17" in proporcion(6, 17)
    assert "INPUNTUABLE" in extremo_de_serie(6, 17, n_min=30)
    assert "HUECO" in extremo_de_serie(0, 0, n_min=30)
    assert "%" in extremo_de_serie(40, 80, n_min=30)
    n += 1

    if n != 7:
        print(f"  🔴 AUTOTEST INCOMPLETO: {n} de 7")
        sys.exit(1)
    print(f"  => {n} familias verdes cubriendo OCHO funciones heredadas. "
          f"El instrumento esta ESTRENADO.")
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

# VALO = `G95-5`: lo que CONTIENE un `feed_license`, no si la columna esta
# DEN8 = `G95-1`: la tasa sobre `D3' = 80`, estratificada, no sobre 17
# ATRI = `G95-7`: por que `attributions.txt` tambien esta a cero
# LECT = `95-D1`/`95-D2`: el lector arreglado (3 formas Apache + manifiestos)
# MED  = control POSITIVO -- debe salir OCUPADO
# CTL  = control inventado -- si aparece, la sonda esta rota
#
# 🔴 MODO: `tok` mide con `count_token` (obligacion 97). Todo identificador con
# `_` o `.` va en `tok`; la prosa va en `pal`.
TERMS = [
    # --- `G95-5`: EL CONTENIDO del campo, no su presencia -------------------
    ("valor de feed_license",              "VALO", "pal"),
    ("contenido del campo",                "VALO", "pal"),
    ("que contiene un feed_license",       "VALO", "pal"),
    ("prosa libre",                        "VALO", "pal"),
    ("url o spdx",                         "VALO", "pal"),
    ("forma del valor",                    "VALO", "pal"),
    # --- `G95-1`: la tasa sobre 80, estratificada ---------------------------
    ("tasa de feed_license",               "DEN8", "pal"),
    ("sobre los 80",                       "DEN8", "pal"),
    ("estratificado por region",           "DEN8", "pal"),
    ("estratificar por region",            "DEN8", "pal"),
    ("n_min_adopcion",                     "DEN8", "tok"),
    # --- `G95-7`: el segundo mecanismo oficial a cero -----------------------
    ("attributions.txt",                   "ATRI", "tok"),
    ("atribucion del feed",                "ATRI", "pal"),
    ("mecanismo oficial sin uso",          "ATRI", "pal"),
    # --- `95-D1` / `95-D2`: el lector arreglado -----------------------------
    ("cabecera corta",                     "LECT", "pal"),
    ("tres formas",                        "LECT", "pal"),
    ("manifiesto del ecosistema",          "LECT", "pal"),
    ("pyproject.toml",                     "LECT", "tok"),
    ("Cargo.toml",                         "LECT", "tok"),
    ("familia nombrada primero",           "LECT", "pal"),
    # --- CONTROL POSITIVO (obligacion 7): debe salir OCUPADO ---------------
    ("licencia",                           "MED",  "pal"),
    ("region",                             "MED",  "pal"),
    ("catalogo",                           "MED",  "pal"),
    ("feed_license",                       "MED",  "tok"),
    # --- CONTROL INVENTADO: si aparece, la sonda esta rota -----------------
    ("qqzzyx virginidad pasada96",         "CTL",  "pal"),
    ("zzqqxy_token_inventado_96",          "CTL",  "tok"),
    ("flogisto de los feeds",              "CTL",  "pal"),
]

print("=" * 100)
print("SONDA DE VIRGINIDAD -- pasada 96 (travel)")
print("=" * 100)
print(f"  corpus: {TOTAL_B} B en {len(FILES)} ficheros, contra `git show HEAD:`")
print(f"  cabeceras indexadas: {len(HEAD)}")
print()
print(f"  {'termino':<36}{'eje':<7}{'modo':<6}{'n':>7}   cabeceras que lo llevan")
print("  " + "-" * 96)

por_eje = collections.defaultdict(lambda: [0, 0])   # [terminos, ocupados]
cab_no_cero = []
rojo_ctl = 0
for term, eje, modo in TERMS:
    f = fold(term)
    fn = count_token if modo == "tok" else count_word
    n = sum(fn(f, v) for v in CORPUS_F.values())
    cab = [(p, ln, l) for p, ln, l, lf in HEAD_F if fn(f, lf)]
    por_eje[eje][0] += 1
    if n:
        por_eje[eje][1] += 1
        if cab:
            cab_no_cero.append((term, cab))
    if eje == "CTL" and n:
        rojo_ctl += 1
    marca = ""
    if eje == "CTL":
        marca = "  <== 🔴 CONTROL INVENTADO APARECE: SONDA ROTA" if n else "  (verde)"
    elif eje == "MED" and not n:
        marca = "  <== 🔴 CONTROL POSITIVO A CERO: SONDA CIEGA"
    print(f"  {term:<36}{eje:<7}{modo:<6}{n:>7}   {len(cab)}{marca}")

print()
print("=" * 100)
print("VEREDICTO POR EJE (obligacion 7: el control positivo va PEGADO)")
print("=" * 100)
CONCLUYENTE = {}
for eje in ["VALO", "DEN8", "ATRI", "LECT"]:
    t, o = por_eje[eje]
    CONCLUYENTE[eje] = (o == 0)
    estado = "VIRGEN" if o == 0 else f"OCUPADO ({o} de {t} terminos con n>0)"
    print(f"  {eje}: {estado}")
for eje in ["MED", "CTL"]:
    t, o = por_eje[eje]
    print(f"  {eje}: {o} de {t} con n>0"
          + ("  (se espera TODOS)" if eje == "MED" else "  (se espera NINGUNO)"))

med_t, med_o = por_eje["MED"]
if med_o != med_t:
    print("\n  🔴 LA SONDA ESTA CIEGA: algun control positivo salio a cero. SALIDA 1.")
    sys.exit(1)
if rojo_ctl:
    print("\n  🔴 LA SONDA ESTA ROTA: un control inventado aparece. SALIDA 1.")
    sys.exit(1)
print(f"\n  ✅ CONTROLES: VERDE {med_t} positivos · ROJO 0 inventados "
      f"({por_eje['CTL'][0]} probados).")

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
CUADS = [("valor",      "value",       "valor",       "valore"),
         ("campo",      "field",       "campo",       "campo"),
         ("atribucion", "attribution", "atribuicao",  "attribuzione"),
         ("manifiesto", "manifest",    "manifesto",   "manifesto"),
         ("cabecera",   "header",      "cabecalho",   "intestazione"),
         ("region",     "region",      "regiao",      "regione")]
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
print()
print("=" * 100)
print("RESUMEN PARA EL SOBRE")
print("=" * 100)
virgenes = [e for e in ["VALO", "DEN8", "ATRI", "LECT"] if CONCLUYENTE[e]]
ocupados = [e for e in ["VALO", "DEN8", "ATRI", "LECT"] if not CONCLUYENTE[e]]
print(f"  EJES VIRGENES : {', '.join(virgenes) if virgenes else 'ninguno'}")
print(f"  EJES OCUPADOS : {', '.join(ocupados) if ocupados else 'ninguno'}")
print(f"  corpus {TOTAL_B} B · {len(FILES)} ficheros · {len(HEAD)} cabeceras · "
      f"{len(TERMS)} terminos en {len(por_eje)} ejes")

print()
print("=" * 100)
print("🔑 `96-D3` -- PROCEDENCIA DE LAS MENCIONES: 'NOMBRADO' NO ES 'MEDIDO'")
print("=" * 100)
print("""  Una sonda de virginidad corrida sobre el plano que la pasada ANTERIOR nomino
  devuelve OCUPADO SIEMPRE, porque la nominacion misma esta en el corpus. El
  veredicto binario VIRGEN/OCUPADO no puede distinguir "ya se midio" de "la 95
  escribio que habria que medirlo". Se mide la PROCEDENCIA: cuantas de las
  apariciones caen dentro de una ventana de 15 lineas de un marcador de la 95
  (`pasada 95`, `G95-`, `95-D`, `95-P`).""")
print()

MARCA_95 = re.compile(r'pasada 95|g95-|95-d[0-9]|95-p[0-9]')
VENT = 15

lineas_por_fich = {p: v.splitlines() for p, v in CORPUS_F.items()}
marcadas = {}
for p, ls in lineas_por_fich.items():
    s = set()
    for i, l in enumerate(ls):
        if MARCA_95.search(l):
            for j in range(max(0, i - VENT), min(len(ls), i + VENT + 1)):
                s.add(j)
    marcadas[p] = s

print(f"  {'termino':<36}{'eje':<7}{'total':>7}{'de la 95':>10}{'previo':>9}   veredicto")
print("  " + "-" * 96)
previo_por_eje = collections.defaultdict(int)
for term, eje, modo in TERMS:
    if eje in ("MED", "CTL"):
        continue
    f = fold(term)
    fn = count_token if modo == "tok" else count_word
    tot = n95 = 0
    for p, ls in lineas_por_fich.items():
        for i, l in enumerate(ls):
            c = fn(f, l)
            if c:
                tot += c
                if i in marcadas[p]:
                    n95 += c
    previo = tot - n95
    previo_por_eje[eje] += previo
    if tot == 0:
        ver = "VIRGEN (0 menciones)"
    elif previo == 0:
        ver = "🥇 VIRGEN DE MEDIDA (todo viene de la nominacion de la 95)"
    else:
        ver = f"⚠️ {previo} mencion/es ANTERIORES a la 95: LEER ANTES DE SELLAR"
    print(f"  {term:<36}{eje:<7}{tot:>7}{n95:>10}{previo:>9}   {ver}")

print()
for eje in ["VALO", "DEN8", "ATRI", "LECT"]:
    pv = previo_por_eje[eje]
    print(f"  {eje}: {pv} menciones ajenas a la 95  "
          + ("=> 🥇 VIRGEN DE MEDIDA" if pv == 0 else "=> OCUPADO DE VERDAD, auditar"))
