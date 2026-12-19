#!/usr/bin/env python3
r"""Puerta de calidad — pasada 79 (travel).

HEREDADA de `compose/pasada78_puerta.py` y EXTENDIDA. Copia literal de la 78 más
UNA comprobación nueva, y nada se ha quitado.

Lo que añade la pasada 79, y nace de un defecto MEDIDO en esta misma pasada:

  NUEVO 13 `_chequeo_autosiembra()`: la pasada 78 publicó DIEZ cifras de
           virginidad `0/0` y **su propia prosa las volvió falsas en el mismo
           commit**. Medido por `compose/pasada79_sonda_virginidad.py` contra
           `git show HEAD:`: `data portability` 0/0 -> 4, `dma` 0/0 -> 6,
           `open banking` 0/0 -> 2, y el ÚNICO acierto de `right to port`, de
           `mandated access`, de `acceso obligatorio`, de `article 6(9)` y de
           `guardian de acceso` es **literalmente la línea que los declaraba
           `0/0`**. Nada en la puerta de la 78 lo detectaba.

           La comprobación NO prohíbe declarar virginidad: prohíbe declararla
           **sin decir contra qué ESTADO del repositorio se midió**. Una sección
           que nombra `git show HEAD:` es investigación verificable; la misma
           cifra sin ese ancla es un dato que el propio commit puede falsear.

           🥇 Y se instrumenta lo que la 79 midió como la parte BUENA: la
           autosiembra fue **10 de 10 en PROSA y 0 de 14 en CABECERAS**, así que
           `62-L1` (sondear el índice de cabeceras) es INMUNE al defecto que
           `62-L3` descubrió. Las dos lecciones son complementarias.

--- cabecera heredada de la pasada 78 -------------------------------------
Puerta de calidad — pasada 78 (travel).

HEREDADA de `compose/pasada77_puerta.py` y EXTENDIDA. La obligación dice que la
puerta se HEREDA, no se reescribe: este fichero es copia literal de la de la 76
más UNA comprobación nueva, y nada se ha quitado.

🔴 ADVERTENCIA SOBRE EL LINAJE, MEDIDA ANTES DE SELLAR EL SOBRE DE LA 77:
   `pasada74_puerta.py` y `pasada75_puerta.py` son BYTE-IDÉNTICOS
   (`sha256 6bf8511c06ae…`). La 75 NO añadió ninguna comprobación pese a que la
   regla de herencia exige «más UNA», y su cabecera interna sigue diciendo
   «pasada 74». Se deja escrito para que el recuento de comprobaciones de esta
   puerta no se lea como 76 pasos de trabajo: son menos.

Lo que añade la pasada 78, y nace de un defecto MEDIDO en esta misma pasada:

  NUEVO 12 `_chequeo_homografo_anfitrion()`: la obligación 5 heredada exige anclar
           todo sondeo de subcadena A PALABRA. Esta pasada midió que **el anclaje
           a palabra NO SALVA DE UN HOMÓGRAFO DE LA LENGUA ANFITRIONA**: el
           término `era` daba **332 aciertos y 18 CABECERAS** en esta KB, y no es
           la European Union Agency for Railways — es el pretérito imperfecto de
           *ser*, porque esta KB escribe en español. La coincidencia es una
           PALABRA ENTERA, así que el anclaje la acepta por diseño.

           Especie distinta de la de `retail` 60/62: allí los contaminantes eran
           VOCABULARIO DE DOMINIO (`hours`, `trading`); aquí es GRAMÁTICA, y es
           inmune al instrumento que se creó para el caso anterior.

           La comprobación NO prohíbe nombrar el término: prohíbe APOYAR UNA
           CIFRA DE COBERTURA en él sin declararlo. Una cifra con su marca de
           barrado (`BARRADO`, `contaminante`, `homógrafo`, `basura`,
           `inservible`) es investigación honesta; la misma cifra sin marca es un
           dato falso. Por eso el chequeo exime lo declarado y cuenta lo demás.

  NUEVO 11 `_chequeo_honestidad_del_escaneo()`: la puerta IMPRIMÍA
           `SIN FRONTMATTER` y `SIN NEWLINE FINAL` y **no los sumaba a
           `total_defectos`** — no hay `+= 1` en esa rama. Resultado real: salía
           `0` sobre un corpus con CINCO ficheros sin frontmatter, violando la
           regla del propio proyecto. **Una condición que se imprime y no se
           cuenta es una condición que no se comprueba.**

           Y al ir a arreglarlo apareció un CONFLICTO ENTRE DOS INVARIANTES DE
           ESTA KB: 4 de esos 5 ficheros llevan sello `sha256₁₂` CITADO y
           RECOMPUTABLE, que esta misma puerta verifica, así que AÑADIRLES
           FRONTMATTER ROMPERÍA EL SELLO. No se puede cumplir las dos reglas a
           la vez. La salida no es elegir: es EXIMIR EXPLÍCITAMENTE AL SOBRE
           SELLADO, CON SU RAZÓN, y exigir el frontmatter en todo lo demás,
           CONTÁNDOLO.

           La función además ASEVERA QUE EL ESCANEO LEYÓ ALGO (`archivos > 0` y
           `filas_datos > 0`), que es la deuda 7 que `retail` 60 dejó abierta:
           su puerta informaba de un escaneo limpio sobre un corpus VACÍO y
           salía 0, porque sus controles positivos son cadenas fijas que disparan
           se haya leído el corpus o no. Un escaneo vacío es byte-idénticamente
           igual, en forma, a uno correcto. Aquí ya no.

--- cabecera heredada de la pasada 76 -------------------------------------
Puerta de calidad — pasada 76 (travel).

HEREDADA de `compose/pasada75_puerta.py` y EXTENDIDA. La obligación dice que la
puerta se HEREDA, no se reescribe: este fichero es copia literal de la de la 75
más UNA comprobación nueva, y nada se ha quitado.

Lo que añade la pasada 76, y nace de un defecto MEDIDO en esta misma pasada:

  NUEVO 10 `_chequeo_indice_global()`: el índice de `intel/trends.md` está
           declarado GLOBAL Y CONTIGUO desde la pasada 53. La pasada 75 lo
           REINICIÓ: el máximo era `## 566.` y escribió `## 0.` … `## 6.`
           (SIETE secciones, no seis: el `## 0.` sólo apareció al MEDIRLO).
           Un índice global con dos tramos `1–6` es irrecuperable sin leer
           fechas, y nadie lo detectó porque NINGUNA comprobación lo miraba.
           La función extrae `^## (\d+)\.` en orden de aparición y exige que
           la secuencia sea ESTRICTAMENTE CRECIENTE. El tramo de la 75 se
           declara como EXCEPCIÓN CONOCIDA, con su razón, para que la puerta
           siga siendo útil en el commit; cualquier reinicio NUEVO la rompe.
           Es la primera comprobación de esta KB sobre un CONTADOR y no sobre
           un contenido.

--- cabecera heredada de la pasada 75 -------------------------------------
Puerta de calidad — pasada 74 (travel).

HEREDADA de `compose/pasada73_puerta.py` y EXTENDIDA. La obligación 6 dice que la
puerta se HEREDA, no se reescribe: este fichero es copia literal de la de la 73
más UNA comprobación nueva, y nada se ha quitado.

Lo que añade la pasada 74, y nace de un defecto MEDIDO en esta misma pasada:

  NUEVO 9  `licencia_por_reenvio()`: un fichero de licencia puede NO SER la
           licencia sino un REENVÍO a otro fichero. Defecto real de esta pasada:
           `valhalla/valhalla` (6.566★) tiene `LICENSE.md` de **44 bytes** cuyo
           contenido íntegro es `For license information see [here](COPYING)`.
           `familia_licencia()` sobre ese blob devuelve DESCONOCIDA, y un censo
           que no siguiera el reenvío habría publicado un repositorio **MIT** de
           6.566★ como licencia no determinada o propietaria. La función exige:
           si el blob pesa < 200 B y contiene una referencia a otro fichero
           (COPYING, LICENSE*, NOTICE) o un enlace markdown, NO se clasifica —
           se devuelve REENVIO:<destino> para que el censo lo siga.
           Es el CUARTO estado de licencia de esta flota, y el primero que rompe
           al medidor en vez de al dato.

--- cabecera heredada de la pasada 73 -------------------------------------
Puerta de calidad — pasada 73 (travel).

HEREDADA de `compose/pasada72_puerta.py` y EXTENDIDA. La obligación 5 dice que la
puerta se HEREDA, no se reescribe: este fichero es una copia literal de la de la
72 (que a su vez heredaba la de la 71) más DOS comprobaciones nuevas, y nada se
ha quitado.

Lo que añade la pasada 73, y por qué — las dos nacen de defectos MEDIDOS en esta
misma pasada, no de una intuición:

  NUEVO 7  `familia_licencia()`: clasifica una licencia por PRECEDENCIA DE
           CLÁUSULA y no por el primer término que case en una alternación.
           Defecto real de esta pasada: una alternación `grep -oiE '(MIT|BSD|...|
           All rights reserved)'` sobre el blob de `cdvcz/datex2` devolvió
           *All rights reserved* y estuvo a un paso de publicarse como
           **licencia propietaria**. El texto canónico de BSD-3-Clause CONTIENE
           la frase *«All rights reserved.»* en su segunda línea y NO contiene
           la cadena «BSD» en ninguna parte. La frase sólo significa
           «propietaria» cuando NO hay concesión de permiso en el mismo fichero.
           La función exige: primero buscar la CONCESIÓN («Redistribution and
           use», «Permission is hereby granted», «Licensed under the Apache»,
           «Licence européenne», «CC0», «GNU»), y sólo en su ausencia declarar
           propietario.

  NUEVO 8  `_chequeo_denominador()`: toda afirmación de AUSENCIA en el corpus
           («cero», «ninguno», «no existe») debe llevar un denominador en la
           misma frase. Es la obligación 12 (*dos denominadores siempre*)
           convertida en instrumento: la 72 la cumplió a mano y la 73 la
           comprueba. Sin denominador, una ausencia no es una medición: es una
           impresión, y la refutación de `72-P5` costó exactamente eso.

Lo que añadía la pasada 72, y se conserva literalmente:

  NUEVO 4  Verifica que CADA bloque regional `### <Region>` de intel/market.md
           cae DENTRO del ancla `## Opportunities by region`, caminando hacia
           ARRIBA desde el bloque hasta su encabezado de nivel 2. La pasada 71
           comprobaba el ancla (que es única) pero no que los bloques colgaran
           de ella: un `### LATAM` escrito por debajo de
           `## Posicionamiento Globant` habría pasado la puerta de la 71.

  NUEVO 5  Detecta cabecera-como-dato por PLANTILLA y no sólo por tupla fija:
           cualquier fila de datos cuyas celdas sean TODAS nombres de columna
           genéricos se marca, aunque la combinación exacta no esté en
           CABECERAS. La 71 sólo cazaba las cuatro tuplas que conocía.

  NUEVO 6  Comprueba que todo `sha256` de 12 dígitos citado en el corpus para un
           sobre sellado coincide con el fichero que nombra, cuando ese fichero
           existe en el repositorio. Un sello que no se puede recomputar no es
           un sello.

La obligación 4 de la pasada 69 exige que la puerta vaya COMO CÓDIGO y que los
controles se aserten ANTES de escanear el corpus. Este fichero es esa puerta.

No ejecuta código de terceros: sólo lee bytes.

    python3 compose/pasada71_puerta.py            # escanea el repositorio entero
    python3 compose/pasada71_puerta.py --solo-controles
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# Vocabulario de marcadores de posición.
#
# Defecto documentado por retail (pasada 54) y reproducido por travel: el token
# `N/A` NO va aquí. Hay celdas cuyo HALLAZGO es la ausencia ("no existe padrón")
# y marcarlas como placeholder es un falso positivo. El token se retira a
# propósito y se deja constancia.
# --------------------------------------------------------------------------
VOCABULARIO = (
    "nombre del agente",
    "descripcion breve",
    "descripción breve",
    "tu repo aqui",
    "tu repo aquí",
    "ejemplo.com",
    "foo/bar",
    "lorem ipsum",
    "xxx",
    "tbd",
)

# Cabeceras que son LEGÍTIMAS como primera fila de una tabla y sólo son un
# defecto si aparecen como FILA DE DATOS. Esta es la regla que la pasada 53 de
# retail dejó escrita COMO COMENTARIO y nunca implementó; aquí va como código.
CABECERAS = (
    ("nombre", "repo", "licencia"),
    ("name", "repo", "license"),
    ("agente", "repo", "licencia"),
    ("repo", "estrellas", "licencia"),
)

# NUEVO 5 (pasada 72): nombres de columna genéricos. Una fila de DATOS cuyas
# celdas sean todas de este conjunto es una cabecera escrita como dato, aunque
# su combinación exacta no figure en CABECERAS.
GENERICAS = frozenset((
    "nombre", "name", "repo", "repositorio", "licencia", "license",
    "agente", "agent", "estrellas", "stars", "descripcion", "descripción",
    "description", "region", "región", "url", "enlace", "link", "tipo",
))

FILA = re.compile(r"^\s*\|(.+)\|\s*$")
# Un separador REAL lleva al menos un guion. Sin esa condición, `|  |  |  |`
# —que es una fila vacía— casaba como separador y nunca se contaba.
SEPARADOR = re.compile(r"^\s*\|[\s:\-|]*-[\s:\-|]*\|\s*$")
VALLA = re.compile(r"^\s*(```|~~~)")


def celdas(linea: str) -> list[str]:
    m = FILA.match(linea)
    if not m:
        return []
    return [c.strip().strip("*`").lower() for c in m.group(1).split("|")]


def es_cabecera_conocida(cs: list[str]) -> bool:
    """Busca el patrón en CUALQUIER ventana contigua, no sólo en el prefijo.

    Defecto cazado por el control positivo 0 de esta misma puerta: una fila
    numerada (`| 1 | nombre | repo | licencia |`) esconde la cabecera tras la
    primera celda y la comparación por prefijo no la veía."""
    for patron in CABECERAS:
        n = len(patron)
        for off in range(0, max(0, len(cs) - n + 1)):
            if tuple(cs[off : off + n]) == patron:
                return True
    return False


def escanear(texto: str) -> dict:
    """Devuelve los defectos de UN fichero. Ignora el interior de los bloques
    cercados: un ejemplo de cabecera-como-dato dentro de ``` es inerte."""
    defectos = {"cabecera_como_dato": [], "placeholder": [], "fila_vacia": []}
    dentro_valla = False
    lineas = texto.splitlines()
    for i, linea in enumerate(lineas, start=1):
        if VALLA.match(linea):
            dentro_valla = not dentro_valla
            continue
        if dentro_valla:
            continue
        cs = celdas(linea)
        if not cs:
            continue
        if SEPARADOR.match(linea):
            continue
        # ¿es la PRIMERA fila de su tabla? entonces una cabecera es legítima.
        anterior = lineas[i - 2] if i >= 2 else ""
        primera_de_tabla = not FILA.match(anterior)
        if es_cabecera_conocida(cs) and not primera_de_tabla:
            defectos["cabecera_como_dato"].append(i)
        # NUEVO 5 (pasada 72): cabecera-como-dato por PLANTILLA. Una fila de
        # datos con >=3 celdas no vacías, TODAS ellas nombres de columna
        # genéricos, es una cabecera escrita como dato aunque su combinación
        # exacta no esté en CABECERAS. Se exige >=3 para no marcar una fila
        # legítima de dos celdas como `| Licencia | MIT |`.
        elif not primera_de_tabla:
            llenas = [c for c in cs if c]
            if len(llenas) >= 3 and all(c in GENERICAS for c in llenas):
                defectos["cabecera_como_dato"].append(i)
        if all(c == "" for c in cs):
            defectos["fila_vacia"].append(i)
        for cel in cs:
            # Comparación por celda COMPLETA: evita casar `xxx` dentro de una
            # palabra legítima, que fue el tercer falso positivo de retail.
            if cel in VOCABULARIO:
                defectos["placeholder"].append((i, cel))
    return defectos


# --------------------------------------------------------------------------
# CONTROLES — se asertan ANTES del corpus (obligación 4).
# Los positivos son BYTES DE TERCEROS tomados antes de sellar el sobre
# (obligación 8): longitud y sha256₁₂ de ficheros del plano ADS-B.
# --------------------------------------------------------------------------
POSITIVOS_BYTES = {
    # --- plano de la pasada 72: estadística de turismo Reg. (UE) 692/2011 --
    # fichero de terceros                                    (bytes,  sha256₁₂)
    "eurostat/eurostat-map:LICENSE": (14146, "b70e7f202a5c"),
    "es-ine/mcp:LICENSE.md": (14167, "21c8059361fd"),
    "amattioc/SDMX:LICENSE": (13826, "469bc06528d4"),
    "uscensusbureau/us-census-bureau-data-api-mcp:LICENSE": (7047, "6d489af62926"),
    "bis-med-it/pysdmx:LICENSE": (648, "4924456fe245"),
    "ilostat/Rilostat:LICENSE": (62, "0e5d8e664dae"),
    "badosa/JSON-stat:LICENSE": (642, "1a847ffc1883"),
    "unicef-drp/unicefData:LICENSE": (1087, "a1bb55518a39"),
    "SidneyBissoli/ibge-br-mcp:LICENSE": (1087, "e850bd7b908d"),
    "ondata/istat_mcp_server:LICENSE.txt": (1072, "c13d24309b22"),
    "ondata/opensdmx:LICENSE": (1070, "bf55a2697938"),
    "epam/statgpt:LICENSE": (1068, "50a8c953c3fd"),
    # --- plano de la pasada 71: meteorología aeronáutica OMM/OACI ---------
    # fichero de terceros                                    (bytes,  sha256₁₂)
    "wmo-im/iwxxm-translation:Amd78-2018/metar/BGBW-282350Z.xml": (3300, "c584f5b18a2d"),
    "wmo-im/iwxxm-translation:Amd78-2018/metar/BGBW-282350Z.tac": (63, "aaee5541fff1"),
    "wmo-im/iwxxm-translation:Amd77-2016/metar/metar-LKKV.xml": (6461, "ac1d52eb3dde"),
    "mgoberfield/GIFTs:COPYING": (32473, "1b3782ccad7b"),
    "saeidrastak/IWXXMConverter:LICENSE": (1438, "a4502d8cd5d7"),
    "python-metar/python-metar:LICENSE": (1088, "8d422bdacce2"),
    "hsdn/metar-taf:LICENSE": (731, "1d16945d2826"),
    "moryakovdv/iwxxmConverter:LICENSE": (9158, "7406c86c7a8e"),
    "iblsoft/iwxxm-validator:LICENSE": (11358, "cfc7749b96f6"),
    "avwx-rest/avwx-engine:LICENSE": (1082, "6057eb1a6fd8"),
    "dungnotnull/flight-plan-aviation-ops-agent-skill:LICENSE": (1109, "5a20e8b31dda"),
    # --- heredadas de la pasada 70, se conservan como historia ------------
    "flightaware/dump1090:README-json.md": (13303, "257bd2cc2720"),
    "wiedehopf/readsb:COPYING": (35149, "3972dc9744f6"),
}

# Censo PRE-SELLO de árboles (canal `git`, antes del sobre). Son hechos de
# terceros: si un día no cuadran, la sonda cambió, no el hallazgo.
ANCLAS_ARBOL = {
    # --- censo PRE-SELLO de la pasada 72 (canal `git`, antes del sobre) ----
    "khaeru/sdmx": {"ficheros": 171, "sdmx": 130},
    "dr-leo/pandaSDMX": {"ficheros": 149, "sdmx": 121},
    "ropengov/eurostat": {"ficheros": 173, "sdmx": 5, "json_stat": 0},
    "predicador37/pyjstat": {"ficheros": 73, "sdmx": 0},
    "badosa/JSON-stat": {"ficheros": 45, "json_stat": 4},
    "sdmx-twg/sdmx-json": {"ficheros": 40, "sdmx": 6},
    "eurostat/statistics-coded": {"ficheros": 74, "sdmx": 0},
    # --- heredadas de la pasada 71 ----------------------------------------
    "wmo-im/iwxxm": {"ficheros": 384, "iwxxm": 95},
    "wmo-im/BUFR4": {"ficheros": 623, "bufr": 577},
    "avwx-rest/avwx-engine": {"ficheros": 174, "metar_taf": 21},
    "mivek/python-metar-taf-parser": {"ficheros": 85, "metar_taf": 46},
    "python-metar/python-metar": {"ficheros": 38, "metar_taf": 11},
}

# Vocabulario CERRADO de `region` exigido por el encargo. Cada variante
# ("Latam", "Europe", "Brazil") se convierte en su propio cubo y rompe el filtro.
REGIONES = ("North America", "EMEA", "APAC", "LATAM", "Global")
ANCLA_OPORTUNIDADES = "## Opportunities by region"

CONTROL_POSITIVO = [
    "| 1 | nombre | repo | licencia |",            # cabecera como DATO (fila 2+)
    "|  |  |  |",                                   # fila vacía
    "| agente | TBD | MIT |",                       # placeholder de vocabulario
    "| x | tu repo aquí | MIT |",
    "| y | lorem ipsum | MIT |",
    "| 1 | 2 | nombre | repo | licencia |",        # NUEVO: cabecera tras DOS celdas
    "| **Nombre** | **Repo** | **Licencia** |",    # NUEVO: cabecera en negrita como dato
]

CONTROL_NEGATIVO = [
    "| `wiedehopf/readsb` | 718 | GPL-3.0 |",       # fila real
    "| EMEA | 1.054 sistemas | CC-BY 3.0 |",
    "| `alt_baro` | `number \\| string` | sin versión de esquema |",
]

# INERTES: deben NO disparar aunque CONTENGAN el patrón.
CONTROL_INERTE = [
    "```\n| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| x | y | z |\n```",
    "| GB | N/A | no publica padrón |",             # `N/A` cuyo hallazgo ES la ausencia
    '| `alt_baro` | `"ground"` | cadena citada como DATO |',
]


def _estructura_tablas(texto: str) -> tuple[int, int, int]:
    """Cuenta tablas, filas de DATOS y tablas sin ninguna fila de datos.

    El test es ESTRUCTURAL: una tabla sin filas de datos es un defecto aunque
    su cabecera sea impecable."""
    tablas = filas = sin_datos = 0
    dentro_valla = False
    en_tabla = False
    datos_de_esta = 0
    for linea in texto.splitlines():
        if VALLA.match(linea):
            dentro_valla = not dentro_valla
            continue
        if dentro_valla:
            continue
        if SEPARADOR.match(linea):
            if not en_tabla:
                en_tabla = True
                tablas += 1
                datos_de_esta = 0
            continue
        if FILA.match(linea):
            if en_tabla:
                filas += 1
                datos_de_esta += 1
            continue
        if en_tabla:
            if datos_de_esta == 0:
                sin_datos += 1
            en_tabla = False
    if en_tabla and datos_de_esta == 0:
        sin_datos += 1
    return tablas, filas, sin_datos


def _assert_controles() -> None:
    fallos = []

    # 1. positivos sintácticos: cada uno debe disparar al menos un defecto
    for i, caso in enumerate(CONTROL_POSITIVO):
        # se le antepone una fila real para que NO sea la primera de su tabla
        texto = "| a | b | c |\n" + caso
        d = escanear(texto)
        if not any(d.values()):
            fallos.append(f"POSITIVO {i} no disparó: {caso!r}")

    # 2. negativos: filas reales, no deben disparar nada
    for i, caso in enumerate(CONTROL_NEGATIVO):
        d = escanear("| a | b | c |\n| --- | --- | --- |\n" + caso)
        if any(d.values()):
            fallos.append(f"NEGATIVO {i} disparó: {caso!r} -> {d}")

    # 3. inertes: contienen el patrón pero son legítimos
    for i, caso in enumerate(CONTROL_INERTE):
        d = escanear("| a | b | c |\n| --- | --- | --- |\n" + caso)
        if any(d.values()):
            fallos.append(f"INERTE {i} disparó: {caso!r} -> {d}")

    # 4. cabecera en PRIMERA fila: legítima, no debe disparar
    d = escanear("| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| a | b | c |")
    if d["cabecera_como_dato"]:
        fallos.append("cabecera legítima en primera fila disparó")

    if fallos:
        print("CONTROLES FALLIDOS:")
        for f in fallos:
            print("  -", f)
        sys.exit(2)
    print(
        f"controles OK: {len(CONTROL_POSITIVO)} positivos, "
        f"{len(CONTROL_NEGATIVO)} negativos, {len(CONTROL_INERTE)} inertes, "
        f"{len(POSITIVOS_BYTES)} anclas de bytes de terceros y "
        f"{len(ANCLAS_ARBOL)} anclas de árbol pre-sello declaradas"
    )



# --------------------------------------------------------------------------
# NUEVO 7 (pasada 73) — familia de licencia por PRECEDENCIA DE CLÁUSULA
# --------------------------------------------------------------------------
# No se clasifica por el primer término que case en una alternación. Primero se
# busca la CONCESIÓN de permiso; «All rights reserved» sólo decide cuando no hay
# ninguna concesión en el fichero. Véase el docstring: el blob BSD-3-Clause de
# `cdvcz/datex2` lleva la frase y es permisivo.

CONCESIONES = (
    ("Apache-2.0", "licensed under the apache license"),
    ("Apache-2.0", "apache license\n                           version 2.0"),
    ("EUPL", "european union public licence"),
    ("EUPL", "licence publique de l"),
    ("CC0", "cc0 1.0 universal"),
    ("AGPL", "gnu affero general public license"),
    ("GPL", "gnu general public license"),
    ("LGPL", "gnu lesser general public license"),
    ("MPL", "mozilla public license"),
    ("MIT", "permission is hereby granted, free of charge"),
    ("BSD", "redistribution and use in source and binary forms"),
)

PROPIETARIO = ("all rights reserved", "proprietary", "todos los derechos reservados")


def familia_licencia(blob: str) -> str:
    """Devuelve la familia, o PROPIETARIA/DESCONOCIDA. La concesión manda."""
    b = blob.lower()
    for familia, marca in CONCESIONES:
        if marca in b:
            return familia
    for marca in PROPIETARIO:
        if marca in b:
            return "PROPIETARIA"
    return "DESCONOCIDA"


# controles de NUEVO 7: se asertan ANTES de escanear el corpus
CONTROL_LICENCIA = (
    # (fragmento de blob, familia esperada)
    ("Copyright (c) 2014, Centrum dopravniho vyzkumu, v.v.i.\nAll rights reserved.\n\n"
     "Redistribution and use in source and binary forms, with or without\n"
     "modification, are permitted provided that the following conditions are met:", "BSD"),
    ("Copyright (c) 2025 CDOT\n\nPermission is hereby granted, free of charge, to any person "
     "obtaining a copy\nof this software", "MIT"),
    ("MIT License\n\nCopyright (c) 2019 Statens vegvesen\n\nPermission is hereby granted, "
     "free of charge", "MIT"),
    ("EUROPEAN UNION PUBLIC LICENCE v. 1.2", "EUPL"),
    ("Creative Commons Legal Code\n\nCC0 1.0 Universal", "CC0"),
    ("GNU AFFERO GENERAL PUBLIC LICENSE\n                       Version 3", "AGPL"),
    # el NEGATIVO que importa: propietario de verdad, sin ninguna concesion
    ("Copyright 2026 Example Ltd.\nAll rights reserved. No part of this software may be "
     "reproduced.", "PROPIETARIA"),
)


def _assert_licencia() -> list[str]:
    fallos = []
    for i, (blob, esperado) in enumerate(CONTROL_LICENCIA):
        real = familia_licencia(blob)
        if real != esperado:
            fallos.append(f"LICENCIA {i}: esperado {esperado}, real {real}")
    return fallos


# --------------------------------------------------------------------------
# NUEVO 9 (pasada 74) — el fichero de licencia que es un REENVÍO, no la licencia
# --------------------------------------------------------------------------

# Umbral declarado ANTES de medir: por debajo de esto ningún texto de licencia
# OSI completo cabe. El MIT canónico más corto medido por esta KB pesa 1.020 B.
UMBRAL_REENVIO = 200

DESTINOS_REENVIO = ("copying", "license", "licence", "notice", "legal")


def licencia_por_reenvio(blob: str) -> str | None:
    """REENVIO:<destino> si el blob es un puntero; None si es licencia de verdad.

    Se comprueba ANTES que `familia_licencia()`: un puntero no se clasifica.
    """
    if len(blob.encode("utf-8")) >= UMBRAL_REENVIO:
        return None
    b = blob.lower()
    # enlace markdown [..](destino) o mención desnuda a otro fichero de licencia
    m = re.search(r"\[[^\]]*\]\(([^)]+)\)", blob)
    if m and any(d in m.group(1).lower() for d in DESTINOS_REENVIO):
        return f"REENVIO:{m.group(1)}"
    for d in DESTINOS_REENVIO:
        if d in b and ("see" in b or "ver " in b or "véase" in b):
            return f"REENVIO:{d}"
    return None


# controles de NUEVO 9: POSITIVOS y NEGATIVOS, asertados ANTES de escanear
CONTROL_REENVIO = (
    # el caso real que lo motivó, byte a byte
    ("For license information see [here](COPYING)\n", "REENVIO:COPYING"),
    ("See LICENSE.txt for details\n", "REENVIO:license"),
    # NEGATIVO 1: una licencia corta pero REAL no debe marcarse como reenvío
    ("Copyright (c) 2026 X\n\nPermission is hereby granted, free of charge, to any "
     "person obtaining a copy of this software, to deal in the Software without "
     "restriction, subject to including the above notice in all copies.", None),
    # NEGATIVO 2: texto corto sin destino de licencia -> no es reenvío
    ("This directory is intentionally left blank.\n", None),
    # NEGATIVO 3: blob largo que MENCIONA COPYING no es un reenvío
    ("Redistribution and use in source and binary forms are permitted. " * 8, None),
)


def _assert_reenvio() -> list[str]:
    fallos = []
    for i, (blob, esperado) in enumerate(CONTROL_REENVIO):
        real = licencia_por_reenvio(blob)
        if esperado is None:
            if real is not None:
                fallos.append(f"REENVIO {i}: esperado None, real {real}")
        elif real != esperado:
            fallos.append(f"REENVIO {i}: esperado {esperado}, real {real}")
    return fallos


# --------------------------------------------------------------------------
# NUEVO 8 (pasada 73) — toda AUSENCIA con su denominador (obligación 12)
# --------------------------------------------------------------------------

AUSENCIA = re.compile(
    r"(?:\bcero\b|\bninguno\b|\bninguna\b|\bno existe\b|\bnadie\b)", re.I
)
# un denominador es: «N de M», «sobre N», «de los N», «poblacion N», «/N», «0/N»
DENOMINADOR = re.compile(
    r"(?:\b\d+\s*(?:de|/|sobre)\s*\d+|\bde los\s+[\d.]+|\bpoblaci[oó]n\b|"
    r"\bdenominador\b|\b[\d.]+\s*(?:repos|repositorios|ficheros|filas|commits)\b)",
    re.I,
)


def _chequeo_denominador(texto: str) -> list[str]:
    """Frases que afirman ausencia sin denominador en la misma frase."""
    sospechosas = []
    for bruto in re.split(r"(?<=[.;:!?])\s+|\n", texto):
        frase = bruto.strip()
        if not frase or frase.startswith(("|", ">", "#", "```")):
            continue  # tablas, citas, encabezados y codigo van aparte
        if AUSENCIA.search(frase) and not DENOMINADOR.search(frase):
            sospechosas.append(frase[:110])
    return sospechosas


