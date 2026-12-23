#!/usr/bin/env python3
r"""Sonda de virginidad — pasada 81 (travel).

HEREDADA de `compose/pasada79_sonda_virginidad.py` (mismo núcleo: `patron()`,
`_assert_controles()`, lectura por `git show HEAD:`). Plano nuevo, nominado por
la pasada 80: **LA CELDA QUE FALTA — POBLACIÓN OBLIGADA GRANDE Y ALTA CERRADA.**
Sujeto: el **régimen de *relying party* / parte usuaria de la EUDI Wallet**
(registro nacional + certificado de acceso), que arranca el **2026-12-24**.

Obligaciones que cumple y nombra:

  * obligación 5  (`retail` 60): todo sondeo de subcadena, ANCLADO A PALABRA.
  * obligación 30 (`travel` 78): el anclaje a palabra NO salva del homógrafo de
    la lengua anfitriona. Lista BARRADA explícita, impresa como control, no
    como cobertura.
  * obligación 25 + `62-L3`: lee `git show HEAD:<f>`, el corpus ANTERIOR a toda
    escritura de la pasada 81.
  * 🔴 **OBLIGACIÓN NUEVA QUE ESTA SONDA ESTRENA (`80-L5`, §597 de la 80): una
    nominación debe probar su término cabecera CONTRA LOS DOS SENTIDOS, no sólo
    contra cero.** `relying party` es, antes que nada, el vocabulario de
    OIDC/SAML — y esta KB lleva 80 pasadas de identidad del viajero. Por eso el
    bloque (B) mide el SENTIDO GENÉRICO como celda de control y no como ruido.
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
    # (A) el plano nominado — el régimen de parte usuaria
    "relying party", "relying parties", "parte usuaria", "partes usuarias",
    "wrpac", "relying party registration", "registration certificate",
    "access certificate", "certificado de acceso", "rp registrar",
    "intention to rely", "registro de partes usuarias",
    # (B) EL OTRO SENTIDO — celda de control de `80-L5`, NO ruido
    "openid connect", "oidc", "saml", "service provider", "verifier",
    "openid4vp", "verifiable presentation",
    # (C) el sujeto regulatorio ya censado por la 80 (se espera NO virgen)
    "eudi wallet", "eidas", "pid provider",
    # (D) homógrafos del español — obligación 30, se imprimen BARRADOS
    "era", "son", "las", "parte", "una",
    # (E) controles inventados negativos
    "parte usuaria pangolina", "wrpac obsidiana narval", "registrador quijote zebra",
]

BARRADOS = {"era", "son", "las", "parte", "una"}
INVENTADOS = {"parte usuaria pangolina", "wrpac obsidiana narval",
              "registrador quijote zebra"}

CONTROLES = [
    ("relying party", "the relying party must", True),
    ("relying party", "relying parties", False),      # plural: término propio
    ("relying party", "relying-party", True),         # el guion ES frontera
    ("oidc", "OIDC flow", True),
    ("oidc", "oidc4vci", False),                      # prefijo de sigla, obligación 31
    ("saml", "SAML 2.0", True),
    ("saml", "samlify", False),
    ("verifier", "verifier endpoint", True),
    ("verifier", "verifiers", False),
    ("parte", "la parte usuaria", True),              # homógrafo del español
    ("parte", "aparte", False),                       # parte ⊂ aparte
    ("parte", "reparte", False),                      # parte ⊂ reparte
    ("wrpac", "WRPAC", True),
    ("wrpac", "wrpacs", False),
    ("eidas", "eIDAS 2", True),
    ("access certificate", "access-certificate", True),
    ("las", "las dos regiones", True),
    ("las", "atlas", False),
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
    print("-" * 86)
    for t in TERMINOS:
        p = patron(t)
        libre = sum(len(p.findall(x)) for x in textos.values())
        cab = sum(len(p.findall(l)) for ls in cabeceras.values() for l in ls)
        nf = sum(1 for x in textos.values() if p.search(x))
        if t in INVENTADOS:
            v = "control inventado: DEBE ser 0" + ("  ✅" if libre == 0 else "  🔴 FALLO")
        elif t in BARRADOS:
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
