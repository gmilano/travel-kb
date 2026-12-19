#!/usr/bin/env python3
r"""Lector de licencias POR LÍNEA DE TÍTULO — pasada 79 (travel).

HEREDADO BYTE A BYTE de `compose/pasada78_licencia_por_titulo.py` y EXTENDIDO en
DOS puntos, los dos nacidos de obligaciones de la 78 y NO de un catálogo:

  * **obligación 28** («un 404 en N nombres de fichero NO es inexistencia»): el
    lector ya no se limita a los 6 nombres de la 78. Sondea 12 nombres y, cuando
    los 12 fallan, **sondea ARTEFACTOS DE CONSTRUCCIÓN** (`package.json`,
    `Cargo.toml`, `go.mod`, `pom.xml`, `pyproject.toml`, `README.md`) para
    separar **«sin fichero de licencia»** de **«rama o repo inalcanzable»**. La
    78 avisó de que, sin esto, se publica una MUERTE FALSA.
  * **obligación 27** («familia y versión viven en LÍNEAS DISTINTAS»): se añade
    `CC-BY-SA` y `CC-BY` a la tabla de títulos, porque el repo con MÁS estrellas
    de todo el plano de esta pasada (`getmanfred/linkedin-api-lambda`, 29★) lleva
    **CC-BY-SA-4.0**, que es una licencia de OBRA, no de software, y el lector de
    la 78 la habría devuelto como `SIN LÍNEA DE TÍTULO`.

--- cabecera heredada de la pasada 78 -------------------------------------
Lector de licencias POR LÍNEA DE TÍTULO — pasada 78 (travel).

NACE DE LA OBLIGACIÓN 1, que es el hallazgo de método de la 77:

    «LA LÍNEA DE TÍTULO DECIDE LA FAMILIA DE LICENCIA; EL BLOB ENTERO NO.»

La 77 midió que "leer el blob, no la insignia" produjo TRES licencias mal leídas
en una sola pasada **y la insignia acertó las tres**. Causa localizada leyendo el
byte divergente: **el articulado de una licencia NOMBRA A SUS HERMANAS** — la
GPL-3.0 nombra a la AGPL en su §13 y la GPL-2.0 recomienda la Library GPL en su
párrafo de cierre. Todo sondeo de subcadena sobre el blob entero está, por tanto,
contaminado por el propio articulado de la licencia que intenta clasificar.

Este lector hace las DOS lecturas a propósito y publica su DIVERGENCIA:

  * `por_titulo`  — la LÍNEA DE TÍTULO (primera línea no vacía con nombre de
                    licencia). Es la que vale.
  * `por_blob`    — subcadena sobre el fichero entero. Es la que falla.

y el `0BSD` se incorpora porque este plano lo necesita (`Query-farm/vgi-flightview`).

Obligación 22 (`travel` 77): NINGÚN PAR (longitud, hash) IDENTIFICA UNA LICENCIA.
Se publica el ancla CON su regla, nunca como propiedad de la licencia: dos MIT de
**1.072 B exactos** difieren, y tres GPL-3.0 difieren en la letra `s` de https y en
20 espacios de centrado. Aquí se imprime (bytes, sha256₁₂, palabras_normalizadas)
como TRES observables independientes y se dice cuál viaja.

Obligación 23 (`travel` 77): el medidor ASEVERA QUE LEYÓ ALGO y CUENTA todo lo que
imprime.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys

# --- clasificación por LÍNEA DE TÍTULO -------------------------------------
# Orden: de más específico a menos. La AGPL antes que la GPL, la LGPL antes que
# la GPL, porque sus nombres se contienen.
TITULOS = [
    ("AGPL-3.0", r"GNU AFFERO GENERAL PUBLIC LICENSE"),
    ("LGPL-3.0", r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("LGPL-2.1", r"GNU LIBRARY GENERAL PUBLIC LICENSE"),
    ("GPL",      r"GNU GENERAL PUBLIC LICENSE"),  # cubierto por VERSIONADAS
    ("Apache-2.0", r"Apache License"),
    ("MPL-2.0",  r"Mozilla Public License"),
    # 🔴 TERCER DEFECTO PROPIO DE ESTA PASADA: la OSL no estaba en la tabla, así
    #    que `Qloapps/QloApps` (14.655★) salía «SIN LÍNEA DE TÍTULO» cuando su
    #    línea 2 dice literalmente `Open Software License ("OSL") v. 3.0`.
    #    La insignia (OSL-3.0) ACERTÓ. Tercera vez en una pasada que la insignia
    #    gana al lector ⇒ la obligación 2 se confirma tres veces.
    ("OSL-3.0",  r"Open Software License"),
    ("AFL-3.0",  r"Academic Free License"),
    ("0BSD",     r"\bZero[- ]Clause BSD\b|\bBSD Zero Clause\b|^ISC License$"),
    ("BSD",      r"\bBSD\b.{0,24}License|License.{0,24}\bBSD\b"),
    ("CC-BY-SA-4.0", r"Creative Commons Attribution[- ]ShareAlike"),
    ("CC-BY-4.0", r"Creative Commons Attribution 4\.0"),
    ("CC0-1.0",  r"Creative Commons (Legal Code|Zero)|CC0 1\.0"),
    ("MIT",      r"\bMIT License\b"),
    ("Unlicense", r"\bThe Unlicense\b|^This is free and unencumbered"),
    ("ISC",      r"\bISC License\b"),
]

# Controles: positivos Y negativos, asertados ANTES de leer nada de la red.
# Los negativos son EXACTAMENTE el defecto de la 77: el cuerpo nombra a la hermana.
CONTROLES = [
    # (blob, familia esperada POR TÍTULO, nota)
    ("MIT License\n\nCopyright (c) 2020 X\n\nPermission is hereby granted",
     "MIT", "título limpio"),
    ("GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n ... "
     "the GNU Affero General Public License ... section 13",
     "GPL-3.0", "🔴 el cuerpo NOMBRA a la AGPL: por_blob diría AGPL, por_titulo dice GPL"),
    ("GNU GENERAL PUBLIC LICENSE\nVersion 2, June 1991\n ... we recommend "
     "the GNU Library General Public License instead",
     "GPL-2.0", "🔴 el cuerpo RECOMIENDA la Library GPL: por_blob diría LGPL-2.1"),
    ("GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3\n ... GNU General Public License",
     "AGPL-3.0", "el cuerpo nombra a la GPL; el título manda"),
    ("Zero-Clause BSD\n\nPermission to use, copy, modify",
     "0BSD", "0BSD incorporada por este plano"),
    ("Apache License\nVersion 2.0, January 2004", "Apache-2.0", "título limpio"),
    # 🔴 EL CASO REAL MEDIDO EN ESTA PASADA, convertido en control permanente:
    ("GNU LESSER GENERAL PUBLIC LICENSE\n       Version 2.1, February 1999\n"
     " ... GNU General Public License ... GNU General Public License",
     "LGPL-2.1", "🔴 vmavromatis/hotel-api-sdk-python: la VERSIÓN está en la "
                 "línea 2 y el cuerpo nombra a la GPL 4 veces"),
    ("GNU LESSER GENERAL PUBLIC LICENSE\n   Version 3, 29 June 2007",
     "LGPL-3.0", "control de contraste: misma familia, OTRA versión"),
    # 🔴 NUEVO DE LA 79: el repo más estrellado del plano NO lleva licencia de
    #    software. El lector de la 78 devolvía "SIN LÍNEA DE TÍTULO".
    ("Attribution-ShareAlike 4.0 International\n\nCreative Commons Attribution-ShareAlike"
     " 4.0 International Public License",
     "CC-BY-SA-4.0", "🔴 licencia de OBRA, no de software: getmanfred/linkedin-api-lambda"),
    ("Creative Commons Legal Code\n\nCC0 1.0 Universal",
     "CC0-1.0", "control de contraste: otra CC, y es renuncia"),
]


# --- NUEVO DE LA 78, y nace de un error PROPIO medido en esta misma pasada ----
# La obligación 1 heredada dice «la LÍNEA DE TÍTULO decide la FAMILIA». Es cierta
# y es INCOMPLETA: la línea de título NO decide la VERSIÓN. Medido en
# `vmavromatis/hotel-api-sdk-python`, cuyo fichero empieza así:
#     1: GNU LESSER GENERAL PUBLIC LICENSE
#     2:                        Version 2.1, February 1999
# Este lector publicaba `LGPL-3.0` y la INSIGNIA de GitHub decía `LGPL-2.1`.
# 🔴 LA INSIGNIA ACERTÓ Y EL LECTOR FALLÓ — exactamente la obligación 2: un
#    desacuerdo insignia/blob LOCALIZA el error y NO lo atribuye, y no se presume
#    a favor del blob. Leída la línea 2, la insignia tenía razón.
# ⇒ LA FAMILIA ESTÁ EN LA LÍNEA DE TÍTULO; LA VERSIÓN ESTÁ EN LA LÍNEA SIGUIENTE.
#   Son DOS LÍNEAS DISTINTAS y confundirlas no es cosmético: LGPL-2.1 y LGPL-3.0
#   difieren en patentes y en tivoización.
VERSIONADAS = {"GNU LESSER GENERAL PUBLIC LICENSE": "LGPL",
               "GNU GENERAL PUBLIC LICENSE": "GPL",
               "GNU AFFERO GENERAL PUBLIC LICENSE": "AGPL"}


def _version_cercana(lineas: list[str], i: int) -> str | None:
    """Busca `Version N[.N]` en la propia línea de título y en las 2 siguientes."""
    for l in lineas[i:i + 3]:
        m = re.search(r"\bVersion\s+(\d+(?:\.\d+)?)", l, re.IGNORECASE)
        if m:
            return m.group(1)
    return None


def familia_por_titulo(blob: str) -> str:
    """La LÍNEA DE TÍTULO decide la FAMILIA; la línea de VERSIÓN, la versión."""
    lineas = [l.strip() for l in blob.splitlines() if l.strip()]
    for i, linea in enumerate(lineas[:4]):   # el título vive arriba, no en el §13
        # primero: las familias GNU, donde la versión va en OTRA línea
        for clave, fam in VERSIONADAS.items():
            if re.search(clave, linea, re.IGNORECASE):
                v = _version_cercana(lineas, i)
                if v is None:
                    return f"{fam}-SIN VERSIÓN"
                # 🔧 SEGUNDO DEFECTO PROPIO: `AGPL-3` frente a `AGPL-3.0` fabricaba
                #    una DIVERGENCIA COSMÉTICA que no es un desacuerdo real. Se
                #    normaliza a X.Y para no inflar el recuento con ruido propio.
                v = v if "." in v else f"{v}.0"
                return f"{fam}-{v}"
        for nombre, pat in TITULOS:
            if re.search(pat, linea, re.IGNORECASE | re.MULTILINE):
                return nombre
    # 🔧 `travel` 77, séptimo estado: una licencia puede no tener LÍNEA DE TÍTULO
    #    (`Sylius` en retail 62 y un caso propio de la 77). Se dice, no se adivina.
    return "SIN LÍNEA DE TÍTULO"


def familia_por_blob(blob: str) -> str:
    """La lectura MALA, calculada a propósito para publicar la divergencia."""
    for nombre, pat in TITULOS:
        if re.search(pat, blob, re.IGNORECASE | re.MULTILINE):
            return nombre
    return "DESCONOCIDA"


def normalizar(blob: str) -> str:
    """Normalizador de palabras: el observable que SÍ viaja entre ficheros."""
    s = re.sub(r"Copyright\s*\(c\)[^\n]*\d{4}[^\n]*", " COPYR ", blob, flags=re.I)
    s = re.sub(r"Copyright\s*\(c\)[^\n]*", " COPYR ", s, flags=re.I)   # sin año
    return " ".join(s.split())


def _assert_controles() -> None:
    fallos, divergencias = [], 0
    for blob, esperado, nota in CONTROLES:
        t, b = familia_por_titulo(blob), familia_por_blob(blob)
        if t != esperado:
            fallos.append(f"{nota}: por_titulo={t}, esperado={esperado}")
        if t != b:
            divergencias += 1
    if fallos:
        for f in fallos:
            print("CONTROL FALLADO:", f)
        raise SystemExit(2)
    print(f"controles de LÍNEA DE TÍTULO: {len(CONTROLES)}/{len(CONTROLES)} OK, "
          f"{divergencias} con DIVERGENCIA título/blob demostrada "
          f"(= el defecto de la 77, reproducido en banco de pruebas)")


NOMBRES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "COPYING", "COPYING.txt", "LICENSE-MIT",
           "LICENSE-APACHE", "LICENSE.rst", "license.txt"]

# obligación 28 (`travel` 78): un 404 en N nombres de fichero NO es inexistencia.
# Si los 12 nombres fallan, se sondea si la RAMA existe, con artefactos de
# construcción. Separa «sin licencia» de «rama/repo inalcanzable».
ARTEFACTOS = ["package.json", "Cargo.toml", "go.mod", "pom.xml",
              "pyproject.toml", "README.md", "requirements.txt", "index.js"]


def leer(slug: str, rama: str) -> tuple[str, str] | None:
    for n in NOMBRES:
        url = f"https://raw.githubusercontent.com/{slug}/{rama}/{n}"
        r = subprocess.run(["curl", "-sS", "--max-time", "25", url],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout and "404" not in r.stdout[:40]:
            return n, r.stdout
    return None


def rama_viva(slug: str, rama: str) -> str | None:
    """obligación 28: ¿la rama existe? Devuelve el artefacto que lo prueba."""
    for a in ARTEFACTOS:
        url = f"https://raw.githubusercontent.com/{slug}/{rama}/{a}"
        r = subprocess.run(["curl", "-sS", "--max-time", "20", url],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout and "404" not in r.stdout[:40]:
            return a
    return None


def main(argv: list[str]) -> int:
    _assert_controles()
    if len(argv) < 2:
        print("uso: pasada78_licencia_por_titulo.py <slug:rama> ...")
        return 2
    leidos = con_fichero = divergentes = 0
    sin_licencia_rama_viva = inalcanzables = 0
    print()
    print(f"{'repo':<44} {'rama':<8} {'fich':<12} {'bytes':>6} {'sha256_12':<13} "
          f"{'pal':>4} {'POR TITULO':<20} {'por_blob':<12}")
    print("-" * 132)
    for arg in argv[1:]:
        slug, _, rama = arg.partition(":")
        leidos += 1
        res = leer(slug, rama or "main")
        if res is None:
            # obligación 28: distinguir «sin licencia» de «rama inalcanzable»
            art = rama_viva(slug, rama or "main")
            if art:
                sin_licencia_rama_viva += 1
                print(f"{slug:<44} {rama:<8} — SIN FICHERO DE LICENCIA "
                      f"(rama VIVA, probada por `{art}`)")
            else:
                inalcanzables += 1
                print(f"{slug:<44} {rama:<8} — 🔴 RAMA INALCANZABLE: "
                      f"12 nombres y {len(ARTEFACTOS)} artefactos en 404. "
                      f"NO se publica como «sin licencia»")
            continue
        con_fichero += 1
        nombre, blob = res
        t, b = familia_por_titulo(blob), familia_por_blob(blob)
        if t != b:
            divergentes += 1
        norm = normalizar(blob)
        print(f"{slug:<44} {rama:<8} {nombre:<12} {len(blob.encode()):>6} "
              f"{hashlib.sha256(blob.encode()).hexdigest()[:12]:<13} "
              f"{len(norm.split()):>4} {t:<20} {b:<12}"
              + ("   🔴 DIVERGEN" if t != b else ""))
    # obligación 23: aseverar que se leyó algo y contar lo impreso
    assert leidos > 0, "el lector no intentó NINGÚN repo: resultado inválido"
    print()
    print(f"intentados={leidos} con_fichero={con_fichero} "
          f"sin_fichero={leidos - con_fichero} divergencia_titulo_blob={divergentes}")
    print(f"obligación 28 — sin_licencia_rama_VIVA={sin_licencia_rama_viva} "
          f"rama_INALCANZABLE={inalcanzables} "
          f"(estos {inalcanzables} NO son «sin licencia»)")
    assert sin_licencia_rama_viva + inalcanzables == leidos - con_fichero, \
        "el desglose de la obligación 28 no cuadra con el total"
    if con_fichero == 0:
        print("🔴 NINGÚN fichero leído: la medida NO es publicable")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