CONTROL_DENOM_POSITIVO = (
    "En esta region no existe adaptador oficial.",
    "La firma de agencia no la tiene nadie.",
)
CONTROL_DENOM_NEGATIVO = (
    "Cero adaptadores oficiales sobre una poblacion de 46 repositorios.",
    "Ninguno de los 15 repositorios de la ola 1 tiene commits posteriores.",
    "0 de 46 repos llevan firma de agencia no europea.",
)


def _assert_denominador() -> list[str]:
    fallos = []
    for i, c in enumerate(CONTROL_DENOM_POSITIVO):
        if not _chequeo_denominador(c):
            fallos.append(f"DENOM POSITIVO {i} no disparo: {c!r}")
    for i, c in enumerate(CONTROL_DENOM_NEGATIVO):
        if _chequeo_denominador(c):
            fallos.append(f"DENOM NEGATIVO {i} disparo: {c!r}")
    return fallos



# --- NUEVO 10 (pasada 76): el índice global de intel/trends.md debe ser creciente ---
# Excepción CONOCIDA y declarada: la pasada 75 reinició la serie en 1..6 estando el
# máximo en 566. Se tolera ESE tramo concreto y sólo ése; cualquier reinicio nuevo falla.
EXCEPCION_75 = [0, 1, 2, 3, 4, 5, 6]


