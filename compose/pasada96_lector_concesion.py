#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion por BYTES -- pasada 96 (travel). Resuelve `96-P5`.

ARREGLA DOS DEFECTOS QUE LA 95 DEJO ESCRITOS, Y UNO QUE LA 75 DEJO SIN IMPLEMENTAR.

🔧 `95-D1` -- LA CAUSA EXACTA, LEIDA EN EL CODIGO DE LA 95, NO SUPUESTA.
   `pasada95_lector_concesion.py` declara la familia asi:
       ("Apache-2.0", [r'Apache License', r'Version 2\\.0, January 2004'])
   y las clausulas de una familia se exigen en CONJUNCION. La CABECERA CORTA de
   Apache-2.0 dice "Licensed under the Apache License, Version 2.0" -- cumple la
   primera clausula y NO la segunda, porque el marcador de fecha solo vive en el
   TEXTO COMPLETO. Al no casar Apache-2.0, el fichero cae por la lista hasta
   `PROPIETARIA`, que dispara con `All [Rr]ights [Rr]eserved`.
   ⇒ `CUTR-at-USF/gtfs-realtime-validator` (99★), 620 B, Apache-2.0 real,
     publicado como PROPIETARIA. Y la API decia `NOASSERTION`: los dos canales
     fallaron a la vez.
   ARREGLO, en dos mitades: (1) las TRES formas de Apache-2.0 -- texto completo,
   cabecera corta y `NOTICE` -- son ALTERNATIVAS, no una conjuncion;
   (2) 🔑 `PROPIETARIA` es CLASE RESIDUAL Y SE COMPORTA COMO TAL: no puede
   disparar si alguna familia NOMBRADA ha resuelto. Si aparecen las dos, se
   devuelve la NOMBRADA y se imprime `CONFLICTO` con las dos evidencias. Esto es
   `89-D3` de `retail` -- la OpenLDAP Public License leida como PROPIETARIA por
   decir "All rights reserved" -- y es el MISMO defecto por TERCERA vez en la
   flota. El ordenamiento por prioridad NO basta: hace falta la guarda.

🔧 `95-D2` + 🥇 `96-D4` -- EL MANIFIESTO DEL ECOSISTEMA.
   La 95 lo presento como "UN QUINTO CANAL". No lo es: esta KB lo acunyo en la
   pasada 75 como "CUARTO LOCUS DE LICENCIA" (`intel/trends.md:15020`), lo puso
   en una tabla como "EL LOCUS QUE DECIDE" (`compose/patterns.md:9692`) y
   escribio el paso 3 del procedimiento -- "Si no hay fichero, NO escribir «sin
   licencia»: mirar manifiesto" (`compose/patterns.md:9702`) -- hace veinte
   pasadas. La KB publica ya CUATRO filas que solo ese locus resuelve
   (`asterix-rs`, `kamra-pms`, `travel-mcp-server`, `shopify-revenue-leak-auditor`).
   🔑 LO QUE FALTABA NO ERA EL CANAL: ERA SU IMPLEMENTACION EN EL INSTRUMENTO.
   Aqui se implementa el paso 3, por fin: R -> `DESCRIPTION` · Node ->
   `package.json` · Python -> `pyproject.toml`/`setup.cfg` · Rust -> `Cargo.toml`
   · Maven -> `pom.xml` · PHP -> `composer.json` · Ruby -> `*.gemspec`.

🔧 DEUDA DE `retail` (nominacion 7 de la 95, OCTAVA pasada de flota abierta):
   `families_in()` no leia `PROPIETARIO` ni `TODOS LOS DERECHOS RESERVADOS` ni
   `Licencia Publica General` ni `Licenca Publica Geral`. Se anyaden. LATAM
   acaba de entrar en este plano con 20 feeds y el sesgo apuntaba a `UNKNOWN`,
   que PARECE UN FALLO DE DESCARGA.

