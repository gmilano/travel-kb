# -*- coding: utf-8 -*-
"""lector_v3_150 — clasifica por FRASE DE CONCESION, no por NOMBRE.
Tres reglas que lector_v2_148 no tiene (ver sobre sellado, 150-P1):
 1. gana la frase de concesion con el OFFSET DE BYTE MAS BAJO (no el orden del bucle).
 2. las clausulas de RESERVA solo producen SIN-CONCESION si no hay NINGUNA concesion en el cuerpo.
 3. Creative Commons se resuelve a su VARIANTE (NC / ND / SA / BY).
Vocabulario ampliado con EPL, OSL, AFL, CDDL (150-P4).
"""
import re, sys, os

# (familia, regex de la FRASE que CONCEDE). El orden de esta lista NO decide nada:
# decide el offset del match. Esa es la regla 1.
CONCESIONES = [
 ("MIT",        r"Permission is hereby granted,\s*free of charge,\s*to any person obtaining a copy"),
 ("MIT",        r"Permission is hereby granted,\s*free of charge,\s*to any person\s+obtaining"),
 ("ISC",        r"Permission to use,\s*copy,\s*modify,?\s*and/?or\s*distribute this software for any purpose"),
 ("BSD",        r"Redistribution and use in source and binary forms,?\s*(?:with or without modification,?)?\s*are permitted"),
 ("BSD",        r"Redistribution and use of this software.{0,80}are permitted"),
 ("Apache-2.0", r"Apache License,?\s*\n?\s*Version 2\.0"),
 ("Apache-2.0", r"Licensed under the Apache License,\s*Version 2\.0"),
 ("Apache-2.0", r"each Contributor hereby grants to You a perpetual,\s*worldwide,\s*non-exclusive"),
 ("AGPL-3.0",   r"GNU AFFERO GENERAL PUBLIC LICENSE"),
 ("AGPL-3.0",   r"GNU Affero General Public License"),
 ("LGPL",       r"GNU LESSER GENERAL PUBLIC LICENSE"),
 ("LGPL",       r"GNU Lesser General Public License"),
 ("GPL",        r"GNU GENERAL PUBLIC LICENSE"),
 ("GPL",        r"GNU General Public License"),
 ("MPL-2.0",    r"Mozilla Public License,?\s*(?:Version\s*)?2\.0"),
 ("MPL",        r"Mozilla Public License"),
 ("EPL",        r"Eclipse Public License"),
 ("OSL",        r"Open Software License"),
 ("AFL",        r"Academic Free License"),
 ("CDDL",       r"COMMON DEVELOPMENT AND DISTRIBUTION LICENSE"),
 ("CDDL",       r"Common Development and Distribution License"),
 ("Unlicense",  r"This is free and unencumbered software released into the public domain"),
 ("CC0",        r"CC0 1\.0 Universal"),
 ("CC",         r"Creative Commons Attribution"),
 ("CC",         r"Creative Commons Legal Code"),
 ("CC",         r"creativecommons\.org/licenses"),
 ("ODbL",       r"Open Database License"),
 ("EUPL",       r"European Union Public Licence"),
 ("SSPL",       r"Server Side Public License"),
 ("BSL",        r"Business Source License"),
 ("BSL",        r"Sustainable Use License"),
 ("Elastic",    r"Elastic License"),
 ("PolyForm",   r"PolyForm \w+"),
 ("Zlib",       r"This software is provided 'as-is',\s*without any express or implied\s*warranty"),
 ("WTFPL",      r"DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE"),
 ("BSD",        r"Permission to use,\s*copy,\s*modify,\s*and distribute this software and its\s*documentation"),
]

RESERVA = [
 r"No permission is granted", r"[Nn]ot granted",
 r"All [Rr]ights [Rr]eserved", r"Todos os direitos reservados",
 r"Todos los derechos reservados", r"N[ãa]o [ée] concedida permiss[ãa]o",
 r"No se concede permiso", r"[Pp]roprietary", r"Terms of Use",
]

def _gpl_version(txt, pos):
    """150-D4: el corpus escribe la version en MINUSCULA ('either version 3 of the License')
    y en forma abreviada ('GNU Lesser General Public License v3.0'). Un matcher literal con
    'Version 3' las pierde las dos y devuelve la familia SIN version -- que en un catalogo de
    licencias es una celda a medias. Tercer defecto de MODO DE COINCIDENCIA de esta pasada."""
    v = txt[max(0,pos-200):pos+2000]
    if re.search(r"version\s*2\.1|v2\.1", v, re.I): return "-2.1"
    if re.search(r"version\s*3(\.0)?\b|v3(\.0)?\b", v, re.I): return "-3.0"
    if re.search(r"version\s*2(\.0)?\b|v2(\.0)?\b", v, re.I): return "-2.0"
    return ""