def _chequeo_indice_global() -> list[str]:
    f = RAIZ / "intel" / "trends.md"
    if not f.exists():
        return ["intel/trends.md ausente: no se puede comprobar el índice global"]
    nums = [int(m.group(1)) for m in
            re.finditer(r"^## (\d+)\.", f.read_text(encoding="utf-8", errors="replace"), re.M)]
    fallos: list[str] = []
    i = 0
    while i < len(nums):
        if nums[i:i + len(EXCEPCION_75)] == EXCEPCION_75:
            i += len(EXCEPCION_75)
            continue
        if i > 0 and nums[i] <= nums[i - 1] and nums[i - 1] not in (EXCEPCION_75[-1],):
            fallos.append(
                f"indice global NO creciente en intel/trends.md: {nums[i-1]} -> {nums[i]} "
                f"(reinicio nuevo; la unica excepcion tolerada es el tramo 0..6 de la pasada 75)"
            )
        i += 1
    return fallos


def _sobres_sellados() -> set[str]:
    """Rutas cuyo `sha256\u2081\u2082` está CITADO en el corpus y por tanto NO pueden
    modificarse sin romper un sello que esta misma puerta verifica."""
    corpus = "\n".join(
        md.read_text(encoding="utf-8", errors="replace")
        for md in sorted(RAIZ.rglob("*.md")) if ".git" not in md.parts
    )
    citados = set()
    for ruta, _h in re.findall(
        r"`?(compose/predictions_pasada\d+\.md)`?[^\n]{0,200}?`?sha256\u2081\u2082\s+([0-9a-f]{12})`?",
        corpus,
    ):
        citados.add(ruta)
    return citados


