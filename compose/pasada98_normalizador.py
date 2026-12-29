#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Normalizador y parser de EXPRESIONES SPDX -- pasada 98 (travel).

NOMINACION 1 DE LA 97, HECHA CODIGO: "NORMALIZAR ANTES DE COMPARAR, Y VOLVER A
CONTAR `97-M5`". Implementa los pasos 1, 2, 3 y 4 de `Patron 125`, que la 97
ESCRIBIO y no implemento.

🔴 EL SELLO DECLARO QUE ESTE EJE NO ES VIRGEN (seccion 0.5): `Patron 125`
describe la receta entera y `normaliz` pega 322 veces en el corpus. Lo nuevo no
es la receta: es que el RECUENTO salga. Por eso este fichero no se cobra el
diagnostico -- se cobra el numero.

LOS CUATRO PASOS:
  1 NORMALIZAR  -- `Apache v2.0` == `Apache License, Version 2.0` == `Apache-2.0`
  2 PARSEAR     -- `A OR B` disyuncion (el licenciatario ELIGE: amplia)
                   `A AND B` conjuncion (aplican LAS DOS: reduce)
                   `A WITH e` excepcion · `LicenseRef-x` NO es SPDX: hay que LEERLO
  3 DISTINGUIR  -- `UNLICENSED`, `NONE`, `SEE LICENSE IN <f>`, `Proprietary` NO
                   son valores del mismo tipo que `MIT`. CLASE APARTE.
  4 COMPARAR    -- solo DESPUES.

🔴 OBLIGACION 82, APLICADA AL TIPO: la normalizacion JAMAS convierte un valor
   desconocido en uno conocido. Lo que no resuelve sale como `DESCONOCIDO:<crudo>`
   y se IMPRIME, nunca se descarta en silencio -- que es como un normalizador se
   vuelve el canal que fabrica los datos que venia a limpiar.
