#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 134 -- `134-M2`. CERO RED. **NO ESTABA SELLADO**: se mide porque la REFUTACION
de `134-P1` lo exige, y se declara como medida, no como cota.

La refutacion de `134-P1` dice que el residuo NO es un problema de filas que falten en la
tabla de TITULOS: **6 de los 12 cuerpos del residuo no contienen la cadena «BSD» ni una sola
vez** (medido). El texto canonico BSD no se nombra a si mismo en ningun sitio. Por tanto
**ninguna tabla de titulos puede nombrarlo nunca**, se le anadan las filas que se le anadan.

Esta pieza NO se cablea dentro de `familia()`: se mide aparte, para no mover en silencio la
semantica de ninguna celda ya publicada. Medida y NOMINADA, no adoptada (`128-P1`).
"""
import json, os, re, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("V6", os.path.join(AQUI, "lector_concesion_v6.py"))
V6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V6)

BSD_BASE = re.compile(r'Redistribution\s+and\s+use\s+in\s+source\s+and\s+binary\s+forms', re.I | re.S)
BSD_ANUNCIO = re.compile(r'All\s+advertising\s+materials\s+mentioning\s+features\s+or\s+use', re.I | re.S)
BSD_ENDOSO = re.compile(r'[Nn]either\s+the\s+name\s+of.{0,200}?may\s+be\s+used\s+to\s+endorse\s+or\s+promote', re.I | re.S)
# 🔴 `134-D3`: la PRIMERA version de estas cuatro llevaba `\s*` entre el NOMBRE y su
# NUMERO DE VERSION. En el texto de la LGPL-3.0 eso cruza un salto de parrafo:
#   «...without being bound by section 3 of the GNU GPL.\n\n  2. Conveying Modified Versions.»
# y el NUMERO DE SECCION «2.» se leyo como NUMERO DE VERSION => `odoo/odoo` salia GPL-2.0.
# 🔑 `132-D1` arreglo un patron HACIENDO que cruzara el salto de linea; este se arregla
# IMPIDIENDOSELO. La regla no es «cruzar» ni «no cruzar»: entre las palabras de una FRASE
# el blanco es libre; entre un NOMBRE y su VERSION tiene que ser ADYACENTE.
GPL_ABREV = [("GPL-3.0", re.compile(r'\b(GNU )?GPL[ ,]{0,2}v?\.?ersion ?3\b|\b(GNU )?GPL[ ,]{0,2}v ?3\b|\bGPL-3\b', re.I)),
             ("GPL-2.0", re.compile(r'\b(GNU )?GPL[ ,]{0,2}v?\.?ersion ?2\b|\b(GNU )?GPL[ ,]{0,2}v ?2\b|\bGPL-2\b', re.I)),
             ("LGPL-3.0", re.compile(r'\bLGPL[ ,]{0,2}v ?3\b|\bLGPL-3\b', re.I)),
             ("AGPL-3.0", re.compile(r'\bAGPL[ ,]{0,2}v ?3\b|\bAGPL-3\b', re.I))]
MIT_BASE = re.compile(r'Permission\s+is\s+hereby\s+granted,\s+free\s+of\s+charge', re.I | re.S)
MIT_AVISO = re.compile(r'above\s+copyright\s+notice.{0,120}?shall\s+be\s+included', re.I | re.S)


def articulado(txt):
    """Nombra la familia POR EL ARTICULADO cuando el fichero NO se titula."""
    if BSD_BASE.search(txt):
        if BSD_ANUNCIO.search(txt):
            return "BSD-4", "clausula de ANUNCIO presente"
        if BSD_ENDOSO.search(txt):
            return "BSD-3", "clausula de NO ENDOSO presente"
        return "BSD-2", "sin clausula de no endoso ni de anuncio"
    if MIT_BASE.search(txt):
        return ("MIT", "aviso «shall be included»") if MIT_AVISO.search(txt) else \
               ("MIT-0", "sin obligacion de incluir el aviso")
    for nom, pat in GPL_ABREV:
        m = pat.search(txt)
        if m:
            return nom, "abreviatura «%s»" % m.group(0).strip()
    return None, "sigue sin nombre"


# --- controles OBLIGATORIOS: los canonicos de SPDX que el propio corpus trae
def controles():
    casos = []
    for f, esperado in [("spdx_license-list-data__main__text_BSD-3-Clause.txt", "BSD-3")]:
        for d in glob.glob(os.path.join(AQUI, "pasada*_cuerpos")):
            r = os.path.join(d, f)
            if os.path.exists(r):
                casos.append((f, open(r, encoding="utf-8", errors="replace").read(), esperado)); break
    # control NEGATIVO: un NOTICE de Apache no debe sacar familia por articulado
    casos.append(("CONTROL - : NOTICE Apache", V6.CTRL_NOTICE, None))
    # control POSITIVO sintetico: BSD-2 = BSD-3 menos la clausula de no endoso
    casos.append(("CONTROL + : BSD-2 sintetico",
                  "Copyright (c) 2026 X\nAll rights reserved.\n\nRedistribution and use in "
                  "source and binary forms, with or without modification, are permitted "
                  "provided that the following conditions are met:\n1. Redistributions of "
                  "source code must retain the above copyright notice.\n2. Redistributions in "
                  "binary form must reproduce the above copyright notice.", "BSD-2"))
    ok = True
    print("%-52s %-8s %-8s %s" % ("control", "esperado", "medido", "veredicto"))
    for nom, txt, esp in casos:
        got, _ = articulado(txt)
        bien = got == esp
        ok = ok and bien
        print("%-52s %-8s %-8s %s" % (nom[:52], esp, got, "OK" if bien else "🔴 FALLA"))
    print("\nCONTROLES DEL ARTICULADO:", "PASAN" if ok else "🔴 NO PASAN")
    return ok


if __name__ == "__main__":
    if not (V6.autotest() and controles()):
        sys.exit("🔴 controles no pasan")
    print()
    cuerpos = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)):
            cuerpos[f] = os.path.join(d, f)
    residuo = json.load(open(os.path.join(AQUI, "pasada134_tabla.json")))["residuo_v6_lista"]
    print("== RESIDUO de `134-P1` (%d), leido POR ARTICULADO ==" % len(residuo))
    salida, nombrados = {}, 0
    for n in residuo:
        txt = open(cuerpos[n], encoding="utf-8", errors="replace").read()
        fam, por = articulado(txt)
        tiene_bsd = len(re.findall(r'\bBSD\b', txt))
        a = V6.analiza(txt)
        salida[n] = {"familia_articulado": fam, "por": por, "veces_BSD_en_el_texto": tiene_bsd,
                     "verbos": a["verbos"], "bytes": a["bytes"]}
        nombrados += fam is not None
        print("  %-52s -> %-8s (%s) | «BSD» aparece %d veces" % (n[:52], fam, por, tiene_bsd))
    print("\nNOMBRADOS POR ARTICULADO: %d de %d" % (nombrados, len(residuo)))
    # regresion: el articulado NO debe contradecir a quien ya tiene nombre
    contra = []
    for n, r in cuerpos.items():
        txt = open(r, encoding="utf-8", errors="replace").read()
        f6, _ = V6.familia(txt)
        fa, _ = articulado(txt)
        if f6 and fa and not (fa.startswith(f6[:4]) or f6.startswith(fa[:4])):
            contra.append((n, f6, fa))
    print("CONTRADICCIONES articulado vs titulo sobre los %d: %d" % (len(cuerpos), len(contra)))
    for n, a, b in contra[:12]:
        print("   ⚠ %-48s titulo=%-12s articulado=%s" % (n[:48], a, b))
    json.dump({"n_residuo": len(residuo), "nombrados_por_articulado": nombrados,
               "detalle": salida, "contradicciones": contra},
              open(os.path.join(AQUI, "pasada134_articulado.json"), "w"),
              ensure_ascii=False, indent=1)