def _chequeo_honestidad_del_escaneo(archivos: int, filas_datos: int,
                                    sin_fm: list[str], sin_nl: list[str],
                                    sellados: set[str]) -> list[str]:
    """NUEVO 11. Cuenta lo que la puerta ya imprimía, y exige haber leído algo."""
    fallos: list[str] = []

    # (a) el medidor debe haber leído el corpus (deuda 7 de `retail` 60)
    if archivos <= 0:
        fallos.append("ESCANEO VACÍO: 0 ficheros leídos — un informe limpio sobre "
                      "corpus vacío es indistinguible en forma de uno correcto")
    if filas_datos <= 0:
        fallos.append(f"ESCANEO SIN FILAS: {filas_datos} filas de datos en "
                      f"{archivos} ficheros — el corpus de esta KB SIEMPRE tiene filas")

    # (b) frontmatter: se CUENTA, salvo sobre sellado, que se EXIME con su razón
    for ruta in sin_fm:
        if ruta in sellados:
            print(f"  EXENTO POR SELLO (no se puede tocar sin romper su sha256\u2081\u2082): {ruta}")
        else:
            fallos.append(f"SIN FRONTMATTER y SIN SELLO que lo exima: {ruta}")
    for ruta in sin_nl:
        fallos.append(f"SIN NEWLINE FINAL: {ruta}")
    return fallos



