#!/usr/bin/env python3
"""Puerta de calidad — pasada 71 (travel).

HEREDADA de `compose/pasada70_puerta.py` y EXTENDIDA: la lección de retail es que
una prescripción escrita en prosa no es un instrumento, así que la pasada 71 no
reescribe la puerta, la hereda como PROGRAMA y le añade tres comprobaciones que
la 70 hacía A MANO (vocabulario cerrado de `region`, ancla única de
`## Opportunities by region`, y tablas sin fila de datos).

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


def main() -> int:
    _assert_controles()
    if "--solo-controles" in sys.argv:
        return 0

    total_defectos = 0
    tablas = filas_datos = tablas_sin_datos = 0
    for md in sorted(RAIZ.rglob("*.md")):
        if ".git" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8", errors="replace")
        d = escanear(texto)
        if any(d.values()):
            total_defectos += sum(len(v) for v in d.values())
            print(f"{md.relative_to(RAIZ)}: {d}")
        # frontmatter y newline final
        if not texto.startswith("---\n"):
            print(f"{md.relative_to(RAIZ)}: SIN FRONTMATTER")
        if not texto.endswith("\n"):
            print(f"{md.relative_to(RAIZ)}: SIN NEWLINE FINAL")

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

    print(f"tablas={tablas} filas_de_datos={filas_datos} tablas_sin_datos={tablas_sin_datos}")
    if tablas_sin_datos:
        total_defectos += tablas_sin_datos

    print(f"defectos reales en el corpus: {total_defectos}")
    return 1 if total_defectos else 0


if __name__ == "__main__":
    raise SystemExit(main())
