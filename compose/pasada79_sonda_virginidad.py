#!/usr/bin/env python3
r"""Sonda de virginidad — pasada 79 (travel).

HEREDADA de `compose/pasada78_sonda_virginidad.py`. Mismo instrumento, plano
nuevo: **LA CLAUSURA CONTRACTUAL ABIERTA POR LEY** (DMA art. 6(9)–(10),
portabilidad de datos), con la celda de control de OTRA industria
(`open banking` / PSD2, ocho años antes).

Obligaciones que cumple y nombra:

  * obligación 5  (`retail` 60): todo sondeo de subcadena, ANCLADO A PALABRA.
  * obligación 30 (`travel` 78, NUEVA): el anclaje a palabra **NO salva de un
    homógrafo de la lengua anfitriona**. `era` = 332/18 en una KB en español.
    Esta sonda lleva la lista de palabras función como CONTROL NEGATIVO
    EXPLÍCITO y las imprime BARRADAS, no como cobertura.
  * obligación 31 (`travel` 78, NUEVA): un PREFIJO DE SIGLA contamina como un
    homónimo (`atpco` → `ATPCookie`). Por eso esta sonda mide `dma` sabiendo que
    es una sigla de tres letras y lo declara.
  * obligación 25 + `62-L3`: la sonda lee `git show HEAD:<f>`, es decir el corpus
    ANTERIOR a toda escritura de la pasada 79.

🔴 LO QUE ESTA SONDA BUSCA Y LA 78 NO PODÍA BUSCAR: la 78 midió estos mismos
   términos **antes de escribir su propia pasada**, y acto seguido PUBLICÓ un
   hallazgo EMEA sobre el DMA. Si ahora salen con cabecera, el culpable es la
   pasada que los nominó — la especie «AUTOSIEMBRA POR LA PASADA NOMINANTE» que
   `retail` 62 bautizó (`62-L3`). Se mide y se declara, gane quien gane.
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

TERMINOS = [
    # (A) la clausura abierta por ley
    "data portability", "portabilidad de datos", "dma", "digital markets act",
    "data act", "article 6(9)", "mandated access", "acceso obligatorio",
    "right to port", "guardian de acceso", "gatekeeper",
    # (B) la celda de control de otra industria
    "open banking", "psd2", "psd3", "berlin group", "ais", "aisp",
    "screen scraping", "strong customer authentication",
    # (C) el artefacto declarado
    "data portability api", "booking holdings", "booking.com", "expedia",
    # (D) contaminantes PRE-DECLARADOS por el sobre de la 78
    "interoperabilidad", "api obligatoria",
    # (E) homógrafos del español — obligación 30, se imprimen BARRADOS
    "era", "son", "las", "fue", "una", "dar",
]

# Términos de (E): se miden pero NO cuentan como cobertura. Obligación 30.
BARRADOS = {"era", "son", "las", "fue", "una", "dar"}

CONTROLES = [
    ("dma", "el DMA obliga", True),
    ("dma", "dmarc", False),             # dma ⊂ dmarc — prefijo de sigla, obligación 31
    ("dma", "AirDMA", False),            # sufijo
    ("ais", "AIS satelital", True),
    ("ais", "aislamiento", False),       # ais ⊂ aislamiento — NUEVO, y en español
    ("ais", "paisaje", False),           # ais ⊂ paisaje — NUEVO, y en español
    ("psd2", "PSD2 obliga", True),
    ("psd2", "psd2-compliant", True),    # el guion ES frontera
    ("open banking", "open banking", True),
    ("open banking", "openbanking", False),
    ("data portability", "data-portability", True),
    ("era", "era una afirmacion", True), # homógrafo: el control CONFIRMA que acierta
    ("gatekeeper", "gatekeeper", True),
    ("gatekeeper", "gatekeepers", False),
    ("booking.com", "booking.com", True),
    ("las", "las dos regiones", True),   # homógrafo
    ("las", "atlas", False),             # las ⊂ atlas
]


def patron(t: str) -> re.Pattern[str]:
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
    neg = sum(1 for c in CONTROLES if not c[2])
    print(f"controles de anclaje a palabra: {len(CONTROLES)}/{len(CONTROLES)} OK ({neg} negativos)")


def main() -> int:
    _assert_controles()
    textos: dict[str, str] = {}
    for f in FICHEROS:
        r = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"{f}: NO EXISTE EN HEAD")
            continue
        textos[f] = r.stdout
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
    print(f"{'termino':<30} {'texto':>7} {'CABECERAS':>10} {'ficheros':>9}   veredicto")
    print("-" * 82)
    for t in TERMINOS:
        p = patron(t)
        libre = sum(len(p.findall(x)) for x in textos.values())
        cab = sum(len(p.findall(l)) for ls in cabeceras.values() for l in ls)
        nf = sum(1 for x in textos.values() if p.search(x))
        if t in BARRADOS:
            v = "🚫 BARRADO (homógrafo del español, obligación 30)"
        elif cab == 0 and libre == 0:
            v = "VIRGEN (0/0)"
        elif cab == 0 and libre <= 5:
            v = "casi virgen, SIN cabecera"
        elif cab == 0:
            v = "usado en prosa, SIN cabecera"
        else:
            v = "CENSADO — tiene CABECERA"
        print(f"{t:<30} {libre:>7} {cab:>10} {nf:>9}   {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