# --- NUEVO 12 (pasada 78): homógrafo de la lengua anfitriona -----------------
# Palabras función del español que son además siglas o términos ingleses
# plausibles en este dominio. `era` es el caso MEDIDO; el resto es la misma
# especie y se declara como previsible, no como medida.
HOMOGRAFOS = ["era", "ser", "son", "las", "vi", "sea", "dar", "van", "fue",
              "una", "mas", "con", "sin", "este", "esta", "como", "para"]

# Marcas que convierten la mención en DECLARACIÓN y por tanto la eximen.
MARCAS_BARRADO = ["BARRADO", "barrado", "contaminante", "homógrafo", "homografo",
                  "basura", "inservible", "NO ES", "no es la", "pretérito",
                  "preterito", "DESCARTADO", "descartado", "ruido"]

# Una cifra de cobertura apoyada en un término: `term` = 123  /  `term` 123 aciertos
_CIFRA_TRAS_TERMINO = r"`({t})`[^\n]{{0,40}}?(?<![0-9.,])(\d{{2,}})"


def _chequeo_homografo_anfitrion(texto: str, ruta: str) -> list[str]:
    """NUEVO 12. Una cifra apoyada en un homógrafo, SIN declararlo, es un defecto."""
    fallos: list[str] = []
    for linea in texto.splitlines():
        for h in HOMOGRAFOS:
            m = re.search(_CIFRA_TRAS_TERMINO.format(t=re.escape(h)), linea)
            if not m:
                continue
            if any(mb in linea for mb in MARCAS_BARRADO):
                continue          # declarado: es investigación, no dato falso
            fallos.append(
                f"{ruta}: CIFRA APOYADA EN HOMÓGRAFO ANFITRIÓN `{h}` = {m.group(2)} "
                f"SIN marca de barrado -> {linea.strip()[:110]}")
    return fallos


