#!/usr/bin/env python3
"""Puerta de calidad — pasada 70 (travel).

La obligación 4 de la pasada 69 exige que la puerta vaya COMO CÓDIGO y que los
controles se aserten ANTES de escanear el corpus. Este fichero es esa puerta.

No ejecuta código de terceros: sólo lee bytes.

    python3 compose/pasada70_puerta.py            # escanea el repositorio entero
    python3 compose/pasada70_puerta.py --solo-controles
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
    # fichero del emisor                      (bytes,  sha256 de 12)
    "flightaware/dump1090:README-json.md": (13303, "257bd2cc2720"),
    "flightaware/dump1090:net_io.c": (103581, "e8146ab62cfb"),
    "wiedehopf/readsb:README-json.md": (22058, "abb581d94e5c"),
    "wiedehopf/readsb:COPYING": (35149, "3972dc9744f6"),
    "Mictronics/readsb-protobuf:COPYING": (35149, "3972dc9744f6"),
    "wiedehopf/tar1090:LICENSE": (18339, "ac886256dc15"),
    "Jxck-S/plane-notify:LICENSE": (12453, "db739d1897f0"),
    "LetsFG/LetsFG:LICENSE": (2173, "529dd5bf343f"),
}

CONTROL_POSITIVO = [
    "| 1 | nombre | repo | licencia |",            # cabecera como DATO (fila 2+)
    "|  |  |  |",                                   # fila vacía
    "| agente | TBD | MIT |",                       # placeholder de vocabulario
    "| x | tu repo aquí | MIT |",
    "| y | lorem ipsum | MIT |",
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
        f"{len(POSITIVOS_BYTES)} anclas de bytes de terceros declaradas"
    )


def main() -> int:
    _assert_controles()
    if "--solo-controles" in sys.argv:
        return 0

    total_defectos = 0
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

    print(f"defectos reales en el corpus: {total_defectos}")
    return 1 if total_defectos else 0


if __name__ == "__main__":
    raise SystemExit(main())