CANALES (medidos, no supuestos): `raw.githubusercontent.com` 200 ·
`git ls-remote --symref` da la rama por defecto DE VERDAD en vez de suponerla ·
`gh api search/repositories` da estrellas y `pushed_at`. 🔴 `gh api repos/{slug}`
es 403 ("sessions are bound to their configured repositories"). 🔴 `curl -sI` es
403 desde hace 17 pasadas: se usa `-o -` con `-w '%{http_code}'`.
🔴 Obligacion 82: ausencia tras N intentos se escribe "no se encontro fichero de
concesion en N grafias x M ramas", JAMAS "no tiene licencia".
"""
import subprocess, json, sys, re

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.rst", "LICENCE",
           "LICENCE.md", "LICENCE.txt", "license", "license.md", "license.txt",
           "licence", "COPYING", "COPYING.txt", "COPYING.md", "COPYRIGHT",
           "LICENSE-MIT", "LICENSE-APACHE", "LICENSE-2.0.txt", "NOTICE",
           "NOTICE.txt", "docs/LICENSE", "LICENSE/README.md"]

# 🥇 `96-D4` EN CODIGO: el paso 3 de la receta de la pasada 75, por fin implementado.
MANIFIESTOS = ["DESCRIPTION", "package.json", "pyproject.toml", "setup.cfg",
               "setup.py", "Cargo.toml", "pom.xml", "composer.json",
               "build.gradle", "*.gemspec"]

# --------------------------------------------------------------------------
# FAMILIAS NOMBRADAS. Cada entrada: (nombre, [alternativas]) -- se exige UNA.
# 🔑 El cambio frente a la 95: ALTERNATIVAS, no conjuncion. La conjuncion es lo
#    que hizo caer la cabecera corta de Apache-2.0 en la clase residual.
# --------------------------------------------------------------------------
FAMILIAS = [
    # --- Apache-2.0 EN SUS TRES FORMAS (`95-D1`) --------------------------
    ("Apache-2.0", [
        r'Version 2\.0, January 2004',                       # (1) texto completo
        r'Licensed under the Apache License,?\s+Version 2\.0',  # (2) cabecera corta
        r'Apache License,?\s+Version 2\.0',                  # (2b) idem, otro orden
        r'http://www\.apache\.org/licenses/LICENSE-2\.0',     # (3) forma `NOTICE`
    ]),
    ("MIT", [r'MIT License',
             r'Permission is hereby granted, free of charge']),
    ("ISC", [r'ISC License',
             r'Permission to use, copy, modify, and/or distribute']),
    ("BSD-3", [r'Neither the name of']),
    ("BSD-2", [r'Redistribution and use in source and binary forms']),
    # 🔴 LA FAMILIA GNU NO VA AQUI: la resuelve `familia_gnu()` POR TITULO.
    #    Ver `96-D7`: toda GPL-3.0 contiene "GNU Affero General Public License"
    #    TRES VECES, porque su seccion 13 se titula asi.
    ("MPL-2.0", [r'Mozilla Public License Version 2\.0',
                 r'Mozilla Public License,? v\.? ?2\.0']),
    ("EPL-2.0", [r'Eclipse Public License - v ?2\.0']),
    ("EUPL-1.2", [r'EUROPEAN UNION PUBLIC LICENCE v\. ?1\.2', r'EUPL-1\.2']),
    ("CC0-1.0", [r'CC0 1\.0', r'Creative Commons Zero']),
    ("CC-BY-4.0", [r'Creative Commons Attribution 4\.0']),
    ("CC-BY-SA-4.0", [r'Creative Commons Attribution-ShareAlike 4\.0']),
    ("Unlicense", [r'This is free and unencumbered software released into the public domain']),
    ("OpenLDAP", [r'The OpenLDAP Public License']),   # `89-D3` de retail
    # --- OSL/AFL: OSI-aprobadas, COPYLEFT FUERTE y con clausula de RED.
    #     `Qloapps/QloApps` (14.725★, el PMS hotelero mas estrellado del
    #     vertical) es OSL-3.0 y NINGUNO de los dos lectores sabia nombrarla:
    #     el de la 95 y el mio devolvian «fichero sin concesion legible».
    #     🔴 Su seccion 5 ("External Deployment") hace que DESPLEGAR COMO SaaS
    #     cuente como distribucion -- el efecto practico de la AGPL. Para un
    #     estudio esa es LA pregunta, y estaba sin contestar.
    ("OSL-3.0", [r'Open Software License \(?"?OSL"?\)? v\.? ?3\.0',
                 r'Open Software License version 3\.0',
                 r'Open Software License 3\.0']),
    ("OSL-2.1", [r'Open Software License.{0,20}2\.1']),
    ("AFL-3.0", [r'Academic Free License.{0,20}3\.0']),
    # --- datos abiertos: la familia que MAS importa en este plano ----------
    ("ODbL-1.0", [r'Open Database License', r'ODbL']),
    ("CC-BY-3.0", [r'Creative Commons Attribution 3\.0']),
    ("CC-BY-NC-4.0", [r'Creative Commons Attribution-NonCommercial 4\.0']),
    # --- SOURCE-AVAILABLE NOMBRADAS: parecen abiertas y NO lo son. Para un
    #     estudio son la clase que mas caro sale si se archiva como generica.
    #     `mater1996/travel-planning` salio PROPIETARIA y es una licencia
    #     PUBLICADA Y CON NOMBRE: eso es `89-D3` de retail en version suave.
    ("PolyForm-Noncommercial-1.0.0", [r'PolyForm Noncommercial License']),
    ("PolyForm-Strict-1.0.0", [r'PolyForm Strict License']),
    ("PolyForm-SmallBusiness", [r'PolyForm Small Business License']),
    ("PolyForm-Perimeter", [r'PolyForm Perimeter License']),
    ("PolyForm-Shield", [r'PolyForm Shield License']),
    ("BUSL-1.1", [r'Business Source License 1\.1']),
    ("SSPL-1.0", [r'Server Side Public License']),
    ("Elastic-2.0", [r'ELASTIC LICENSE 2\.0', r'Elastic License 2\.0']),
    ("CAL-1.0", [r'Cryptographic Autonomy License']),
    ("Zlib", [r'This software is provided .as-is., without any express or implied']),
    # --- DEUDA DE retail: castellano y portugues (nominacion 7) -----------
    ("GPL-es/pt", [r'Licencia P[uú]blica General', r'Licen[çc]a P[uú]blica Geral']),
]

# CLASE RESIDUAL. 🔴 NO es una familia: no puede ganar a una NOMBRADA.
RESIDUAL = ("PROPIETARIA", [
    r'[Pp]roprietary',
    r'All [Rr]ights [Rr]eserved',
    r'PROPIETARIO', r'[Tt]odos los derechos reservados',
    r'[Tt]odos os direitos reservados',
    r'[Nn]o [Cc]ommercial [Uu]se', r'[Nn]on-?[Cc]ommercial',
])


# --------------------------------------------------------------------------
# 🔴 `96-D7`, DEFECTO DE ESTE PROPIO INSTRUMENTO, MEDIDO CONTRA BYTES REALES.
#
# La primera version de este lector anyadio `re.I` y la alternativa suelta
# `GNU Affero General Public`. Resultado: `jvde-github/AIS-catcher` (35.149 B)
# salio **AGPL-3.0** y es **GPL-3.0**. Su titulo es "GNU GENERAL PUBLIC LICENSE
# / Version 3, 29 June 2007" -- plana. La palabra `Affero` aparece TRES veces
# porque **LA SECCION 13 DE LA PROPIA GPL-3.0 SE TITULA "Use with the GNU
# Affero General Public License"** (lineas 552, 556 y 559 del fichero).
#
# 🔑 ⇒ UN TEST DE SUBCADENA PARA `Affero` CLASIFICA MAL EL 100 % DE LAS GPL-3.0,
#    no un caso raro: la GPL-3.0 NOMBRA A LA AGPL EN SU PROPIO TEXTO.
# 🔴 Y falla en la direccion RESTRICTIVA -- decir AGPL donde hay GPL espanta a un
#    cliente de una dependencia que SI puede usar. Es la cara simetrica de
#    `95-D1`, que fallaba en la direccion permisiva-cara.
# 🔑 LA 95 ERA INMUNE POR ACCIDENTE: su patron exigia MAYUSCULAS exactas
#    (`GNU AFFERO GENERAL PUBLIC LICENSE`) y la referencia de la seccion 13 va en
#    capitalizacion normal. **Mi "mejora" (anyadir `re.I`) introdujo el defecto.**
#    Una mejora sin fixtura de regresion es una apuesta.
#
# ARREGLO: la familia GNU se resuelve POR TITULO. El nombre de la familia debe
# ir PEGADO a `GENERAL PUBLIC LICENSE` y seguido de `Version N` dentro de 40
# caracteres. En la seccion 13 no hay `Version N` pegado al nombre.
# --------------------------------------------------------------------------
GNU_TITULO = re.compile(
    r'GNU\s+(AFFERO\s+|LESSER\s+)?GENERAL\s+PUBLIC\s+LICENSE'
    r'[\s,]{0,40}?Version\s+(\d)(?:\.(\d))?', re.I)


def familia_gnu(texto):
    m = GNU_TITULO.search(texto)
    if not m:
        return None, ""
    sabor = (m.group(1) or "").strip().upper()
    mayor, menor = m.group(2), m.group(3)
    if sabor.startswith("AFFERO"):
        base = "AGPL"
    elif sabor.startswith("LESSER"):
        base = "LGPL"
    else:
        base = "GPL"
    ver = f"{mayor}.{menor}" if menor else f"{mayor}.0"
    return f"{base}-{ver}", m.group(0)[:60].replace("\n", " ")


def familias(texto):
    """Devuelve (familia, evidencia, conflicto).

    🔑 LA GUARDA QUE FALTABA: la clase residual se evalua SOLO si ninguna
    familia nombrada resolvio. Si las dos aparecen, gana la NOMBRADA y se
    devuelve el conflicto para imprimirlo -- nunca se silencia.
    """
    nombradas = []
    # 🔑 LA FAMILIA GNU VA PRIMERO Y POR TITULO (`96-D7`).
    g, gev = familia_gnu(texto)
    if g:
        nombradas.append((g, gev))
    for nombre, alts in FAMILIAS:
        for a in alts:
            m = re.search(a, texto, re.I | re.S)
            if m:
                nombradas.append((nombre, m.group(0)[:60]))
                break
    res = []
    for a in RESIDUAL[1]:
        m = re.search(a, texto)
        if m:
            res.append(m.group(0)[:40])
    if nombradas:
        conflicto = (f"{RESIDUAL[0]} tambien pega ({', '.join(res[:3])}) "
                     f"pero NO gana a una familia nombrada") if res else ""
        return nombradas[0][0], nombradas[0][1], conflicto
    if res:
        return RESIDUAL[0], res[0], ""
    return None, "", ""


# --- lectura de licencia DENTRO de un manifiesto ---------------------------
# 🔴 `96-D6`, DEFECTO DE ESTE PROPIO INSTRUMENTO, MEDIDO Y ARREGLADO AQUI.
# La primera version pasaba `re.M | re.S` A TODOS los patrones. Con `re.DOTALL`
# el `.` CASA EL SALTO DE LINEA, asi que `^\s*License:\s*(.+)$` deja de ser un
# patron de LINEA y se traga EL FICHERO ENTERO; el valor capturado medía 1.200 B,
# fallaba la guarda `len(v) < 90` y la funcion devolvia None.
# ⇒ `UrbanAnalyst/gtfsrouter` (`GPL-3` en `DESCRIPTION`, el caso que `95-D2`
#   NOMBRO) y `tilltnet/mobilityfeed` (`License: MIT`, el candidato de la sonda
#   de ruido #36) salieron AMBOS como «sin concesion en 9 manifiestos».
# 🔑 ES `89-D6` DE retail AL REVES: alli el error fue escribir `[^\n]` creyendo
#   que era «cualquier carácter menos salto de línea»; aqui es ENCENDER DOTALL
#   donde hacia falta semantica de linea. **Y falló en la MISMA DIRECCION CARA**:
#   el arreglo de una receta de veinte pasadas se rompio por una bandera y
#   devolvio «sin licencia», que es la lectura que mas caro sale.
# ARREGLO: cada patron declara SUS PROPIAS banderas. `re.S` solo donde el campo
# legitimamente cruza lineas (`pom.xml`).
MANIF_PAT = [
    (r'^[ \t]*License:[ \t]*(.+)$',                 "DESCRIPTION (R)", re.M),
    (r'"license"\s*:\s*"([^"]+)"',                  "package.json/composer.json", 0),
    (r'"license"\s*:\s*\{\s*"type"\s*:\s*"([^"]+)"', "package.json (objeto)", 0),
    (r'license\s*=\s*\{\s*text\s*=\s*"([^"]+)"',    "pyproject (tabla text)", 0),
    (r'^[ \t]*license\s*=\s*"([^"]+)"',             "pyproject/Cargo.toml", re.M),
    (r'^[ \t]*license\s*=[ \t]*([^\n]+)$',           "setup.cfg", re.M),
    (r'<licenses>.{0,400}?<name>([^<]+)</name>',    "pom.xml", re.S),
    (r'License\s*::\s*OSI Approved\s*::\s*([^\n"\']+)', "clasificador PyPI", 0),
    (r'\.license\s*=\s*["\']([^"\']+)["\']',        "gemspec", 0),
]


def licencia_en_manifiesto(texto):
    for pat, donde, flags in MANIF_PAT:
        m = re.search(pat, texto, flags)
        if m:
            v = m.group(1).strip().strip('",\'')
            if v and len(v) < 90:
                return v, donde
    return None, None


# --------------------------------------------------------------------------
# AUTOTEST -- obligacion 6/70/83, en la funcion que sostiene la conclusion.
# Las fixturas de Apache son los BYTES REALES de las tres formas.
# --------------------------------------------------------------------------
def autotest():
    n = 0
    print("=" * 100)
    print("AUTOTEST -- una familia por rama, con las fixturas REALES de `95-D1`")
    print("=" * 100)

    # --- (1) EL CASO DE `95-D1`, RECONSTRUIDO: cabecera corta + rights reserved
    d1 = ("Copyright (C) 2011-2017 Nipendo and University of South Florida\n"
          "All rights reserved.\n\n"
          "Licensed under the Apache License, Version 2.0 (the \"License\");\n"
          "you may not use this file except in compliance with the License.\n")
    f, ev, conf = familias(d1)
    assert f == "Apache-2.0", f"`95-D1` SIN ARREGLAR: devuelve {f!r}, evidencia {ev!r}"
    assert conf, "el conflicto con la clase residual debe DECLARARSE, no silenciarse"
    n += 1

    # --- (2) texto completo y forma NOTICE: las otras dos formas de Apache
    assert familias("Apache License\nVersion 2.0, January 2004\n")[0] == "Apache-2.0"
    assert familias("This product includes software...\n"
                    "http://www.apache.org/licenses/LICENSE-2.0\n")[0] == "Apache-2.0"
    n += 1

    # --- (3) `89-D3` de retail: BSD/OpenLDAP dicen "All rights reserved" -----
    bsd = ("Copyright (c) 2019, Zoran Bosnjak\nAll rights reserved.\n\n"
           "Redistribution and use in source and binary forms, with or without\n"
           "modification, are permitted provided that the following conditions\n"
           "are met:\n  Neither the name of the copyright holder...\n")
    f2, _, conf2 = familias(bsd)
    assert f2 == "BSD-3", f"una BSD NO es PROPIETARIA: devuelve {f2!r}"
    assert conf2, "y el choque se imprime"
    ldap = familias("The OpenLDAP Public License\nAll rights reserved.")
    assert ldap[0] == "OpenLDAP", ldap
    n += 1

    # --- (3b) 🔴 `96-D7`: EL TEXTO DE LA GPL-3.0 NOMBRA A LA AGPL TRES VECES.
    #     Fixtura con los BYTES REALES de la seccion 13 de `AIS-catcher`.
    gpl3_con_affero = (
        "                    GNU GENERAL PUBLIC LICENSE\n"
        "                       Version 3, 29 June 2007\n\n"
        "  Copyright (C) 2007 Free Software Foundation, Inc.\n\n"
        "  13. Use with the GNU Affero General Public License.\n\n"
        "  Notwithstanding any other provision of this License, you have\n"
        "permission to link or combine any covered work with a work licensed\n"
        "under version 3 of the GNU Affero General Public License into a single\n"
        "combined work...\n")
    assert familias(gpl3_con_affero)[0] == "GPL-3.0", \
        f"`96-D7`: una GPL-3.0 plana NO es AGPL: {familias(gpl3_con_affero)}"
    assert familia_gnu(gpl3_con_affero)[0] == "GPL-3.0"
    # y una AGPL de verdad SI debe resolver AGPL (si no, el arreglo seria mudo)
    agpl = ("                    GNU AFFERO GENERAL PUBLIC LICENSE\n"
            "                       Version 3, 19 November 2007\n")
    assert familias(agpl)[0] == "AGPL-3.0", familias(agpl)
    assert familia_gnu("GNU LESSER GENERAL PUBLIC LICENSE\n Version 2.1, February 1999")[0] \
        == "LGPL-2.1"
    assert familia_gnu("GNU GENERAL PUBLIC LICENSE\n Version 2, June 1991")[0] == "GPL-2.0"
    # una MENCION suelta sin titulo NO resuelve familia GNU alguna:
    assert familia_gnu("see the GNU Affero General Public License for details")[0] is None
    n += 1

    # --- (3c) SOURCE-AVAILABLE NOMBRADAS: no son «PROPIETARIA» genericas ----
    poly = ("# PolyForm Noncommercial License 1.0.0\n"
            "<https://polyformproject.org/licenses/noncommercial/1.0.0>\n"
            "## Acceptance\n")
    assert familias(poly)[0] == "PolyForm-Noncommercial-1.0.0", familias(poly)
    assert familias("Business Source License 1.1")[0] == "BUSL-1.1"
    assert familias("Server Side Public License")[0] == "SSPL-1.0"
    # 🔴 OSL-3.0 Y LA TRAMPA DE SUBCADENA MAS CARA DEL DOMINIO:
    #    el texto de la OSL-3.0 contiene `MIT` DENTRO de `liMITation` (x5),
    #    `perMITs` y `perMIT`. Un test `"MIT" in texto` devuelve True sobre una
    #    licencia de COPYLEFT FUERTE CON CLAUSULA DE RED. Es `96-D5` otra vez
    #    -- `bus` dentro de `githubusercontent` -- pero aqui el precio es
    #    publicar «permisiva» sobre algo que obliga a liberar el SaaS entero.
    osl = ("Open Software License (\"OSL\") v. 3.0\n"
           "This Open Software License (the \"License\") applies to any original\n"
           "work of authorship... limitation ... permits ... limitations\n")
    assert "MIT" in osl.upper(), "la fixtura debe CONTENER la subcadena MIT"
    assert familias(osl)[0] == "OSL-3.0", \
        f"OSL-3.0 mal nombrada: {familias(osl)}"
    assert familias("Open Database License (ODbL) v1.0")[0] == "ODbL-1.0"
    n += 1

    # --- (4) la clase residual SI debe ganar cuando esta SOLA ---------------
    assert familias("Copyright 2026 Acme. All rights reserved.")[0] == "PROPIETARIA"
    assert familias("This is commercial software. Proprietary.")[0] == "PROPIETARIA"
    assert familias("Todos los derechos reservados.")[0] == "PROPIETARIA"
    assert familias("Todos os direitos reservados.")[0] == "PROPIETARIA"
    n += 1

    # --- (5) DEUDA DE retail: castellano y portugues NOMBRADOS --------------
    assert familias("Licencia Publica General de GNU")[0] == "GPL-es/pt"
    assert familias("Licen\u00e7a P\u00fablica Geral GNU")[0] == "GPL-es/pt"
    n += 1

    # --- (6) ningun marcador: None, NO "sin licencia" (obligacion 82) -------
    assert familias("YEAR: 2026\nCOPYRIGHT HOLDER: Acme")[0] is None, \
        "un fichero de PARAMETROS de plantilla no contiene concesion alguna"
    n += 1

    # --- (7) `96-D4`: el manifiesto, las cinco formas que la 75 nombro ------
    assert licencia_en_manifiesto('Package: gtfsrouter\nLicense: GPL-3\n') \
        == ("GPL-3", "DESCRIPTION (R)"), licencia_en_manifiesto('License: GPL-3\n')
    # 🔴 `96-D6`: LA FIXTURA QUE FALTABA. Un `DESCRIPTION` REAL trae MUCHAS lineas
    #    DESPUES del campo. Con DOTALL el valor se tragaba el fichero entero y la
    #    funcion devolvia None. Esta fixtura lo habria cazado antes de la red.
    real_r = ("Package: mobilityfeed\nType: Package\n"
              "Title: Wrapper for the Mobility Database Catalog API\n"
              "Version: 0.1.0\nAuthor: Till Krenz\n"
              "Description: Provides functions to interact with the API\n"
              "             and download GTFS files.\n"
              "License: MIT\nImports:\n    jsonlite,\n    purrr\n"
              "Encoding: UTF-8\nRoxygenNote: 7.3.2\n")
    assert licencia_en_manifiesto(real_r) == ("MIT", "DESCRIPTION (R)"), \
        f"`96-D6`: DOTALL se traga el fichero: {licencia_en_manifiesto(real_r)}"
    assert licencia_en_manifiesto('{"name":"x","license":"MIT"}')[0] == "MIT"
    assert licencia_en_manifiesto('[package]\nlicense = "MIT"\n')[0] == "MIT"
    assert licencia_en_manifiesto('license = {text = "MIT"}')[0] == "MIT"
    assert licencia_en_manifiesto(
        '<licenses><license><name>Apache License 2.0</name></license></licenses>'
    )[0] == "Apache License 2.0"
    assert licencia_en_manifiesto('{"name":"x"}')[0] is None
    n += 1

    if n != 9:
        print(f"  🔴 AUTOTEST INCOMPLETO: {n} de 9")
        sys.exit(1)
    print(f"  => {n} familias verdes. `95-D1`, `89-D3`, `96-D4`, `96-D6`, `96-D7` "
          f"y la deuda de `retail` cubiertos POR FIXTURA.")
    print()


autotest()


# --------------------------------------------------------------------------
# CANAL
# --------------------------------------------------------------------------
def http(url, tope=600000):
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "25",
                            "--max-filesize", str(tope), "-o", "-",
                            "-w", "\n@@%{http_code}", url],
                           capture_output=True, timeout=45)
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


def ramas(slug):
    """`git ls-remote --symref` da la rama por defecto DE VERDAD (la 95 lo midio
    funcionando). Suponer `main`/`master` es lo que hizo fallar `89-D9`."""
    r = subprocess.run(["git", "ls-remote", "--symref",
                        f"https://github.com/{slug}", "HEAD"],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None, []
    m = re.search(r'ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout)
    por_defecto = m.group(1) if m else None
    cand = [b for b in [por_defecto, "main", "master"] if b]
    vistas, orden = set(), []
    for b in cand:
        if b not in vistas:
            vistas.add(b); orden.append(b)
    return por_defecto, orden


def leer(slug, verbose=True):
    """Devuelve el dictamen completo, con el LOCUS que lo decidio."""
    por_defecto, bs = ramas(slug)
    if por_defecto is None:
        return {"slug": slug, "existe": False,
                "dictamen": "NO EXISTE O ES PRIVADO (git ls-remote no resuelve)"}
    out = {"slug": slug, "existe": True, "rama": por_defecto, "intentos": 0}

    # --- LOCUS 1: el fichero de concesion -------------------------------
    for b in bs:
        for g in GRAFIAS:
            out["intentos"] += 1
            code, body = http(f"https://raw.githubusercontent.com/{slug}/{b}/{g}")
            if code == 200 and body.strip():
                t = body.decode("utf-8", "replace")
                f, ev, conf = familias(t)
                out.update({"locus": "FICHERO", "ruta": f"{b}:{g}",
                            "bytes": len(body), "familia": f, "evidencia": ev,
                            "conflicto": conf})
                if f is None:
                    out["dictamen"] = (f"FICHERO SIN CONCESION LEGIBLE "
                                       f"({len(body)} B en {b}:{g})")
                else:
                    out["dictamen"] = f"{f} (fichero {b}:{g}, {len(body)} B)"
                return out

    # --- LOCUS 2: el MANIFIESTO (paso 3 de la receta de la 75) -----------
    for b in bs:
        for mf in MANIFIESTOS:
            if "*" in mf:
                continue
            out["intentos"] += 1
            code, body = http(f"https://raw.githubusercontent.com/{slug}/{b}/{mf}")
            if code == 200 and body.strip():
                v, donde = licencia_en_manifiesto(
                    body.decode("utf-8", "replace"))
                if v:
                    out.update({"locus": "MANIFIESTO", "ruta": f"{b}:{mf}",
                                "familia": v, "evidencia": donde,
                                "dictamen": f"{v} (MANIFIESTO {b}:{mf} — "
                                            f"{donde}; NO hay fichero)"})
                    return out

    out.update({"locus": None, "familia": None,
                "dictamen": (f"no se encontro fichero de concesion en "
                             f"{len(GRAFIAS)} grafias x {len(bs)} ramas "
                             f"({','.join(bs)}) NI licencia en "
                             f"{len(MANIFIESTOS)-1} manifiestos "
                             f"— NO se afirma «sin licencia» (obligacion 82)")})
    return out


if __name__ == "__main__":
    slugs = sys.argv[1:]
    if not slugs:
        print("uso: pasada96_lector_concesion.py OWNER/REPO ...")
        sys.exit(0)
    res = []
    for s in slugs:
        d = leer(s)
        res.append(d)
        print(f"\n  {s}")
        print(f"    => {d['dictamen']}")
        if d.get("conflicto"):
            print(f"    ⚠️ CONFLICTO DECLARADO: {d['conflicto']}")
        if d.get("evidencia") and d.get("locus") == "FICHERO":
            print(f"    evidencia: {d['evidencia']!r}")
        print(f"    intentos de red: {d.get('intentos')}")
    print(json.dumps(res, ensure_ascii=False, indent=1))