def _assert_homografo() -> list[str]:
    """Controles de NUEVO 12: POSITIVOS y NEGATIVOS, antes de escanear nada."""
    fallos = []
    # POSITIVO: debe disparar (cifra apoyada en `era`, sin declarar)
    pos = "cobertura del plano: `era` = 332 aciertos en la KB"
    if not _chequeo_homografo_anfitrion(pos, "ctrl"):
        fallos.append("NUEVO 12: el control POSITIVO no disparó")
    # NEGATIVO 1: la MISMA cifra, declarada -> NO debe disparar
    neg1 = "`era` = 332 aciertos y es BARRADO: es el pretérito de ser, no la agencia"
    if _chequeo_homografo_anfitrion(neg1, "ctrl"):
        fallos.append("NUEVO 12: el control NEGATIVO 1 (declarado) disparó")
    # NEGATIVO 2: prosa normal con la palabra, sin cifra -> NO debe disparar
    neg2 = "la licencia era permisiva y el repositorio tenia 1066 bytes"
    if _chequeo_homografo_anfitrion(neg2, "ctrl"):
        fallos.append("NUEVO 12: el control NEGATIVO 2 (prosa sin backticks) disparó")
    # NEGATIVO 3: un término legitimo con cifra -> NO debe disparar
    neg3 = "`atpco` = 30 repositorios en todo GitHub"
    if _chequeo_homografo_anfitrion(neg3, "ctrl"):
        fallos.append("NUEVO 12: el control NEGATIVO 3 (término legítimo) disparó")
    if fallos:
        return fallos
    print("controles NUEVO 12 OK: 1 positivo y 3 negativos "
          "(cifra declarada, prosa sin cifra, término legítimo)")
    return []


# --- NUEVO 13 (pasada 79): sonda de AUTOSIEMBRA ----------------------------
# Toda cifra de virginidad publicada (`termino` **N/M**) debe vivir en una
# seccion que nombre el ESTADO contra el que se midio.
_CIFRA_VIRGINIDAD = re.compile(
    r"`(?!\s)[^`\n]{2,40}(?<!\s)`\s*\*{0,2}(\d{1,4})/(\d{1,4})\*{0,2}")
# 🔴 DEFECTO PROPIO, MEDIDO EN LA PRIMERA EJECUCION DE ESTA COMPROBACION:
#    `N/M` en una KB de `travel` escrita en español colisiona con la NUMERACION
#    DE REGLAMENTOS EUROPEOS — `1107/2006`, `338/97`, `2024/1028`, `2015/2302`,
#    `576/2013`. La primera corrida devolvió 68 falsos positivos, TODOS de esa
#    forma. Misma familia que la obligación 30 (homógrafo de la lengua
#    anfitriona) pero sobre NUMEROS en vez de sobre palabras, y por eso ningún
#    instrumento anterior la cubría.
#    ⇒ la cifra sólo cuenta si la SECCION habla de VIRGINIDAD.
_MARCAS_VIRGINIDAD = ("virgen", "VIRGEN", "virginidad", "Virginidad",
                      "no virgen", "CENSADO", "censado", "cabeceras", "CABECERAS")
_ANCLAS_ESTADO = ("git show HEAD:", "git show HEAD", "contra `git show",
                  "ANTES de escribir", "antes de escribir nada",
                  "estado del repositorio", "pre-sello", "PRE-SELLO")


