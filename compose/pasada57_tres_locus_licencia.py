#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pasada 57 — LECTOR DE LICENCIA EN TRES LOCUS, con sus controles asertados ANTES del corpus.

Nace de un defecto propio de la pasada 57: la v1 del lector buscaba el fichero de licencia con un
patron SENSIBLE A MAYUSCULAS y reporto NONE-IN-TREE sobre openAIP/openaip-openair-parser, que tiene
`license.txt` de 1.047 B. Un fallo de sonda publicado como hallazgo de dato.

La leccion de `retail` 54, honrada aqui: una prescripcion en prosa NO es un instrumento. Esto es el
instrumento.

Los tres locus de una licencia, medidos en la pasada 57 y DISCREPANTES entre si:
  1. BADGE     -> lo que informa la API de GitHub (`license.spdx_id`).
  2. FICHERO   -> el blob en el arbol (LICENSE / LICENCE / COPYING / license.txt / ...).
  3. MANIFIESTO-> el campo `license` de package.json / gemspec / setup.py / pyproject / Cargo.toml.

Casos reales que obligan a leer los tres:
  - amitlzkpa/eaip-parser        : FICHERO=MIT (1.069 B) vs MANIFIESTO=ISC   -> contradiccion directa
  - Knudian/OpenAIP2GeoJSON      : FICHERO=ausente (21 rutas) vs MANIFIESTO=MIT
  - openAIP/oaip-perl-...        : FICHERO presente de 678 B que es una REFERENCIA, no el texto

Uso:
    python3 -I pasada57_tres_locus_licencia.py --selftest
    python3 -I pasada57_tres_locus_licencia.py <fichero-de-salida-de-ls-tree>
No ejecuta nada de terceros: solo lee nombres de ruta y bytes.
"""
import hashlib
import re
import sys

# --- (a) nombre de fichero de licencia: basename, SIN distinguir mayusculas -------------------
LICENCE_FILE_RE = re.compile(r"^(licen[sc]e|copying)(\.(md|txt|rst))?$", re.IGNORECASE)

# --- (c) campo de licencia en manifiesto -------------------------------------------------------
MANIFEST_RE = re.compile(
    r"^(package\.json|setup\.py|pyproject\.toml|cargo\.toml|composer\.json|.+\.gemspec)$",
    re.IGNORECASE,
)
MANIFEST_FIELD_RE = re.compile(r"""licen[sc]e["']?\s*[:=]\s*["']([^"']+)["']""", re.IGNORECASE)

# Un fichero de licencia por debajo de este tamano casi nunca es el texto de la licencia:
# es una REFERENCIA. Medido: 225 B (pasada 56, CC BY-NC-SA) y 678 B (pasada 57, GPL).
# No es un veredicto, es una BANDERA para leerlo a mano.
REFERENCE_SIZE_CEILING = 900


def is_licence_file(path: str) -> bool:
    """True si el BASENAME de la ruta es un nombre de fichero de licencia."""
    return bool(LICENCE_FILE_RE.match(path.rsplit("/", 1)[-1]))


def is_manifest(path: str) -> bool:
    return bool(MANIFEST_RE.match(path.rsplit("/", 1)[-1]))


def manifest_licence(text: str):
    m = MANIFEST_FIELD_RE.search(text)
    return m.group(1) if m else None


def hash_pair(blob: bytes):
    """(b) EL PAR. Obligacion 4 de la pasada 56: publicar blob integro Y cuerpo sin salto final,
    o declarar cual se cita. Si los dos coinciden, el fichero NO termina en salto de linea."""
    whole = hashlib.sha256(blob).hexdigest()[:12]
    body = hashlib.sha256(blob[:-1] if blob.endswith(b"\n") else blob).hexdigest()[:12]
    return whole, body, (whole == body)


def reconcile(badge, file_spdx, manifest_spdx):
    """Devuelve (veredicto, discrepancias). NUNCA inventa: si los locus difieren, lo dice."""
    seen = {k: v for k, v in
            (("badge", badge), ("fichero", file_spdx), ("manifiesto", manifest_spdx)) if v}
    if not seen:
        return "SIN LICENCIA EN NINGUN LOCUS", []
    distinct = sorted(set(seen.values()))
    if len(distinct) == 1:
        return distinct[0], []
    pairs = [f"{k}={v}" for k, v in seen.items()]
    return "DISCREPANCIA: " + " vs ".join(pairs), pairs


