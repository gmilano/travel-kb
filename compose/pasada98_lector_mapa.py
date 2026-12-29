#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion como MAPA `ruta -> EXPRESION NORMALIZADA` -- pasada 98.

COPIA del `compose/pasada97_lector_mapa.py` con TRES cambios, y se declara que
es una copia: la 97 lo dejo funcionando y reescribirlo habria sido perder sus
cuatro autotests.

  (1) 🔴 SE QUITA EL `break` DEL LOCUS 2 (manifiesto). La 97 quito el `break`
      del locus 1 -- es su `97-D6`, "el instrumento escrito para demostrar 'no
      pares en la primera ruta' paraba en la primera ruta" -- y DEJO EL MISMO
      `break` UN LOCUS MAS ABAJO, en la linea 313 de su propio fichero. Un
      repositorio con `package.json` Y `pyproject.toml` que declaren cosas
      distintas devolvia SOLO el primero. ⇒ `98-D3`.
  (2) Se enchufa `pasada98_normalizador`: el mapa pasa a tener RELACION DE
      IGUALDAD, que es la nominacion 1 entera.
  (3) El estrato es `98-M2` COMPLETO (105 slugs, sin tope), no una muestra de
      60 -- nominacion 2, y el desempate sellado es `s.lower()` (= `sort -f`).