def _chequeo_autosiembra(texto: str, ruta: str) -> list[str]:
    """NUEVO 13. Una cifra de virginidad sin ancla de estado es un defecto."""
    fallos: list[str] = []
    # el ancla vale para toda la SECCION `^#{1,6} ` en la que aparece la cifra
    seccion: list[str] = []
    secciones: list[list[str]] = []
    for linea in texto.splitlines():
        if re.match(r"^#{1,6} ", linea):
            if seccion:
                secciones.append(seccion)
            seccion = [linea]
        else:
            seccion.append(linea)
    if seccion:
        secciones.append(seccion)
    for sec in secciones:
        bloque = "\n".join(sec)
        # el ANCLA DE ESTADO vale para toda la seccion
        if any(a in bloque for a in _ANCLAS_ESTADO):
            continue
        for linea in sec:
            m = _CIFRA_VIRGINIDAD.search(linea)
            if not m:
                continue
            # obligación 37 (nueva, y nace de 68 + 29 falsos positivos PROPIOS):
            # `N/M` sólo es una cifra de virginidad si la MISMA LINEA lo dice.
            # A ámbito de SECCION seguía cazando `(CE) 1107/2006` en secciones
            # que mencionan «censado» tres párrafos más abajo.
            if not any(mk in linea for mk in _MARCAS_VIRGINIDAD):
                continue
            # exime a las tablas de licencias, donde `N/M` no es virginidad
            if "sha256" in linea or "POR TITULO" in linea or "POR TÍTULO" in linea:
                continue
            fallos.append(
                f"{ruta}: CIFRA DE VIRGINIDAD {m.group(1)}/{m.group(2)} SIN ancla de "
                f"estado (`git show HEAD:`) -> {linea.strip()[:110]}")
    return fallos


