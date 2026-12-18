#!/usr/bin/env python3
"""Lector de licencias POR BYTES — pasada 77 (travel).

Nace de una medicion de esta pasada: en esta sesion
  `gh api repos/{owner}/{repo}`            -> 403 (scope)
  `gh api repos/{owner}/{repo}/contents/*` -> 403 (scope)
  `raw.githubusercontent.com`              -> 200
  `search/repositories?q=repo:o/n`         -> OK, y trae `default_branch`
luego la lectura por bytes SI es posible: rama por `search`, bytes por `raw`.

Implementa `grant_clause_gate_v1` (deuda 2 de `retail` 60): se prueba la
CLAUSULA OPERATIVA DE CONCESION POR SU NOMBRE. El suelo de longitud de
`retail` 59 esta MUERTO: 805 B de apendice Apache lo superan sin conceder nada.

Estados devueltos:
  MIT / APACHE-2.0 / GPL-3.0 / GPL-2.0 / AGPL-3.0 / BSD / MPL-2.0  -> concede
  PUNTERO:<destino>   el fichero remite a otro fichero (4.o estado, pasada 74)
  SOLO-NOMBRE         nombra una licencia sin clausula operativa
  APENDICE-SIN-TERMINOS   encabezados Apache sin los Grant (6.o estado, retail 60)
  DESCONOCIDA
"""
import hashlib
import re
import subprocess
import sys
import time

CANDIDATOS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.txt",
              "LICENCE", "license", "license.md", "license.txt", "copying",
              "LICENSE-MIT", "LICENSE.APACHE2"]

GRANT = [
    ("MIT",        r"Permission is hereby granted, free of charge"),
    ("BSD",        r"Redistribution and use in source and binary forms"),
    ("MPL-2.0",    r"Mozilla Public License Version 2\.0"),
]


def familia(blob: str) -> str:
    """Clasifica por CLAUSULA OPERATIVA, nunca por el titulo.

    ORDEN CORREGIDO POR SUS PROPIOS CONTROLES: la clausula operativa se prueba
    PRIMERO. La version inicial probaba la heuristica de blob corto antes, y
    por eso clasificaba un MIT real de 95 B como SOLO-NOMBRE y una Apache
    completa corta como SOLO-NOMBRE. Los tres fallos los cazaron los controles
    ANTES de clasificar ningun dato: se registran en la pasada 77.
    """
    b = blob
    bl = b.lower()

    # ---- 1. CLAUSULA OPERATIVA POR SU NOMBRE (grant_clause_gate_v1) --------
    if "apache license" in bl:
        cop = "grant of copyright license" in bl
        pat = "grant of patent license" in bl
        red = "redistribution" in bl
        if cop and pat and red:
            return "APACHE-2.0"
        # 6.o estado (retail 60): encabezados Apache SIN los Grant
        return "APENDICE-SIN-TERMINOS"

    # 🔴 CORREGIDO POR CONTRASTE CON LA INSIGNIA: la GPL-3.0 NOMBRA a la AGPL en
    # su seccion 13 («Use with the GNU Affero General Public License»), luego
    # buscar «affero» EN TODO EL BLOB clasifica una GPL-3.0 autentica como AGPL.
    # Fallo real de esta pasada en `cropinghigh/sdrpp-tetra-demodulator`.
    # La AGPL solo se afirma si «affero» esta en el TITULO (primeros 300 B).
    titulo = bl[:300]
    if "affero general public license" in titulo and "you may convey" in bl:
        return "AGPL-3.0"
    if "gnu general public license" in bl:
        if "you may convey" in bl:
            return "GPL-3.0"
        if "you may copy and distribute verbatim copies" in bl:
            return "GPL-2.0"
        return "SOLO-NOMBRE"

    for nombre, patron in GRANT:
        if re.search(patron, b, re.I):
            return nombre

    # ---- 2. SIN clausula operativa: puntero o solo-nombre ------------------
    if len(b.encode()) < 400:
        # destino PREFERIDO: enlace markdown o lo que sigue a "see"/"ver"
        m = (re.search(r"\]\(([^)]+)\)", b)
             or re.search(r"\b(?:see|ver|en)\s+[`\[(]?([\w./-]*(?:COPYING|LICEN[CS]E|NOTICE)[\w.-]*)",
                          b, re.I)
             or re.search(r"\b(COPYING[\w.]*|NOTICE)\b", b))
        if m:
            destino = m.group(1).strip().split("/")[-1]
            return f"PUNTERO:{destino}"
        if re.search(r"^\s*(licen[cs]e:?\s*)?(mit|apache|bsd|gpl|agpl|mpl)\b", b.strip(), re.I):
            return "SOLO-NOMBRE"

    return "DESCONOCIDA"


def rama(repo: str) -> str | None:
    out = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q=repo:{repo}",
         "--jq", ".items[0].default_branch"],
        capture_output=True, text=True)
    r = out.stdout.strip()
    return r if r and r != "null" else None


def bytes_de(repo: str, br: str, nombre: str) -> bytes | None:
    url = f"https://raw.githubusercontent.com/{repo}/{br}/{nombre}"
    out = subprocess.run(["curl", "-sS", "-f", "-L", "--max-time", "25", url],
                         capture_output=True)
    return out.stdout if out.returncode == 0 and out.stdout else None


def main() -> int:
    repos = [l.strip() for l in sys.stdin if l.strip() and not l.startswith("#")]
    print(f"{'repo':42s} {'rama':8s} {'fichero':14s} {'bytes':>7s} {'sha12':13s} familia")
    for repo in repos:
        br = rama(repo)
        time.sleep(2.2)                      # rama ANTES de cualquier byte
        if not br:
            print(f"{repo:42s} {'-':8s} {'-':14s} {'-':>7s} {'-':13s} RAMA-NO-RESUELTA")
            continue
        hallado = False
        for nombre in CANDIDATOS:            # ambas cajas del nombre
            blob = bytes_de(repo, br, nombre)
            if blob:
                txt = blob.decode("utf-8", errors="replace")
                print(f"{repo:42s} {br:8s} {nombre:14s} {len(blob):7d} "
                      f"{hashlib.sha256(blob).hexdigest()[:12]:13s} {familia(txt)}")
                hallado = True
                break
        if not hallado:
            print(f"{repo:42s} {br:8s} {'(ninguno)':14s} {'-':>7s} {'-':13s} "
                  f"SIN-FICHERO-EN-{len(CANDIDATOS)}-RUTAS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