"""
import re

# --- PASO 1: tabla de canonizacion ---------------------------------------
# 🔴 Clave: se comparan FORMAS NORMALIZADAS (minusculas, sin puntuacion), no
#    cadenas crudas, porque el objetivo es precisamente que `Apache v2.0` y
#    `Apache-2.0` colapsen.
_SINONIMOS_CRUDO = {
    # Apache
    "Apache 2.0": "Apache-2.0", "Apache v2.0": "Apache-2.0",
    "Apache License, Version 2.0": "Apache-2.0",
    "Apache Software License 2.0": "Apache-2.0",
    "The Apache Software License, Version 2.0": "Apache-2.0",
    "Apache License 2.0": "Apache-2.0", "ASL 2.0": "Apache-2.0",
    # MIT / BSD / ISC
    "mit": "MIT", "mit license": "MIT", "the mit license": "MIT",
    "expat": "MIT",
    "bsd 3 clause": "BSD-3-Clause", "bsd3": "BSD-3-Clause",
    "bsd 3": "BSD-3-Clause", "new bsd license": "BSD-3-Clause",
    "bsd 2 clause": "BSD-2-Clause", "bsd2": "BSD-2-Clause",
    "bsd 2": "BSD-2-Clause", "isc": "ISC",
    # GNU -- 🔴 la familia donde el ALCANCE es una diferencia de permiso REAL
    "gnu gpl v3": "GPL-3.0-only", "gpl3": "GPL-3.0-only",
    "gpl 30": "GPL-3.0-only", "gpl 30 only": "GPL-3.0-only",
    "gnu general public license v3": "GPL-3.0-only",
    "gpl 30 or later": "GPL-3.0-or-later", "gplv3": "GPL-3.0-only",
    "gnu gpl v2": "GPL-2.0-only", "gpl 20": "GPL-2.0-only",
    "gpl 20 or later": "GPL-2.0-or-later",
    "agpl 30": "AGPL-3.0-only", "agpl 30 only": "AGPL-3.0-only",
    "agpl 30 or later": "AGPL-3.0-or-later",
    "gnu agpl v3": "AGPL-3.0-only", "agplv3": "AGPL-3.0-only",
    "lgpl 21": "LGPL-2.1-only", "lgpl 30": "LGPL-3.0-only",
    "lgpl 30 or later": "LGPL-3.0-or-later",
    # Creative Commons y datos
    "cc0 10": "CC0-1.0", "cc0": "CC0-1.0",
    "creative commons zero v10 universal": "CC0-1.0",
    "cc by 40": "CC-BY-4.0", "cc by 30": "CC-BY-3.0",
    "cc by sa 40": "CC-BY-SA-4.0", "cc by nc 40": "CC-BY-NC-4.0",
    "odbl 10": "ODbL-1.0", "odbl": "ODbL-1.0",
    "odc by 10": "ODC-BY-1.0", "pddl 10": "PDDL-1.0",
    # Europeas y otras
    "eupl 12": "EUPL-1.2", "eupl v12": "EUPL-1.2",
    # 🥇 `98-D5`: la familia que el lector heredado NO CONOCIA, y que esta
    #    pasada encontro leyendo los DOS unicos cuerpos `ILEGIBLE` del estrato.
    #    Las dos veces era la MISMA licencia y es de las MAS PERMISIVAS que
    #    existen -- mas que MIT en materia de patentes.
    # 🔴 `98-D5`: LAS SEIS FAMILIAS QUE LAS TABLAS DE ESTA KB PUBLICAN Y EL
    #    LECTOR NO RESOLVIA. No son familias "nuevas": estan en `agents/top.md`
    #    y `repos/foundations.md` CON BYTES Y HUELLA, algunas desde hace
    #    pasadas. **El instrumento no sabia lo que las tablas ya sabian.**
    "MIT-0": "MIT-0", "MIT No Attribution": "MIT-0",
    "Etalab-2.0": "Etalab-2.0", "Licence Ouverte 2.0": "Etalab-2.0",
    "CC-BY-3.0-IGO": "CC-BY-3.0-IGO",
    "EUPL-1.1": "EUPL-1.1",
    "OLFL-1.3": "OLFL-1.3",
    "BSL-1.1": "BUSL-1.1",   # grafia que usan las tablas para Business Source
    "UPL-1.0": "UPL-1.0", "upl 10": "UPL-1.0",
    "The Universal Permissive License (UPL), Version 1.0": "UPL-1.0",
    "Universal Permissive License v1.0": "UPL-1.0",
    "osl 30": "OSL-3.0", "osl 21": "OSL-2.1",
    "mpl 20": "MPL-2.0", "epl 20": "EPL-2.0", "epl 10": "EPL-1.0",
    "afl 30": "AFL-3.0", "zlib": "Zlib", "unlicense": "Unlicense",
    "the unlicense": "Unlicense",
    "busl 11": "BUSL-1.1", "elastic 20": "Elastic-2.0",
    "sspl 10": "SSPL-1.0", "cal 10": "CAL-1.0",
    "polyform noncommercial 100": "PolyForm-Noncommercial-1.0.0",
    "polyform strict 100": "PolyForm-Strict-1.0.0",
}

# --- PASO 3: lo que NO es una licencia -----------------------------------
# 🔴 CLASE APARTE. Mezclar esto con `MIT` es el error de tipo que `Patron 125`
#    paso 3 describe, y el mas caro: `UNLICENSED` es AUSENCIA de concesion y en
#    un recuento ingenuo cuenta como "una licencia mas".
_AUSENCIA_CRUDO = {
    "unlicensed": "AUSENCIA:UNLICENSED",       # marcador npm, NO es `Unlicense`
    "none": "AUSENCIA:NONE",
    "proprietary": "AUSENCIA:PROPIETARIA",
    "propietario": "AUSENCIA:PROPIETARIA",     # 🔴 la deuda de `retail`, en es
    "propietaria": "AUSENCIA:PROPIETARIA",
    "todos los derechos reservados": "AUSENCIA:PROPIETARIA",
    "all rights reserved": "AUSENCIA:PROPIETARIA",
    "propietario todos los derechos reservados": "AUSENCIA:PROPIETARIA",
    "noassertion": "AUSENCIA:NOASSERTION",
}
# 🔑 LAS DOS TABLAS SE CONSTRUYEN PASANDO SUS PROPIAS CLAVES POR `_forma`.
# Escribirlas ya normalizadas a mano fue `98-D2`: dos "formas normales" que no
# coincidian. Una forma normal solo sirve si la MISMA funcion normaliza las dos
# partes de la comparacion -- incluida la tabla.
SINONIMOS = {}
AUSENCIA = {}
_COLISIONES = []


def _construir():
    for crudo, canon in _SINONIMOS_CRUDO.items():
        f = _forma(crudo)
        if f in SINONIMOS and SINONIMOS[f] != canon:
            _COLISIONES.append((crudo, f, SINONIMOS[f], canon))
        SINONIMOS[f] = canon
    for crudo, clase in _AUSENCIA_CRUDO.items():
        f = _forma(crudo)
        if f in AUSENCIA and AUSENCIA[f] != clase:
            _COLISIONES.append((crudo, f, AUSENCIA[f], clase))
        AUSENCIA[f] = clase
    # 🔴 Una colision de formas normales entre DOS canonicos distintos es un
    #    defecto de la tabla y se ABORTA: publicar con ella seria publicar un
    #    valor por el orden del diccionario.
    assert not _COLISIONES, f"colision de formas normales: {_COLISIONES}"
    solapan = set(SINONIMOS) & set(AUSENCIA)
    assert not solapan, f"una forma esta en SINONIMOS y en AUSENCIA: {solapan}"


RE_PUNTERO = re.compile(r'^see\s+licen[cs]e\s+in\s+(.+)$', re.I)
RE_ILEGIBLE = re.compile(r'^ILEGIBLE\(\d+\s*B\)$')


def _forma(v):
    """Forma comparable: minusculas, SIN NINGUN separador.

    🔴 `98-D2`, cazado por el autotest antes de medir: la primera version
    colapsaba los separadores a UN ESPACIO, y entonces `Apache v2.0` daba
    `apache v2 0` mientras la tabla decia `apache v20`. **Las dos formas eran
    "normalizadas" y no coincidian**, que es exactamente el fallo que este
    fichero existe para arreglar, cometido en el fichero que lo arregla.
    🔑 La leccion de tipo: una forma normal solo sirve si la MISMA funcion
    normaliza LAS DOS PARTES de la comparacion. Por eso la tabla de sinonimos
    se construye pasando sus propias claves por `_forma` (abajo), en vez de
    escribirlas a mano ya normalizadas.
    """
    s = (v or "").strip().lower()
    s = s.replace("+", " or later")
    return re.sub(r'[^a-z0-9]+', '', s)


_construir()   # 🔴 despues de `_forma`: la tabla se normaliza con ella


def canonizar(v):
    """PASO 1. Devuelve un identificador canonico, o `DESCONOCIDO:<crudo>`.
    🔴 NUNCA inventa: lo que no esta en la tabla sale marcado."""
    if v is None:
        return "DESCONOCIDO:None"
    crudo = v.strip()
    if RE_ILEGIBLE.match(crudo):
        return f"ILEGIBLE"                      # no es un valor, es un fallo de lectura
    m = RE_PUNTERO.match(crudo)
    if m:
        # PASO 3: `SEE LICENSE IN x` es un PUNTERO. Hay que SEGUIRLO; mientras no
        # se siga, NO es una licencia y se dice cual es el destino.
        return f"PUNTERO:{m.group(1).strip()}"
    f = _forma(crudo)
    if f in AUSENCIA:
        return AUSENCIA[f]
    if f in SINONIMOS:
        return SINONIMOS[f]
    # ya canonico? (`MIT`, `Apache-2.0`, `AGPL-3.0-or-later`, `CC-BY-3.0`...)
    for can in set(SINONIMOS.values()):
        if f == _forma(can):
            return can
    if crudo.lower().startswith("licenseref-"):
        return f"LicenseRef:{crudo[len('licenseref-'):]}"
    return f"DESCONOCIDO:{crudo}"


# --- PASO 2: parser de expresiones ---------------------------------------
# Orden de permisividad heredado y AMPLIADO con los `-only`/`-or-later`, que la
# 97 no distinguia. Menor numero = MAS permisiva.
PERMISIVIDAD = {
    "CC0-1.0": 0, "Unlicense": 0, "PDDL-1.0": 0,
    "MIT": 1, "ISC": 1, "BSD-2-Clause": 1, "BSD-3-Clause": 1, "Zlib": 1,
    "UPL-1.0": 1, "MIT-0": 0,
    "Etalab-2.0": 2, "CC-BY-3.0-IGO": 2, "OLFL-1.3": 2,
    "EUPL-1.1": 4,
    "Apache-2.0": 1,
    "CC-BY-4.0": 2, "CC-BY-3.0": 2, "ODC-BY-1.0": 2, "AFL-3.0": 2,
    "MPL-2.0": 3, "EPL-1.0": 3, "EPL-2.0": 3, "LGPL-2.1-only": 3,
    "LGPL-3.0-only": 3, "LGPL-3.0-or-later": 3,
    "CC-BY-SA-4.0": 4, "ODbL-1.0": 4, "EUPL-1.2": 4, "OSL-2.1": 5,
    "GPL-2.0-only": 5, "GPL-2.0-or-later": 5, "GPL-3.0-only": 5,
    "GPL-3.0-or-later": 5, "OSL-3.0": 5,
    "AGPL-3.0-only": 6, "AGPL-3.0-or-later": 6, "CAL-1.0": 6,
    "SSPL-1.0": 7, "BUSL-1.1": 8, "Elastic-2.0": 8,
    "PolyForm-Noncommercial-1.0.0": 9, "PolyForm-Strict-1.0.0": 9,
    "CC-BY-NC-4.0": 9,
}
RE_TOKEN = re.compile(r'\s+(OR|AND|WITH)\s+', re.I)


def parsear(v):
    """PASO 2. Devuelve (tipo, [canonicos], efectiva).

    tipo: SIMPLE · DISYUNCION · CONJUNCION · EXCEPCION
    `efectiva` es el valor con el que un estudio debe DECIDIR:
      disyuncion -> la MAS PERMISIVA (el licenciatario elige: AMPLIA)
      conjuncion -> la MAS RESTRICTIVA (aplican las dos: REDUCE)
    🔴 Si algun operando no tiene orden conocido, `efectiva` es None y se DICE:
       no se adivina una direccion sobre un valor que no se sabe donde cae.
    """
    crudo = (v or "").strip()
    partes = RE_TOKEN.split(crudo)
    if len(partes) == 1:
        c = canonizar(crudo)
        return "SIMPLE", [c], c
    ops = [p.upper() for p in partes[1::2]]
    operandos = [canonizar(p) for p in partes[0::2]]
    if "WITH" in ops:
        return "EXCEPCION", operandos, operandos[0]
    tipo = "CONJUNCION" if "AND" in ops else "DISYUNCION"
    ordenables = [o for o in operandos if o in PERMISIVIDAD]
    if len(ordenables) != len(operandos):
        return tipo, operandos, None
    efectiva = (min(ordenables, key=lambda o: PERMISIVIDAD[o])
                if tipo == "DISYUNCION"
                else max(ordenables, key=lambda o: PERMISIVIDAD[o]))
    return tipo, operandos, efectiva


def es_licencia(c):
    """PASO 3: ¿el valor canonico tiene RELACION DE IGUALDAD con `MIT`?

    🔴 `LicenseRef:` queda FUERA, y la distincion importa: un `LicenseRef-` NO
    es ausencia de concesion -- es una concesion REAL que no esta registrada en
    SPDX, asi que **no se puede comparar sin leerla** (`Patron 125`, paso 2).
    Se excluye del recuento de canonicas y se REPORTA aparte, que no es lo mismo
    que tratarlo como `UNLICENSED`.
    """
    return not (c is None or c == "ILEGIBLE"
                or c.startswith(("AUSENCIA:", "PUNTERO:", "DESCONOCIDO:",
                                 "LicenseRef:")))


def normalizar_mapa(mapa):
    """PASO 4. De `{ruta: cadena}` a un dictamen con RELACION DE IGUALDAD.

    Devuelve dict con:
      crudas      -- set de cadenas distintas TAL CUAL (lo que conto la 97)
      canonicas   -- set de licencias canonicas REALES (paso 3 aplicado)
      no_licencia -- {ruta: clase} de lo que NO es una licencia
      multiple_crudo / multiple_normalizado -- los dos recuentos
    """
    crudas, canonicas, no_lic, detalle = set(), set(), {}, {}
    for ruta, val in mapa.items():
        crudas.add(val)
        tipo, operandos, efectiva = parsear(val)
        detalle[ruta] = {"crudo": val, "tipo": tipo, "operandos": operandos,
                         "efectiva": efectiva}
        if tipo == "SIMPLE":
            c = operandos[0]
            if es_licencia(c):
                canonicas.add(c)
            else:
                no_lic[ruta] = c
        else:
            reales = [o for o in operandos if es_licencia(o)]
            for o in operandos:
                if not es_licencia(o):
                    no_lic[ruta] = o
            if efectiva and es_licencia(efectiva):
                canonicas.add(efectiva)
            else:
                for o in reales:
                    canonicas.add(o)
    return {"crudas": sorted(crudas), "canonicas": sorted(canonicas),
            "no_licencia": no_lic, "detalle": detalle,
            "multiple_crudo": len(crudas) > 1,
            "multiple_normalizado": len(canonicas) > 1}


# --- AUTOTEST: las OCHO filas de `Patron 125` como fixturas ---------------
def autotest():
    n = 0
    # (5) MISMA licencia, otra GRAFIA -- las cuatro que la 97 midio
    assert canonizar("Apache v2.0") == "Apache-2.0"
    assert canonizar("Apache License, Version 2.0") == "Apache-2.0"
    assert canonizar("Apache-2.0") == "Apache-2.0"
    assert canonizar("GNU GPL v3") == "GPL-3.0-only"
    n += 1
    # (6) misma familia, otro IDENTIFICADOR: 🔴 `-only` != `-or-later` DE VERDAD
    assert canonizar("AGPL-3.0-only") == "AGPL-3.0-only"
    assert canonizar("AGPL-3.0-or-later") == "AGPL-3.0-or-later"
    assert canonizar("AGPL-3.0-only") != canonizar("AGPL-3.0-or-later"), \
        "el ALCANCE es una diferencia de permiso REAL y NO debe colapsarse"
    n += 1
    # `+` es la grafia vieja de `-or-later`
    assert canonizar("GPL-3.0+") == "GPL-3.0-or-later"
    n += 1
    # (7) DISYUNCION: el licenciatario ELIGE => la mas PERMISIVA
    t, ops, ef = parsear("Apache-2.0 OR MIT")
    assert t == "DISYUNCION" and set(ops) == {"Apache-2.0", "MIT"}
    assert ef in ("MIT", "Apache-2.0") and PERMISIVIDAD[ef] == 1
    t, ops, ef = parsear("AGPL-3.0-or-later OR MIT")
    assert t == "DISYUNCION" and ef == "MIT", (t, ops, ef)
    n += 1
    # CONJUNCION: aplican LAS DOS => rige la mas RESTRICTIVA
    t, ops, ef = parsear("MIT AND AGPL-3.0-only")
    assert t == "CONJUNCION" and ef == "AGPL-3.0-only", (t, ops, ef)
    n += 1
    # `MIT AND LicenseRef-EASA-ANP`: la segunda NO es SPDX => NO hay direccion
    t, ops, ef = parsear("MIT AND LicenseRef-EASA-ANP")
    assert t == "CONJUNCION" and ef is None, (t, ops, ef)
    assert ops[1].startswith("LicenseRef:"), ops
    assert not es_licencia(ops[1]), "un LicenseRef hay que LEERLO"
    n += 1
    # (8) `UNLICENSED` NO es `Unlicense` -- la trampa de npm
    assert canonizar("UNLICENSED") == "AUSENCIA:UNLICENSED"
    assert canonizar("Unlicense") == "Unlicense"
    assert not es_licencia(canonizar("UNLICENSED"))
    assert es_licencia(canonizar("Unlicense"))
    n += 1
    # PASO 3: punteros y ausencias
    assert canonizar("SEE LICENSE IN LICENSE.txt") == "PUNTERO:LICENSE.txt"
    assert canonizar("Proprietary") == "AUSENCIA:PROPIETARIA"
    assert canonizar("PROPIETARIO") == "AUSENCIA:PROPIETARIA", \
        "la deuda de `retail`: en espanyol tambien"
    assert canonizar("TODOS LOS DERECHOS RESERVADOS") == "AUSENCIA:PROPIETARIA"
    n += 1
    # 🔴 lo que NO resuelve sale MARCADO, no inventado (obligacion 82)
    assert canonizar("Licencia Marciana 7").startswith("DESCONOCIDO:")
    assert not es_licencia(canonizar("Licencia Marciana 7"))
    assert canonizar("ILEGIBLE(711 B)") == "ILEGIBLE"
    n += 1
    # 🥇 `98-D5`, CON LOS BYTES REALES de `riege/one-record-converter`:
    assert canonizar("The Universal Permissive License (UPL), Version 1.0") == "UPL-1.0"
    assert canonizar("UPL-1.0") == "UPL-1.0"
    assert es_licencia(canonizar("UPL-1.0"))
    assert PERMISIVIDAD["UPL-1.0"] == PERMISIVIDAD["MIT"], \
        "UPL-1.0 es permisiva de clase 1, no una excentricidad"
    n += 1
    # 🔴 `98-D5`: las SEIS familias que las tablas publican. Fixtura por cada
    #    una, porque "ya estaba en la tabla" fue justamente el fallo.
    for v, esperado in [("MIT-0", "MIT-0"), ("MIT No Attribution", "MIT-0"),
                        ("Etalab-2.0", "Etalab-2.0"),
                        ("CC-BY-3.0-IGO", "CC-BY-3.0-IGO"),
                        ("EUPL-1.1", "EUPL-1.1"), ("OLFL-1.3", "OLFL-1.3"),
                        ("BSL-1.1", "BUSL-1.1")]:
        assert canonizar(v) == esperado, (v, canonizar(v))
        assert es_licencia(canonizar(v)), v
    # 🔴 Y LOS FALSOS POSITIVOS DE MI PROPIA SONDA DE FORMA (`98-D6`): estos
    #    NO son licencias y el normalizador NO debe inventarlas.
    for v in ["NOM-012-TUR-2016", "CVE-2025-52940", "NR-28", "DS-3053", "W-2"]:
        assert not es_licencia(canonizar(v)), \
            f"{v} NO es una licencia: una norma mexicana, un CVE o un formulario"
    n += 1
    # MIT-0 es MAS permisiva que MIT: no exige atribucion
    assert PERMISIVIDAD["MIT-0"] < PERMISIVIDAD["MIT"]
    n += 1
    # --- PASO 4, el recuento: los dos casos que deciden `98-P1` -----------
    # (a) una licencia escrita de dos maneras: CRUDO multiple, NORMALIZADO no
    r = normalizar_mapa({"<raiz>/LICENSE": "Apache License, Version 2.0",
                         "<manifiesto>/pom.xml": "Apache-2.0"})
    assert r["multiple_crudo"] and not r["multiple_normalizado"], r
    assert r["canonicas"] == ["Apache-2.0"]
    n += 1
    # (b) dos licencias DE VERDAD: sigue multiple tras normalizar
    r = normalizar_mapa({"<raiz>/LICENSE": "AGPL-3.0", "data/LICENSE": "ODbL-1.0"})
    assert r["multiple_crudo"] and r["multiple_normalizado"], r
    n += 1
    # (c) 🔴 `UNLICENSED` + `MIT` NO son dos licencias: una es AUSENCIA
    r = normalizar_mapa({"<manifiesto>/package.json": "UNLICENSED",
                         "<raiz>/LICENSE": "MIT"})
    assert r["multiple_crudo"] and not r["multiple_normalizado"], r
    assert r["canonicas"] == ["MIT"] and r["no_licencia"], r
    n += 1
    # (d) ILEGIBLE junto a una licencia tampoco es una segunda licencia
    r = normalizar_mapa({"<raiz>/LICENSE.md": "ILEGIBLE(711 B)",
                         "<raiz>/COPYING": "GPL-3.0-or-later"})
    assert not r["multiple_normalizado"], r
    n += 1
    # (e) la CONTRADICCION de `datex2-xml2json` SIGUE siendo multiple: son dos
    #     copyleft de familias distintas y normalizar no las reconcilia
    r = normalizar_mapa({"<raiz>/LICENSE.md": "OSL-2.1",
                         "<manifiesto>/pyproject.toml": "EUPL-1.2"})
    assert r["multiple_normalizado"], "una CONTRADICCION no se normaliza: `Patron 127`"
    n += 1
    assert n == 17, n
    print(f"  autotest normalizador: {n} bloques VERDES "
          f"(las 8 filas de `Patron 125` + los 5 del recuento + las 7 familias de `98-D5` + los falsos de `98-D6`)")


autotest()

if __name__ == "__main__":
    import sys, json
    for v in sys.argv[1:]:
        print(f"  {v!r:<42} -> {parsear(v)}")