def _assert_autosiembra() -> list[str]:
    """Controles de NUEVO 13: POSITIVOS y NEGATIVOS, antes de escanear nada."""
    fallos = []
    # POSITIVO: debe disparar (cifra de virginidad sin decir contra que se midio)
    pos = ("## Nominacion\n\nVirginidad: `data portability` **0/0**, `dma` **0/0**, "
           "los dos VIRGEN.")
    if not _chequeo_autosiembra(pos, "ctrl"):
        fallos.append("NUEVO 13: el control POSITIVO no disparo")
    # NEGATIVO 1: la MISMA cifra, con su ancla de estado -> NO debe disparar
    neg1 = ("## Nominacion\n\nMedido contra `git show HEAD:` antes de escribir nada: "
            "`data portability` **0/0** VIRGEN, `dma` **0/0** VIRGEN.")
    if _chequeo_autosiembra(neg1, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 1 (con ancla) disparo")
    # NEGATIVO 2: una tabla de licencias con `N/M` que NO es virginidad
    neg2 = ("## Licencias\n\n| repo | sha256 | pal |\n|---|---|---|\n"
            "| x | `abc` 1/2 | 165 |")
    if _chequeo_autosiembra(neg2, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 2 (tabla de licencias) disparo")
    # NEGATIVO 3: prosa con backticks y SIN cifra de virginidad
    neg3 = "## Prosa\n\nEl termino `atpco` aparece en la KB y no se reabre."
    if _chequeo_autosiembra(neg3, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 3 (sin cifra) disparo")
    # 🔴 NEGATIVO 4, Y ES EL DEFECTO PROPIO MEDIDO: numeracion de reglamento
    neg4 = ("## Plano del teleferico\n\nEl Reglamento `(CE) 1107/2006` obliga, y el "
            "Reglamento `(UE) 2016/424` lo completa.")
    if _chequeo_autosiembra(neg4, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 4 (numeracion de reglamento) disparo")
    # POSITIVO 2: cifra de virginidad declarada como tal, sin ancla -> debe disparar
    pos2 = "## Nominacion\n\n`qwac` **0/0** VIRGEN y `tpp` **0/0** VIRGEN."
    if not _chequeo_autosiembra(pos2, "ctrl"):
        fallos.append("NUEVO 13: el control POSITIVO 2 no disparo")
    # 🔴 NEGATIVO 5, EL SEGUNDO DEFECTO PROPIO: numeracion de reglamento en una
    #    seccion que SI menciona vocabulario de censo, en OTRA linea.
    neg5 = ("## Plano del teleferico\n\nEl Reglamento `(CE) 1107/2006` obliga.\n\n"
            "El termino `telecabina` esta CENSADO en esta KB y no se reabre.")
    if _chequeo_autosiembra(neg5, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 5 (reglamento + censo en otra linea) disparo")
    # 🔴 NEGATIVO 6, EL TERCER DEFECTO PROPIO: censo escrito como lista de
    #    terminos con valor UNICO, donde el regex emparejaba la backtick de
    #    CIERRE de un token con la de APERTURA del siguiente.
    neg6 = ("## Censo\n\nCenso de virginidad: `SES.HOSPEDAJES` 0, `933/2021` 0, "
            "`parte de viajeros` 0. Plano VIRGEN en seis terminos.")
    if _chequeo_autosiembra(neg6, "ctrl"):
        fallos.append("NUEVO 13: el control NEGATIVO 6 (backtick de cierre + apertura) disparo")
    if fallos:
        return fallos
    print("controles NUEVO 13 OK: 2 positivos y 6 negativos "
          "(con ancla de estado, tabla de licencias, prosa sin cifra, "
          "NUMERACION DE REGLAMENTO EUROPEO, reglamento + vocabulario de censo "
          "en LINEAS DISTINTAS, y BACKTICK DE CIERRE emparejada con la de APERTURA)")
    return []



def main() -> int:
    _assert_controles()
    _fallos_nuevos = (_assert_licencia() + _assert_denominador() + _assert_reenvio()
                      + _chequeo_indice_global())
    if _fallos_nuevos:
        print("CONTROLES NUEVOS (7 y 8) FALLIDOS:")
        for f in _fallos_nuevos:
            print("  -", f)
        sys.exit(2)
    print(
        f"controles nuevos OK: {len(CONTROL_LICENCIA)} de licencia por precedencia, "
        f"{len(CONTROL_DENOM_POSITIVO)} positivos y {len(CONTROL_DENOM_NEGATIVO)} "
        f"negativos de denominador"
    )
    if "--solo-controles" in sys.argv:
        return 0

    total_defectos = 0
    tablas = filas_datos = tablas_sin_datos = 0
    _archivos_escaneados = 0
    _sin_frontmatter: list[str] = []
    _sin_newline: list[str] = []
    for md in sorted(RAIZ.rglob("*.md")):
        if ".git" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8", errors="replace")
        d = escanear(texto)
        if any(d.values()):
            total_defectos += sum(len(v) for v in d.values())
            print(f"{md.relative_to(RAIZ)}: {d}")
        # frontmatter y newline final  (NUEVO 11: se RECOGEN para CONTARSE)
        _archivos_escaneados += 1
        if not texto.startswith("---\n"):
            _sin_frontmatter.append(str(md.relative_to(RAIZ)))
        if not texto.endswith("\n"):
            _sin_newline.append(str(md.relative_to(RAIZ)))

        # --- NUEVO 1: vocabulario CERRADO de `region` en el frontmatter ----
        m = re.search(r"^region:\s*(.+)$", texto.split("---")[1], re.M) \
            if texto.startswith("---\n") and texto.count("---") >= 2 else None
        if m and m.group(1).strip() not in REGIONES:
            total_defectos += 1
            print(f"{md.relative_to(RAIZ)}: REGION FUERA DEL VOCABULARIO: {m.group(1)!r}")

        # --- NUEVO 2: tablas sin ninguna fila de datos ---------------------
        t, fd, tsd = _estructura_tablas(texto)
        tablas += t
        filas_datos += fd
        tablas_sin_datos += tsd

    # --- NUEVO 3: el ancla de oportunidades existe EXACTAMENTE una vez ----
    mercado = RAIZ / "intel" / "market.md"
    if mercado.exists():
        lineas = mercado.read_text(encoding="utf-8").splitlines()
        exactas = sum(1 for l in lineas if l.rstrip() == ANCLA_OPORTUNIDADES)
        sueltas = sum(1 for l in lineas if ANCLA_OPORTUNIDADES in l)
        print(f"intel/market.md: ancla exacta x{exactas} (subcadena suelta x{sueltas})")
        if exactas != 1:
            total_defectos += 1
            print("intel/market.md: EL ANCLA NO APARECE EXACTAMENTE UNA VEZ")

    # --- NUEVO 4: cada bloque regional cuelga del ancla de oportunidades -----
    if mercado.exists():
        lineas = mercado.read_text(encoding="utf-8").splitlines()
        actual_h2 = None
        fuera = []
        dentro = 0
        for l in lineas:
            if l.startswith("## ") and not l.startswith("### "):
                actual_h2 = l.rstrip()
            elif l.startswith("### "):
                nombre = l[4:].strip()
                if any(nombre.startswith(r) for r in REGIONES if r != "Global"):
                    if actual_h2 == ANCLA_OPORTUNIDADES:
                        dentro += 1
                    else:
                        fuera.append((nombre, actual_h2))
        print(f"intel/market.md: bloques regionales DENTRO del ancla={dentro} FUERA={len(fuera)}")
        for nombre, h2 in fuera:
            total_defectos += 1
            print(f"intel/market.md: BLOQUE REGIONAL FUERA DEL ANCLA: {nombre!r} cuelga de {h2!r}")

    # --- NUEVO 12: homógrafo de la lengua anfitriona -----------------------
    _f12c = _assert_homografo()
    if _f12c:
        for f in _f12c:
            print("CONTROL FALLADO:", f)
        return 2
    _fallos_12: list[str] = []
    # 🔴 MISMO CONFLICTO DE INVARIANTES QUE RESOLVIO `NUEVO 11` EN LA 78, y aquí
    #    se cobra por segunda vez: el sobre de la 79 PUBLICA la tabla de
    #    homógrafos BARRADOS, y la marca de barrado vive en el PARRAFO y no en
    #    la MISMA LINEA que la cifra. El sobre lleva `sha256₁₂` citado y
    #    recomputable, así que AÑADIRLE la marca ROMPERIA EL SELLO. No se puede
    #    cumplir las dos reglas a la vez ⇒ se EXIME EXPLICITAMENTE AL SOBRE
    #    SELLADO, CON SU RAZON, y se exige la marca en todo lo demás.
    _exentos_12 = _sobres_sellados()
    for md in sorted(RAIZ.rglob("*.md")):
        if ".git" in md.parts:
            continue
        if str(md.relative_to(RAIZ)) in _exentos_12:
            print(f"  NUEVO 12 — EXENTO POR SELLO (la marca de barrado está en el "
                  f"párrafo, no en la línea; tocarlo rompe su sha256₁₂): "
                  f"{md.relative_to(RAIZ)}")
            continue
        _fallos_12 += _chequeo_homografo_anfitrion(
            md.read_text(encoding="utf-8", errors="replace"),
            str(md.relative_to(RAIZ)))
    print(f"NUEVO 12: cifras apoyadas en homógrafo anfitrión SIN declarar: {len(_fallos_12)}")
    for f in _fallos_12[:12]:
        print("  -", f)
    total_defectos += len(_fallos_12)

    # --- NUEVO 13: autosiembra de cifras de virginidad ---------------------
    _f13c = _assert_autosiembra()
    if _f13c:
        for f in _f13c:
            print("CONTROL FALLADO:", f)
        return 2
    _fallos_13: list[str] = []
    _exentos_13 = _sobres_sellados()
    for md in sorted(RAIZ.rglob("*.md")):
        if ".git" in md.parts:
            continue
        if str(md.relative_to(RAIZ)) in _exentos_13:
            print(f"  NUEVO 13 — EXENTO POR SELLO (declara su ancla de estado en "
                  f"OTRA sección y no se puede reorganizar sin romper su "
                  f"sha256₁₂): {md.relative_to(RAIZ)}")
            continue
        _fallos_13 += _chequeo_autosiembra(
            md.read_text(encoding="utf-8", errors="replace"),
            str(md.relative_to(RAIZ)))
    print(f"NUEVO 13: cifras de virginidad SIN ancla de estado: {len(_fallos_13)}")
    for f in _fallos_13[:12]:
        print("  -", f)
    total_defectos += len(_fallos_13)

    print(f"tablas={tablas} filas_de_datos={filas_datos} tablas_sin_datos={tablas_sin_datos}")
    if tablas_sin_datos:
        total_defectos += tablas_sin_datos

    # --- NUEVO 6: todo sello citado debe poder recomputarse ------------------
    sellos = re.findall(
        r"`?(compose/predictions_pasada\d+\.md)`?[^\n]{0,200}?`?sha256\u2081\u2082\s+([0-9a-f]{12})`?",
        "\n".join(
            md.read_text(encoding="utf-8", errors="replace")
            for md in sorted(RAIZ.rglob("*.md"))
            if ".git" not in md.parts
        ),
    )
    ok = malos = ausentes = 0
    for ruta, esperado in sellos:
        f = RAIZ / ruta
        if not f.exists():
            ausentes += 1
            continue
        real = hashlib.sha256(f.read_bytes()).hexdigest()[:12]
        if real == esperado:
            ok += 1
        else:
            malos += 1
            print(f"{ruta}: SELLO NO RECOMPUTABLE: citado {esperado}, real {real}")
    print(f"sellos citados: ok={ok} no_recomputables={malos} fichero_ausente={ausentes}")
    total_defectos += malos

    # --- NUEVO 11: contar lo impreso y asegurar que se leyó algo ------------
    _fallos_11 = _chequeo_honestidad_del_escaneo(
        _archivos_escaneados, filas_datos, _sin_frontmatter, _sin_newline,
        _sobres_sellados())
    print(f"NUEVO 11: {_archivos_escaneados} ficheros leídos, {filas_datos} filas de datos, "
          f"{len(_sin_frontmatter)} sin frontmatter ({len(_fallos_11)} no eximidos)")
    for f in _fallos_11:
        print("  -", f)
    total_defectos += len(_fallos_11)

    print(f"defectos reales en el corpus: {total_defectos}")
    return 1 if total_defectos else 0


if __name__ == "__main__":
    raise SystemExit(main())