"""
import subprocess, json, re, sys, os
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pasada96_lector_concesion import (familias, licencia_en_manifiesto,
                                      familia_gnu)  # noqa: E402
from pasada98_normalizador import (normalizar_mapa, canonizar, parsear,
                                   es_licencia)  # noqa: E402

# --- ORDEN DE PERMISIVIDAD, SELLADO AQUI ---------------------------------
# 🔴 Se declara ANTES de medir para que "mas permisiva" no sea una opinion
#    escrita despues de ver el dato (`97-P1(b)` depende de este orden).
#    Menor numero = MAS permisiva. Empate = misma clase, NO hay direccion.
PERMISIVIDAD = {
    "CC0-1.0": 0, "Unlicense": 0, "PDDL-1.0": 0,
    "MIT": 1, "ISC": 1, "BSD-2": 1, "BSD-3": 1, "Zlib": 1, "Apache-2.0": 1,
    "CC-BY-4.0": 2, "CC-BY-3.0": 2, "ODC-BY-1.0": 2,
    "MPL-2.0": 3, "EPL-2.0": 3, "LGPL-2.1": 3, "LGPL-3.0": 3,
    "CC-BY-SA-4.0": 4, "ODbL-1.0": 4, "EUPL-1.2": 4,
    "GPL-2.0": 5, "GPL-3.0": 5, "OSL-3.0": 5, "AFL-3.0": 2,
    "AGPL-3.0": 6, "AGPL-3.0-or-later": 6, "SSPL-1.0": 7, "CAL-1.0": 6,
    "BUSL-1.1": 8, "Elastic-2.0": 8,
    "PolyForm-Noncommercial-1.0.0": 9, "PolyForm-Strict-1.0.0": 9,
    "CC-BY-NC-4.0": 9, "PROPIETARIA": 10,
}
# Rutas que un engagement leeria como DATOS y no como codigo.
ES_DATO = re.compile(r'(^|/)(data|datos|feeds?|gtfs|dataset|datasets|'
                     r'assets|content|fixtures|geo|tiles|osm)(/|$)', re.I)

GRAFIAS_RAIZ = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE",
                "LICENCE.md", "COPYING", "license", "license.txt"]
MANIFIESTOS = ["package.json", "pyproject.toml", "Cargo.toml", "DESCRIPTION",
               "composer.json", "pom.xml", "setup.cfg"]
# LOCUS 5: SUELO. 🔴 `gh api .../contents/` es 403 para repos ajenos a la sesion,
#   asi que `LICENSES/` NO SE PUEDE LISTAR. Se sondea fichero a fichero y lo
#   obtenido es un SUELO, nunca un inventario. Se declara en cada salida.
SPDX_COMUNES = ["MIT.txt", "Apache-2.0.txt", "CC0-1.0.txt", "CC-BY-4.0.txt",
                "AGPL-3.0-or-later.txt", "GPL-3.0-or-later.txt",
                "LGPL-3.0-only.txt", "CC-BY-SA-4.0.txt", "BSD-3-Clause.txt",
                "ODbL-1.0.txt", "GPL-2.0-or-later.txt", "ISC.txt"]
SUBPAQUETES = ["packages/core/LICENSE", "packages/cli/LICENSE",
               "src/LICENSE", "lib/LICENSE", "server/LICENSE",
               "frontend/LICENSE", "backend/LICENSE", "api/LICENSE"]
DATOS = ["data/LICENSE", "data/LICENSE.md", "data/LICENSE.txt",
         "data/README.md", "feeds/LICENSE", "gtfs/LICENSE",
         "datasets/LICENSE", "assets/LICENSE", "content/LICENSE"]


def http(url, tope=400000):
    """🔴 `curl -sI` es 403 desde hace 18 pasadas: se usa `-o -` con `-w`."""
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "20",
                            "--max-filesize", str(tope), "-o", "-",
                            "-w", "\n@@%{http_code}", url],
                           capture_output=True, timeout=35)
    except subprocess.TimeoutExpired:
        return 0, b""
    out = r.stdout
    j = out.rfind(b"\n@@")
    if j < 0:
        return 0, b""
    try:
        code = int(out[j + 3:])
    except ValueError:
        code = 0
    return code, out[:j]


def rama(slug):
    r = subprocess.run(["git", "ls-remote", "--symref",
                        f"https://github.com/{slug}", "HEAD"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None
    m = re.search(r'ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout)
    return m.group(1) if m else None


# --- LOCUS 3: REUSE.toml --------------------------------------------------
REUSE_ANOT = re.compile(
    r'path\s*=\s*(\[[^\]]*\]|"[^"]*")(.*?)SPDX-License-Identifier\s*=\s*"([^"]+)"',
    re.S)   # 🔴 re.S aqui SI: una anotacion TOML cruza lineas legitimamente.


def parse_reuse_toml(t):
    """Devuelve {ruta: licencia}. Lee tambien el `SPDX-PackageLicense...`."""
    m = {}
    for g in REUSE_ANOT.finditer(t):
        rutas = g.group(1)
        lic = g.group(3).strip()
        for r_ in re.findall(r'"([^"]+)"', rutas):
            m[r_] = lic
    return m


# --- LOCUS 4: .reuse/dep5 -------------------------------------------------
def parse_dep5(t):
    """Estrofas `Files:` / `License:`. 🔴 `96-D6`: semantica de LINEA, sin DOTALL."""
    m = {}
    ficheros = None
    for linea in t.split("\n"):
        f = re.match(r'^Files:\s*(.+)$', linea)
        if f:
            ficheros = f.group(1).strip()
            continue
        l_ = re.match(r'^License:\s*(.+)$', linea)
        if l_ and ficheros:
            m[ficheros] = l_.group(1).strip()
            ficheros = None
    return m


# --------------------------------------------------------------------------
# 🔴 `97-D5`, DEFECTO DE ESTE PROPIO INSTRUMENTO, CAZADO MIRANDO LOS BYTES DE UN
# REPOSITORIO DE 933★ QUE SALIO «ILEGIBLE».
#
# `MobilityData/gbfs` -- LA ESPECIFICACION GBFS, de la que cuelga medio plano de
# movilidad de esta KB -- devolvio FICHERO SIN CONCESION LEGIBLE. Causa, leida en
# el fichero: el legalcode de Creative Commons NO CONTIENE la cadena contigua
# `Creative Commons Attribution 3.0`. Su titulo real son DOS LINEAS:
#
#     Creative Commons Legal Code
#
#     Attribution 3.0 Unported
#
# ⇒ Un patron `r'Creative Commons Attribution 3\.0'` NO PEGA EN NINGUN
#   legalcode de CC. Pega en los deeds y en los README, que es de donde salio.
# 🔑 ES `96-D7` CON OTRO SIGNO: alli el texto de la GPL-3.0 NOMBRABA a la AGPL y
#   el lector creia de mas; aqui el texto de la CC-BY-3.0 NO SE NOMBRA A SI MISMO
#   COMO EL LECTOR ESPERABA y el lector cree de menos. **Las dos veces el error
#   estaba en suponer como se titula una licencia en vez de leerlo.**
# 🔴 Y el precio es el caro: `ILEGIBLE` sobre una especificacion de 933★ se lee
#   como «no se puede usar», cuando CC-BY-3.0 es perfectamente incorporable con
#   atribucion. La API dice `NOASSERTION` sobre el mismo fichero: **los dos
#   canales ciegos a la vez, otra vez.**
# ARREGLO: la familia CC se resuelve POR TITULO EN DOS LINEAS, igual que la GNU.
# 🔴 `97-D6`: EL AVISO GPL ES UNA CONCESION Y NO TIENE TITULO.
#    "This program is free software: you can redistribute it and/or modify it
#     under the terms of the GNU General Public License as published by the Free
#     Software Foundation, either version 3 of the License, or (at your option)
#     any later version."
#    `familia_gnu()` (heredada de la 96) exige `Version N` a <=40 caracteres del
#    nombre; en el aviso median 48 ("as published by the Free Software
#    Foundation, either"). ⇒ EL ARREGLO DE `96-D7` CREO ESTE PUNTO CIEGO: se
#    endurecio el reconocimiento al TITULO, y un AVISO no tiene titulo.
#    Se reconoce la forma AVISO aparte, y se declara `-or-later` cuando el texto
#    lo dice -- que es informacion que el titulo NUNCA lleva.
GNU_AVISO = re.compile(
    r'under the terms of the GNU\s+(Affero\s+|Lesser\s+)?General Public License'
    r'.{0,140}?version\s+(\d)(?:\.(\d))?\s+of the License'
    r'(,?\s*or\s*\(at your option\) any later version)?', re.I | re.S)


def familia_gnu_aviso(texto):
    m = GNU_AVISO.search(texto)
    if not m:
        return None, ""
    sabor = (m.group(1) or "").strip().upper()
    base = "AGPL" if sabor.startswith("AFFERO") else (
        "LGPL" if sabor.startswith("LESSER") else "GPL")
    ver = f"{m.group(2)}.{m.group(3)}" if m.group(3) else f"{m.group(2)}.0"
    cola = "-or-later" if m.group(4) else "-only"
    return f"{base}-{ver}{cola}", m.group(0)[:70].replace("\n", " ")


CC_TITULO = re.compile(
    r'Creative Commons Legal Code\s+'
    r'(Attribution(?:-(NonCommercial|ShareAlike|NoDerivs|NonCommercial-ShareAlike))?'
    r'|CC0)\s+([\d.]+)', re.I)


def familia_cc(texto):
    m = CC_TITULO.search(texto)
    if not m:
        return None, ""
    base, sabor, ver = m.group(1), m.group(2), m.group(3)
    if base.upper().startswith("CC0"):
        return f"CC0-{ver}", m.group(0)[:60].replace("\n", " ")
    sufijo = {"NonCommercial": "-NC", "ShareAlike": "-SA", "NoDerivs": "-ND",
              "NonCommercial-ShareAlike": "-NC-SA"}.get(sabor or "", "")
    return f"CC-BY{sufijo}-{ver}", m.group(0)[:60].replace("\n", " ")


def _autotest_cc():
    # FIXTURA CON LOS BYTES REALES de `MobilityData/gbfs`.
    real = ("Creative Commons Legal Code\n\nAttribution 3.0 Unported\n\n"
            "    CREATIVE COMMONS CORPORATION IS NOT A LAW FIRM AND DOES NOT\n")
    assert familia_cc(real)[0] == "CC-BY-3.0", familia_cc(real)
    # 🔴 LA FIXTURA DE REGRESION QUE PRUEBA EL DEFECTO: el patron VIEJO no pega.
    assert not re.search(r'Creative Commons Attribution 3\.0', real), \
        "si esto pegara, `97-D5` no existiria y el arreglo sobraria"
    assert familia_cc("Creative Commons Legal Code\n\nAttribution-ShareAlike 4.0 "
                      "International\n")[0] == "CC-BY-SA-4.0"
    assert familia_cc("Creative Commons Legal Code\n\nCC0 1.0 Universal\n")[0] \
        == "CC0-1.0"
    assert familia_cc("un texto cualquiera")[0] is None
    # FIXTURA CON LOS BYTES REALES de `mgoberfield/GIFTs` (`97-D6`).
    aviso = ("Copyright (C) 2025  Mark Oberfield\n\n"
             "This program suite is free software: you can redistribute it and/or modify\n"
             "it under the terms of the GNU General Public License as published by\n"
             "the Free Software Foundation, either version 3 of the License, or\n"
             "(at your option) any later version.\n")
    assert familia_gnu_aviso(aviso)[0] == "GPL-3.0-or-later", familia_gnu_aviso(aviso)
    assert familia_gnu(aviso)[0] is None, \
        "si el TITULO resolviera el aviso, `97-D6` no existiria"
    assert familia_gnu_aviso(
        "under the terms of the GNU Affero General Public License as published by "
        "the Free Software Foundation, either version 3 of the License")[0] \
        == "AGPL-3.0-only"
    print("  autotest `97-D5`+`97-D6` (CC por titulo en DOS lineas · AVISO GPL "
          "sin titulo): 8 VERDES")


_autotest_cc()



# --- `98-D5`: LAS FAMILIAS QUE LAS TABLAS DE ESTA KB YA PUBLICAN ----------
# 🔴 EL DEFECTO NO ES "UNA FAMILIA NUEVA": es que `riege/cargoxml-jaxb` y
#    `riege/one-record-converter` estan publicados en `agents/top.md` COMO
#    `UPL-1.0`, CON BYTES Y HUELLA, y este lector devolvia `ILEGIBLE` sobre los
#    MISMOS FICHEROS. El instrumento no sabia lo que las tablas sabian.
# 🔑 Por eso esta tabla se deriva de lo PUBLICADO, no de un catalogo externo, y
#    va LA ULTIMA: no cambia ni un veredicto heredado.
FAMILIAS_DE_TABLA = [
    ("UPL-1.0", [r'The Universal Permissive License \(UPL\), Version 1\.0',
                 r'Universal Permissive License']),
    ("MIT-0", [r'MIT No Attribution']),
    ("Etalab-2.0", [r'Licence Ouverte(?:/Open Licence)? 2\.0', r'ETALAB-2\.0']),
    ("CC-BY-3.0-IGO", [r'Creative Commons Attribution 3\.0 IGO',
                       r'CC BY 3\.0 IGO']),
    ("EUPL-1.1", [r'EUROPEAN UNION PUBLIC LICENCE v\. ?1\.1', r'EUPL-1\.1']),
    ("OLFL-1.3", [r'Open Logistics Foundation License', r'OLFL-1\.3']),
    ("BUSL-1.1", [r'Business Source License 1\.1', r'BSL-1\.1']),
]


def familia_de_tabla(texto):
    for fam, pats in FAMILIAS_DE_TABLA:
        for pt in pats:
            m = re.search(pt, texto, re.I)
            if m:
                return fam, f"`{pt}` pega: {m.group(0)[:60]!r}"
    return None, ""


def familias_mas_cc(texto):
    """`97-D5`: resuelve la familia CC POR TITULO antes de devolver ILEGIBLE.
    Se declara el orden: lo que `familias()` resuelva MANDA; `familia_cc` solo
    actua donde el heredado no resolvio, para no cambiar ni un veredicto de la 96."""
    f, ev, conf = familias(texto)
    if f:
        return f, ev, conf
    c, cev = familia_cc(texto)
    if c:
        return c, cev, ""
    a, aev = familia_gnu_aviso(texto)     # `97-D6`: el AVISO GPL
    if a:
        return a, aev, ""
    t, tev = familia_de_tabla(texto)      # `98-D5`: lo que las TABLAS ya sabian
    if t:
        return t, tev, ""
    return None, "", ""


def barrer(slug):
    b = rama(slug)
    if b is None:
        return {"slug": slug, "existe": False,
                "dictamen": "NO EXISTE O ES PRIVADO (ls-remote no resuelve)"}
    out = {"slug": slug, "existe": True, "rama": b, "mapa": {}, "sondas": 0,
           "locus": set()}

    def get(ruta):
        out["sondas"] += 1
        return http(f"https://raw.githubusercontent.com/{slug}/{b}/{ruta}")

    # LOCUS 1 -- fichero de la raiz
    # 🔴 `97-D6`, EL DEFECTO MAS CARO DE ESTA PASADA Y EL MAS IRONICO: esta
    #    version tenia un `break` aqui. UN LECTOR DE MAPA QUE PARA EN LA PRIMERA
    #    RUTA QUE RESPONDE ES UN LECTOR ESCALAR CON OTRO NOMBRE -- el instrumento
    #    escrito para demostrar "no pares en la primera ruta" paraba en la
    #    primera ruta. Medido: `mgoberfield/GIFTs` devolvia
    #    `ILEGIBLE(711 B)` porque `LICENSE.md` es el AVISO GPL (el boilerplate
    #    "how to apply"), que NO lleva titulo con `Version N` pegado y por tanto
    #    no lo resuelve `familia_gnu()` -- mientras `COPYING`, DOS POSICIONES MAS
    #    ABAJO EN ESTA MISMA LISTA, trae la GPL-3.0 integra. El `break` garantiza
    #    que nunca se llegaba a el.
    # 🔑 Y el aviso GPL **es** una concesion: dice "either version 3 of the
    #    License, or (at your option) any later version". ⇒ GPL-3.0-or-later.
    #    El arreglo de `96-D7` (resolver la familia GNU POR TITULO) creo este
    #    punto ciego: un AVISO no tiene titulo. Se arregla recorriendo TODAS las
    #    grafias y quedandose con la que RESUELVE, no con la que RESPONDE.
    for g in GRAFIAS_RAIZ:
        c, body = get(g)
        if c == 200 and body.strip():
            fam, ev, conf = familias_mas_cc(body.decode("utf-8", "replace"))
            out["mapa"][f"<raiz>/{g}"] = fam or f"ILEGIBLE({len(body)} B)"
            out["locus"].add("1-FICHERO")
            if conf:
                out.setdefault("conflictos", []).append(f"{g}: {conf}")

    # LOCUS 2 -- manifiesto
    for mf in MANIFIESTOS:
        c, body = get(mf)
        if c == 200 and body.strip():
            v, donde = licencia_en_manifiesto(body.decode("utf-8", "replace"))
            if v:
                out["mapa"][f"<manifiesto>/{mf}"] = v
                out["locus"].add("2-MANIFIESTO")
                # 🔴 `98-D3`: AQUI ESTABA EL `break`. La 97 lo quito del locus 1
                #    y lo dejo aqui. Un repositorio con dos manifiestos que
                #    declaran cosas distintas devolvia SOLO el primero de la
                #    lista -- un lector ESCALAR dentro del lector de MAPA, un
                #    locus mas abajo del que la 97 arreglo y en el MISMO fichero.

    # LOCUS 3 -- REUSE.toml
    c, body = get("REUSE.toml")
    if c == 200 and body.strip():
        for r_, l_ in parse_reuse_toml(body.decode("utf-8", "replace")).items():
            out["mapa"][r_] = l_
            out["locus"].add("3-REUSE.toml")

    # LOCUS 4 -- .reuse/dep5
    c, body = get(".reuse/dep5")
    if c == 200 and body.strip():
        for r_, l_ in parse_dep5(body.decode("utf-8", "replace")).items():
            out["mapa"][f"dep5:{r_}"] = l_
            out["locus"].add("4-dep5")

    # LOCUS 5 -- LICENSES/ (SUELO: no se puede LISTAR, 403)
    # 🔴 Solo se sondea si 3 o 4 dieron senyal: 12 sondas x 60 repos de balde
    #    seria gastar el canal en repos que no usan REUSE.
    if out["locus"] & {"3-REUSE.toml", "4-dep5"}:
        for sp in SPDX_COMUNES:
            c, body = get(f"LICENSES/{sp}")
            if c == 200 and body.strip():
                out["mapa"][f"LICENSES/{sp}"] = sp[:-4]
                out["locus"].add("5-LICENSES/(SUELO)")

    # LOCUS 6 -- subpaquete
    for sp in SUBPAQUETES:
        c, body = get(sp)
        if c == 200 and body.strip():
            fam, _, _ = familias_mas_cc(body.decode("utf-8", "replace"))
            out["mapa"][sp] = fam or f"ILEGIBLE({len(body)} B)"
            out["locus"].add("6-SUBPAQUETE")

    # LOCUS 7 -- directorio de DATOS (el eje VIRGEN del sello)
    for dp in DATOS:
        c, body = get(dp)
        if c == 200 and body.strip():
            t = body.decode("utf-8", "replace")
            fam, _, _ = familias(t)
            if fam:
                out["mapa"][dp] = fam
                out["locus"].add("7-DATOS")

    out["locus"] = sorted(out["locus"])
    lics = {v for v in out["mapa"].values() if v and not v.startswith("ILEGIBLE")}
    out["n_licencias_distintas"] = len(lics)
    out["licencias"] = sorted(lics)
    out["mapa_multiple"] = len(lics) > 1
    if not out["mapa"]:
        out["dictamen"] = (f"no se encontro concesion en {out['sondas']} rutas "
                           f"(rama {b}) — NO se afirma «sin licencia» (ob. 82)")
    else:
        out["dictamen"] = (f"{len(lics)} licencia(s) en {len(out['mapa'])} ruta(s) "
                           f"via locus {','.join(out['locus'])}")
    return out


def direccion_dato_vs_codigo(res):
    """🔴 `97-P1(b)`, con el orden de permisividad SELLADO arriba.
    Devuelve (veredicto, detalle). Tres casos que NO se colapsan: dato mas
    permisivo · IGUAL · dato mas RESTRICTIVO; y el cuarto, que refuta (b) y NO
    refuta (a): el mapa existe y NINGUNA ruta es de datos."""
    datos, codigo = {}, {}
    for ruta, lic in res["mapa"].items():
        if not lic or lic.startswith("ILEGIBLE"):
            continue
        if ES_DATO.search(ruta) or ruta.startswith("dep5:") and ES_DATO.search(ruta):
            datos[ruta] = lic
        else:
            codigo[ruta] = lic
    if not datos:
        return "SIN-RUTA-DE-DATOS", "el mapa existe y ninguna ruta es de datos"
    if not codigo:
        return "SIN-RUTA-DE-CODIGO", "solo rutas de datos"
    pd = min(PERMISIVIDAD.get(l, 5) for l in datos.values())
    pc = min(PERMISIVIDAD.get(l, 5) for l in codigo.values())
    if pd < pc:
        return "DATO-MAS-PERMISIVO", f"datos {sorted(set(datos.values()))} ({pd}) < codigo {sorted(set(codigo.values()))} ({pc})"
    if pd == pc:
        return "IGUAL", f"ambos en clase {pd}"
    return "DATO-MAS-RESTRICTIVO", f"datos ({pd}) > codigo ({pc})"


def autotest():
    n = 0
    # REUSE.toml con los BYTES de la forma real (anotaciones con path en lista)
    t = ('version = 1\n\n[[annotations]]\n'
         'path = ["feeds/**", "data/**"]\n'
         'precedence = "aggregate"\n'
         'SPDX-FileCopyrightText = "NONE"\n'
         'SPDX-License-Identifier = "CC0-1.0"\n\n'
         '[[annotations]]\npath = "src/**"\n'
         'SPDX-License-Identifier = "AGPL-3.0-or-later"\n')
    m = parse_reuse_toml(t)
    assert m == {"feeds/**": "CC0-1.0", "data/**": "CC0-1.0",
                 "src/**": "AGPL-3.0-or-later"}, m
    n += 1
    # dep5: semantica de LINEA. 🔴 `96-D6`: con DOTALL esto devuelve una estrofa
    # gigante y la guarda la tira.
    d = ("Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/\n"
         "Upstream-Name: x\n\nFiles: *\nCopyright: 2026 A\nLicense: MIT\n\n"
         "Files: data/*\nCopyright: NONE\nLicense: CC0-1.0\n")
    assert parse_dep5(d) == {"*": "MIT", "data/*": "CC0-1.0"}, parse_dep5(d)
    n += 1
    # la DIRECCION, con el orden sellado
    r = {"mapa": {"src/**": "AGPL-3.0-or-later", "data/**": "CC0-1.0"}}
    assert direccion_dato_vs_codigo(r)[0] == "DATO-MAS-PERMISIVO"
    r2 = {"mapa": {"src/**": "MIT", "data/**": "CC-BY-NC-4.0"}}
    assert direccion_dato_vs_codigo(r2)[0] == "DATO-MAS-RESTRICTIVO", \
        "el caso CARO para un engagement no puede colapsarse con el bueno"
    r3 = {"mapa": {"<raiz>/LICENSE": "MIT", "packages/core/LICENSE": "Apache-2.0"}}
    assert direccion_dato_vs_codigo(r3)[0] == "SIN-RUTA-DE-DATOS", \
        "mapa multiple SIN ruta de datos refuta (b) y NO refuta (a)"
    r4 = {"mapa": {"src/**": "MIT", "data/**": "MIT"}}
    assert direccion_dato_vs_codigo(r4)[0] == "IGUAL"
    n += 1
    # ES_DATO no debe disparar por subcadena (`96-D5` otra vez)
    assert not ES_DATO.search("packages/metadata-core/LICENSE"), \
        "`data` dentro de `metadata` NO es una ruta de datos"
    assert ES_DATO.search("data/LICENSE") and ES_DATO.search("gtfs/LICENSE")
    n += 1
    assert n == 4, n
    print(f"  autotest lector de MAPA: {n} bloques VERDES "
          f"(REUSE.toml · dep5 · direccion · `96-D5` en rutas)")


autotest()

if __name__ == "__main__":
    # 🔴 `98-D8`, CAZADO POR EL CHEQUEO 11 DE MI PROPIA PUERTA: sin argumentos
    #    esto lanzaba `IndexError`, asi que el chequeo que corre los autotests
    #    leia `rc=1` CON LOS TRES AUTOTESTS EN VERDE. La 97 imprimia un uso y
    #    salia con 0; al reescribir el `__main__` perdi esa linea.
    # 🔑 Un chequeo que ejecuta un instrumento mide DOS cosas a la vez: que los
    #    autotests pasan y que el programa sabe salir. Las dos son utiles y hay
    #    que distinguirlas en el mensaje, no en el codigo de retorno.
    if len(sys.argv) < 2:
        print("  uso: pasada98_lector_mapa.py <fichero-json-con-la-lista-de-slugs>")
        sys.exit(0)
    estrato = json.load(open(sys.argv[1], encoding="utf-8"))
    print(f"\n  98-M2 = {len(estrato)} slugs (estrato COMPLETO >=5 ficheros, "
          f"desempate `s.lower()` == `sort -f`, SIN TOPE)")
    print(f"  barriendo con 7 locus y 12 hilos; ~34 sondas por slug\n")
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(barrer, estrato))
    # --- NORMALIZACION, paso 4 de `Patron 125` ---------------------------
    for r in res:
        if not r.get("existe"):
            continue
        r["norm"] = normalizar_mapa(r["mapa"])
    json.dump(res, open("compose/pasada98_mapa_resultado.json", "w"),
              ensure_ascii=False, indent=1, default=list)
    M3 = [r for r in res if r.get("existe")]
    M4 = [r for r in M3 if r["norm"]["canonicas"]]
    M5 = [r for r in M3 if r["norm"]["multiple_crudo"]]
    M6 = [r for r in M3 if r["norm"]["multiple_normalizado"]]
    print(f"\n  ===== DENOMINADORES SELLADOS =====")
    print(f"  98-M2 estrato            {len(estrato)}")
    print(f"  98-M3 existen            {len(M3)}")
    print(f"  98-M4 resolvio >=1 lic.  {len(M4)}")
    print(f"  98-M5 multiple CRUDO     {len(M5)}")
    print(f"  98-M6 multiple NORMALIZ. {len(M6)}")
    print(f"\n  --- los {len(M5)} de `98-M5`, uno a uno ---")
    for r in sorted(M5, key=lambda x: x["slug"].lower()):
        d = "SIGUE MULTIPLE" if r["norm"]["multiple_normalizado"] else "DISUELTO"
        print(f"  [{d:<14}] {r['slug']}")
        print(f"      crudas    {r['norm']['crudas']}")
        print(f"      canonicas {r['norm']['canonicas']}")
        if r["norm"]["no_licencia"]:
            print(f"      NO-LICENCIA {r['norm']['no_licencia']}")
    print(f"\n  escrito compose/pasada98_mapa_resultado.json")
