#!/usr/bin/env python3
r"""Sonda de virginidad — pasada 78 (travel).

Cumple TRES obligaciones heredadas a la vez y las nombra:

  * obligación 5  (`retail` 60): TODO sondeo de subcadena, ANCLADO A PALABRA.
    `travel` 77 añadió dos casos propios medidos DENTRO de esta KB
    (`spire ⊂ aspire`, `spire ⊂ inspired`).
  * obligación 25 (`travel` 77, NUEVA): el sobre de predicciones de la pasada EN
    CURSO contamina el sondeo del plano que nomina. Medido en la 77: `tetra`
    daba 8, SIETE eran su propio sobre. Aquí se resuelve por construcción: la
    sonda lee el estado `git show HEAD:<fichero>`, es decir el corpus ANTES de
    cualquier escritura de esta pasada, de modo que el sobre de la 78 no existe
    todavía para la sonda.
  * `62-L1` (`retail`, importada): una sonda de virginidad debe correr contra el
    ÍNDICE DE CABECERAS y no sólo contra el texto libre. Un censo deja su rastro
    más fuerte en una CABECERA. `retail` 62 descubrió el fallo al revés: un
    plano "virgen" llevaba DIECISIETE DÍAS como cabecera de pasada en dos
    ficheros.

  Y el corolario de `retail` 62 (`62-L2` del mismo linaje, aquí `62-L3`): la
  sonda se corre contra el repositorio TAL COMO ESTABA AL EMPEZAR, nunca contra
  el estado post-escritura. Por eso `git show HEAD:`, no el árbol de trabajo.

Salida: por término, (a) aciertos en texto libre, (b) aciertos en cabeceras
`^#{1,6} `, (c) en cuántos de los 8 ficheros de contenido aparece.
"""
from __future__ import annotations

import re
import subprocess
import sys

FICHEROS = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md",
    "intel/market.md", "intel/trends.md",
    "compose/patterns.md",
]

# Plano nominado por la 77: LA CUARTA CLAUSURA — EL CONTRATO.
TERMINOS = [
    # (T1) GDS / NDC
    "ndc", "new distribution capability", "gds", "amadeus", "sabre", "travelport",
    "offer and order", "onerecord", "one record", "resolution 787",
    # (T2) tarifa / ATPCO
    "atpco", "fare filing", "tariff", "tarifa", "filed fare", "sita",
    # (T3) GTFS
    "gtfs", "gtfs-rt", "gtfs realtime", "transitland", "onebusaway", "otp",
    "opentripplanner", "netex", "siri", "mobilitydata",
    # la clausura misma
    "content license", "distribution agreement", "terms of use", "licencia de contenido",
]

# Controles de anclaje a palabra: positivos y negativos, ASERTADOS antes de medir
# (la puerta de la 77 exige que el medidor asevere que leyó algo y que sus
#  controles pasen ANTES del escaneo real).
CONTROLES = [
    ("ndc", "el ndc de IATA", True),
    ("ndc", "landing", False),          # ndc ⊄ landing  (sin anclaje daría acierto)
    ("ndc", "ndc-ready", True),         # el guion ES frontera de palabra
    ("gds", "un gds clasico", True),
    ("gds", "widgdset", False),
    ("otp", "OTP server", True),
    ("otp", "photp", False),
    ("siri", "SIRI-SX", True),
    ("siri", "hosirian", False),
    ("tarifa", "la tarifa base", True),
    ("tarifa", "tarifario", False),     # tarifa ⊂ tarifario  — caso NUEVO de esta sonda
    ("sita", "SITA opera", True),
    ("sita", "visitante", False),       # sita ⊂ visitante — caso NUEVO, y en español
    ("fare filing", "fare filing", True),
    ("gtfs", "GTFS-RT", True),
]


def patron(t: str) -> re.Pattern[str]:
    # Frontera de palabra tolerante: el guion, el punto y los signos cuentan como
    # frontera; una letra/dígito/guion-bajo adyacente NO.
    return re.compile(r"(?<![0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ_])"
                      + re.escape(t).replace(r"\ ", r"[\s\-]+")
                      + r"(?![0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ_])", re.IGNORECASE)


def _assert_controles() -> None:
    fallos = []
    for termino, muestra, esperado in CONTROLES:
        real = bool(patron(termino).search(muestra))
        if real != esperado:
            fallos.append(f"{termino!r} en {muestra!r}: esperado {esperado}, real {real}")
    if fallos:
        for f in fallos:
            print("CONTROL FALLADO:", f)
        raise SystemExit(2)
    print(f"controles de anclaje a palabra: {len(CONTROLES)}/{len(CONTROLES)} OK "
          f"({sum(1 for c in CONTROLES if not c[2])} negativos)")


def main() -> int:
    _assert_controles()
    textos: dict[str, str] = {}
    for f in FICHEROS:
        r = subprocess.run(["git", "show", f"HEAD:{f}"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"{f}: NO EXISTE EN HEAD")
            continue
        textos[f] = r.stdout
    # obligación 23 (travel 77): el medidor ASEVERA que leyó algo.
    assert textos, "la sonda no leyó NINGÚN fichero: resultado inválido"
    total_bytes = sum(len(t.encode()) for t in textos.values())
    assert total_bytes > 100_000, f"corpus leído sospechosamente pequeño: {total_bytes} B"
    print(f"sonda contra HEAD: {len(textos)}/{len(FICHEROS)} ficheros, {total_bytes} B")

    cabeceras = {f: [l for l in t.splitlines() if re.match(r"^#{1,6} ", l)]
                 for f, t in textos.items()}
    n_cab = sum(len(v) for v in cabeceras.values())
    assert n_cab > 0, "el índice de cabeceras salió vacío: sonda inválida"
    print(f"índice de cabeceras: {n_cab} cabeceras `^#{{1,6}} `")
    print()
    print(f"{'termino':<28} {'texto':>7} {'CABECERAS':>10} {'ficheros':>9}   veredicto")
    print("-" * 78)
    for t in TERMINOS:
        p = patron(t)
        libre = sum(len(p.findall(x)) for x in textos.values())
        cab = sum(len(p.findall(l)) for ls in cabeceras.values() for l in ls)
        nf = sum(1 for x in textos.values() if p.search(x))
        if cab == 0 and libre == 0:
            v = "VIRGEN (0/0)"
        elif cab == 0 and libre <= 5:
            v = "casi virgen, SIN cabecera"
        elif cab == 0:
            v = "usado en prosa, SIN cabecera"
        else:
            v = "CENSADO — tiene CABECERA"
        print(f"{t:<28} {libre:>7} {cab:>10} {nf:>9}   {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