# ----------------------------- CONTROLES, ANTES DEL CORPUS -----------------------------------
POSITIVE = ["LICENSE", "license.txt", "LICENCE.md", "COPYING", "licence",
            "LICENSE.txt", "lib/LICENSE", "License.rst"]
NEGATIVE = ["README.md", "license-key.js", "src", "LICENSES.csv", "licenseheader.py",
            "LICENSE.old", "my-license.json", "copying-guide.md"]


def selftest() -> int:
    bad = 0
    for p in POSITIVE:
        if not is_licence_file(p):
            print(f"CONTROL-FAIL positivo: {p}"); bad += 1
    for n in NEGATIVE:
        if is_licence_file(n):
            print(f"CONTROL-FAIL negativo: {n}"); bad += 1
    # el par de hashes: un blob SIN salto final debe dar los dos hashes iguales
    w, b, nonl = hash_pair(b"MIT License\n")
    if nonl:
        print("CONTROL-FAIL: blob CON salto final no debe marcar nonl"); bad += 1
    w2, b2, nonl2 = hash_pair(b"MIT License")
    if not nonl2 or w2 != b2:
        print("CONTROL-FAIL: blob SIN salto final debe dar par identico"); bad += 1
    # y el cuerpo de "X\n" debe hashear igual que el blob integro de "X"
    if b != w2:
        print("CONTROL-FAIL: cuerpo(X\\n) debe == blob(X)"); bad += 1
    # manifiestos
    if manifest_licence('{"name":"x","license":"MIT"}') != "MIT":
        print("CONTROL-FAIL: package.json"); bad += 1
    if manifest_licence("  s.license     = 'MIT'") != "MIT":
        print("CONTROL-FAIL: gemspec"); bad += 1
    if manifest_licence('license="MIT",') != "MIT":
        print("CONTROL-FAIL: setup.py"); bad += 1
    if manifest_licence('{"name":"x"}') is not None:
        print("CONTROL-FAIL: manifiesto sin campo debe dar None"); bad += 1
    # reconciliacion: el caso real eaip-parser
    v, d = reconcile("MIT", "MIT", "ISC")
    if not v.startswith("DISCREPANCIA"):
        print("CONTROL-FAIL: MIT/MIT/ISC debe ser discrepancia"); bad += 1
    v, _ = reconcile(None, None, "MIT")       # caso real OpenAIP2GeoJSON
    if v != "MIT":
        print("CONTROL-FAIL: solo-manifiesto debe resolver a MIT"); bad += 1
    v, _ = reconcile(None, None, None)
    if v != "SIN LICENCIA EN NINGUN LOCUS":
        print("CONTROL-FAIL: vacio"); bad += 1
    if bad == 0:
        print(f"CONTROLES OK: {len(POSITIVE)}/{len(POSITIVE)} positivos, "
              f"{len(NEGATIVE)}/{len(NEGATIVE)} negativos, par de hashes, "
              f"3 manifiestos, 3 reconciliaciones. Asertado ANTES del corpus.")
    return bad


def scan(ls_tree_path: str) -> None:
    """Lee una salida de `git ls-tree -r --long HEAD` y clasifica sus rutas."""
    lic, man, other = [], [], 0
    with open(ls_tree_path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            parts = line.split(None, 4)
            if len(parts) < 5:
                continue
            size, path = parts[3], parts[4].strip()
            if is_licence_file(path):
                flag = ""
                if size.isdigit() and int(size) < REFERENCE_SIZE_CEILING:
                    flag = "  <-- POSIBLE REFERENCIA, NO TEXTO: leer a mano"
                lic.append(f"  FICHERO   {size:>8} B  {path}{flag}")
            elif is_manifest(path):
                man.append(f"  MANIFIESTO{size:>8} B  {path}")
            else:
                other += 1
    print("\n".join(lic) if lic else "  FICHERO   ninguno en el arbol")
    print("\n".join(man) if man else "  MANIFIESTO ninguno en el arbol")
    print(f"  (otras {other} rutas)")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        sys.exit(1 if selftest() else 0)
    if selftest():
        sys.exit("abortado: los controles no pasan, no se barre el corpus")
    if len(sys.argv) > 1:
        scan(sys.argv[1])