def _bsd_clauses(raw):
    if re.search(r"Neither the name", raw): return "BSD-3-Clause"
    if re.search(r"^\s*3\.", raw, re.M): return "BSD-3-Clause"
    if re.search(r"Redistributions in binary form", raw): return "BSD-2-Clause"
    # python-metar sirve UNA sola condicion: no es 2-Clause ni 3-Clause. Se dice, no se inventa.
    return "BSD (1 condicion)"

def _cc_variant(txt, pos):
    w = txt[pos:pos+600]
    nc = bool(re.search(r"NonCommercial|Non-?Commercial|/by-nc", w, re.I))
    nd = bool(re.search(r"NoDerivat|/by-nd|by-nc-nd", w, re.I))
    sa = bool(re.search(r"ShareAlike|Share-?Alike|-sa", w, re.I))
    ver = "4.0" if "4.0" in w else ("3.0" if "3.0" in w else "")
    tag = "CC-BY"
    if nc: tag += "-NC"
    if nd: tag += "-ND"
    if sa and not nd: tag += "-SA"
    return tag + ("-" + ver if ver else "")

def fam_of_v3(path):
    """Devuelve (familia, offset, evidencia).
    150-D2: las frases de concesion vienen PARTIDAS POR SALTO DE LINEA en el fichero real
    ('...binary forms, with or without\nmodification, are permitted...'). Buscar sobre el texto
    crudo hace fallar el detector de concesion y entonces gana la clausula de reserva
    -- el error INVERSO, el peligroso. Se normaliza el espacio en blanco ANTES de buscar.
    Los offsets son sobre el texto normalizado; las heuristicas de version y de clausulas
    siguen leyendo el texto CRUDO, que es donde vive la estructura de lineas."""
    try:
        raw = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ("NINGUNA", -1, "sin cuerpo")
    txt = re.sub(r"\s+", " ", raw)
    best = None
    for fam, rx in CONCESIONES:
        m = re.search(rx, txt)
        if m and (best is None or m.start() < best[1]):
            best = (fam, m.start(), m.group(0)[:60].replace("\n", " "))
    if best is not None:
        fam, pos, ev = best
        if fam in ("GPL", "LGPL", "AGPL-3.0"):
            base = {"GPL": "GPL", "LGPL": "LGPL", "AGPL-3.0": "AGPL"}[fam]
            fam = base + (_gpl_version(txt, pos) or ("-3.0" if base == "AGPL" else ""))
        elif fam == "BSD":
            fam = _bsd_clauses(raw)
        elif fam == "CC":
            fam = _cc_variant(txt, pos)
        return (fam, pos, ev)
    for rx in RESERVA:
        m = re.search(rx, txt)
        if m:
            return ("SIN-CONCESION (reservados)", m.start(), m.group(0)[:60])
    return ("SIN_FAMILIA", -1, txt[:60].replace("\n", " "))

ABIERTOS = [0]

if __name__ == "__main__":
    for line in open(sys.argv[1]):
        slug, br, sp, size = line.rstrip("\n").split("\t")[:4]
        # 150-D1: el cacheador nombro con tr '/' '__', que traduce CARACTERES y da UN solo '_'.
        # Se resuelven las DOS convenciones y se CUENTA cuantos cuerpos se abren de verdad.
        p = None
        for cand in (slug.replace("/", "_"), slug.replace("/", "__")):
            q = os.path.join("cuerpos", cand)
            if os.path.exists(q): p = q; break
        if br == "-" or p is None:
            print("\t".join([slug, br, sp, size, "NINGUNA", "-1", ""])); continue
        ABIERTOS[0] += 1
        fam, off, ev = fam_of_v3(p)
        print("\t".join([slug, br, sp, size, fam, str(off), ev]))
    # GUARDA OBLIGATORIA (150-D1): un lector que no abre ningun fichero devuelve NINGUNA
    # en todo y se parece exactamente a una poblacion sin licencia.
    sys.stderr.write("CUERPOS ABIERTOS: %d\n" % ABIERTOS[0])
    if ABIERTOS[0] != len([1 for _ in open(sys.argv[1]) if _.split("\t")[1] != "-"]):
        sys.stderr.write("ALERTA: no coincide con las filas con rama registrada\n")
