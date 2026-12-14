#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P57 — Lector de licencias por BYTES, v3.  Pasada 58 de `travel`.

Hereda `pasada57_tres_locus_licencia.py` y corrige los DOS defectos que la pasada 58
encontro en su propia sonda:

  (1) §430 de la 57 arreglo la SENSIBILIDAD A MAYUSCULAS pero dejo el patron atado al
      NOMBRE COMPLETO del fichero.  `nicolas-raoul/OxygenPump` tiene DOS ficheros de
      licencia -- `license-of-the-wikicode.txt` y `license-of-this-script.txt` -- y la
      v2 informo `NONE-IN-ROOT`.  ==> el patron va como SUBCADENA.
  (2) `R58-2`: en un ESPEJO, el fichero llamado LICENSE suele contener el permiso del
      DATO, no una concesion sobre codigo.  Contar ficheros sobre-cuenta.  ==> hay que
      CLASIFICAR EL CUERPO, no registrar la presencia.

Politica invariante de esta flota: NO SE EJECUTA CODIGO DE TERCEROS.  Solo se leen bytes
con `git ls-tree` y `git cat-file` sobre un clon `--filter=blob:none --no-checkout`.

Los controles se asertan ANTES de tocar el corpus (leccion de `P56` en `retail`).
"""

import hashlib
import re

# --- patron de fichero de licencia: SUBCADENA, insensible a mayusculas (defecto 1) ---
LICENCIA_RE = re.compile(r'(licen[cs]e|copying|unlicense)', re.I)

# --- firmas de cuerpo, por los primeros bytes del blob (defecto 2 / R58-2) ---
FIRMAS = (
    ('GPL-3.0',      'version 3, 29 june 2007'),
    ('GPL-2.0',      'version 2, june 1991'),
    ('AGPL-3.0',     'affero general public license'),
    ('Apache-2.0',   'apache license'),
    ('MPL-2.0',      'mozilla public license'),
    ('CC-BY-NC-4.0', 'noncommercial 4.0'),
    ('CC-BY-SA-4.0', 'sharealike 4.0'),
    ('CC0-1.0',      'cc0 1.0 universal'),
    ('OSL-3.0',      'open software license'),
    ('MIT',          'permission is hereby granted'),
    ('BSD',          'redistribution and use'),
)

# Licencias de CONTENIDO: si aparecen en el hueco de la licencia de un espejo,
# NO son una concesion sobre codigo.  Es `R58-2`.
DE_CONTENIDO = {'CC-BY-SA-4.0', 'CC-BY-SA-3.0', 'CC0-1.0', 'CC-BY-4.0'}
# Licencias que NO permiten uso comercial: Globant no construye encima.
NO_COMERCIAL = {'CC-BY-NC-4.0'}


def es_fichero_de_licencia(nombre):
    """True si el nombre PARECE un fichero de licencia.  Subcadena, no nombre completo."""
    return bool(LICENCIA_RE.search(nombre))


def clasificar_cuerpo(blob):
    """Devuelve el SPDX leido de los primeros bytes, o '???'.  Nunca mira el badge."""
    cabeza = blob[:400].decode('utf-8', 'replace').lower()
    cabeza = ' '.join(cabeza.split())
    for spdx, firma in FIRMAS:
        if firma in cabeza:
            return spdx
    return '???'


def par_de_hashes(blob):
    """Obligacion 5 (pasada 56): blob INTEGRO y cuerpo SIN salto final.

    Si los dos coinciden, el fichero NO termina en salto de linea.  Publicar el par es
    lo unico que impide comparar el cuerpo de un fichero contra el blob de otro y
    concluir una IDENTIDAD FALSA -- que es lo que la pasada 58 vio a punto de ocurrir
    entre un GPL-3.0 de 35.149 B y otro de 35.150 B.
    """
    cuerpo = blob[:-1] if blob.endswith(b'\n') else blob
    return (hashlib.sha256(blob).hexdigest()[:12],
            hashlib.sha256(cuerpo).hexdigest()[:12],
            len(blob),
            blob.endswith(b'\n'))


def concede_sobre_codigo(spdx, papel):
    """`R58-2`: distingue conceder sobre CODIGO de republicar el permiso del DATO.

    `papel` es 'M' (espejo) o 'H' (herramienta), clasificado POR ARBOL y ANTES de leer
    la licencia (`R58-3`: la descripcion sobre-declara el espejo y tira la mitad de la
    clasificacion).
    """
    if spdx == '???':
        return False
    if papel == 'M' and spdx in DE_CONTENIDO:
        return False          # el permiso del dato ocupando el hueco de la licencia
    return True


def reconciliar(badge, fichero, manifiesto):
    """Tres locus (pasada 57, §425).  Devuelve (veredicto, hay_discrepancia)."""
    vistos = [v for v in (badge, fichero, manifiesto) if v]
    if not vistos:
        return ('SIN-LICENCIA-EN-NINGUN-LOCUS', False)
    if len(set(vistos)) > 1:
        return ('DISCREPANCIA:' + '/'.join(vistos), True)
    # el fichero manda cuando concuerdan; es el unico locus que son bytes
    return (fichero or vistos[0], False)


# ==========================================================================
# CONTROLES -- se asertan ANTES de tocar el corpus.
# ==========================================================================
def _controles():
    # --- positivos del patron de nombre (defecto 1: los 2 ultimos ROMPIAN la v2) ---
    for n in ('LICENSE', 'license', 'LICENSE.md', 'LICENCE', 'COPYING', 'license.txt',
              'LICENSE-GPL.Rmd', 'license-of-the-wikicode.txt', 'license-of-this-script.txt'):
        assert es_fichero_de_licencia(n), n
    # --- negativos: no debe confundir ficheros corrientes ---
    for n in ('README.md', 'package.json', 'src', 'licencia_de_uso.pdf.bak'.replace('licen', 'xxx'),
              'build.gradle', 'Dockerfile'):
        assert not es_fichero_de_licencia(n), n

    # --- positivos de clasificacion por cuerpo (bytes reales de la pasada 58) ---
    assert clasificar_cuerpo(b'                    GNU GENERAL PUBLIC LICENSE\n   Version 3, 29 June 2007\n') == 'GPL-3.0'
    assert clasificar_cuerpo(b'MIT License\n\nCopyright (c) 2026 X\n\nPermission is hereby granted, free of charge') == 'MIT'
    assert clasificar_cuerpo(b'                                 Apache License\n   Version 2.0, January 2004\n') == 'Apache-2.0'
    assert clasificar_cuerpo(b'CC0 1.0 Universal\n\nStatement of Purpose\n') == 'CC0-1.0'
    assert clasificar_cuerpo(b'Attribution-NonCommercial 4.0 International\n') == 'CC-BY-NC-4.0'
    # --- negativo: un aviso a medida NO debe recibir nombre de plantilla ---
    #     `baturin/wikivoyage-listings`, 1.291 B.  La 57 registro BSD-2 a 1.292 B:
    #     fiarse de la longitud habria dado una LICENCIA MAL, no solo un numero mal.
    assert clasificar_cuerpo(b'***** Licenses for wikivoyage-listings *****\n\nThis program is free software') == '???'

    # --- par de hashes: el caso que importa es la coincidencia consigo mismo ---
    sin_salto = par_de_hashes(b'abc')
    assert sin_salto[0] == sin_salto[1] and sin_salto[3] is False
    con_salto = par_de_hashes(b'abc\n')
    assert con_salto[0] != con_salto[1] and con_salto[3] is True
    # y la identidad falsa que esto impide: un fichero es el otro MAS un salto final
    assert con_salto[1] == sin_salto[0], 'el cuerpo de X+\\n debe igualar el blob de X'

    # --- R58-2: el permiso del dato en el hueco de la licencia de un espejo ---
    assert concede_sobre_codigo('CC-BY-SA-4.0', 'M') is False   # WikivoyageModules
    assert concede_sobre_codigo('CC-BY-SA-4.0', 'H') is True    # una herramienta si elige
    assert concede_sobre_codigo('GPL-3.0', 'M') is True         # seanpm2001: si es codigo
    assert concede_sobre_codigo('???', 'H') is False

    # --- tres locus ---
    assert reconciliar('MIT', 'MIT', 'ISC')[1] is True          # WikivoyageConveniencer
    assert reconciliar('MIT', 'MIT', None) == ('MIT', False)
    assert reconciliar(None, None, None)[0] == 'SIN-LICENCIA-EN-NINGUN-LOCUS'
    assert reconciliar('NOASSERTION', 'MIT', None)[1] is True   # LetsFG: badge != bytes

    # --- la bandera comercial, que es la respuesta NUEVA de la pasada 58 ---
    assert 'CC-BY-NC-4.0' in NO_COMERCIAL                       # wginsberg/wikivoyage-map
    return True


if __name__ == '__main__':
    assert _controles()
    print('P57 v3: 9 positivos de nombre + 6 negativos, 5 positivos de cuerpo + 1 negativo,')
    print('        3 del par de hashes (incluida la IDENTIDAD FALSA), 4 de R58-2, 4 de tres locus.')
    print('TODOS ASERTADOS ANTES DE TOCAR EL CORPUS.  OK.')
