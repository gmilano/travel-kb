# -*- coding: utf-8 -*-
"""lector_v4_151 -- resuelve la FAMILIA en la VENTANA DE LA FRASE, aceptando abreviaturas.

Nominacion 1 de la 150 (`Patron 336`, `150-P2`). v3 localiza la frase de concesion por
OFFSET MAS BAJO y eso se conserva entero. Lo que v4 agrega:

 1. FRASES GENERICAS DE CONCESION, que no traen familia pegada. La mas importante es la
    GNU: "This program is free software: you can redistribute it and/or modify it under
    the terms of the ...". v3 NO la tiene: solo tiene los NOMBRES completos de las
    licencias GNU. Por eso `openimis/openimis-fe_js` -- cuyo cuerpo dice "GNU AGPL v3
    License", abreviado, y nunca "Affero General Public License" -- salia SIN_FAMILIA.
 2. RESOLUCION DE FAMILIA EN VENTANA de +-300 caracteres alrededor del match, con
    ABREVIATURAS: `AGPL v3`, `AGPL-3.0`, `LGPL v3.0`, `GPL v2`, `Apache 2`, `BSD-3`.
    El orden de FAMILIAS SI decide, y por una razon: "AGPL" CONTIENE "GPL". Se prueba
    de mas especifico a menos.
 3. Salida MULTI-FAMILIA `[(familia, ambito)]` (nominacion 2, `150-D3`, `Patron 339`),
    porque un fichero puede CONCEDER DOS VECES con ambitos distintos.
"""
import re, sys, os

# --- frases que CONCEDEN. (familia_fija_o_None, regex) ---
# familia None => la familia se resuelve en la VENTANA. Esa es la regla nueva.
CONCESIONES = [
 ("MIT",   r"Permission is hereby granted,\s*free of charge,\s*to any person obtaining a copy"),
 ("MIT",   r"Permission is hereby granted,\s*free of charge,\s*to any person\s+obtaining"),
 ("ISC",   r"Permission to use,\s*copy,\s*modify,?\s*and/?or\s*distribute this software for any purpose"),
 ("BSD",   r"Redistribution and use in source and binary forms,?\s*(?:with or without modification,?)?\s*are permitted"),
 ("BSD",   r"Redistribution and use of this software.{0,80}are permitted"),
 # --- 151-P1: LA FRASE GNU GENERICA. Sin familia: la decide la ventana. ---
 (None,    r"(?:This (?:program|library|software)|It) is free software[:;,]?\s*you can redistribute it and/?or modify"),
 (None,    r"is free software[:;,]?\s*you can redistribute it and/?or modify it under the terms of the"),
 (None,    r"[Ll]icensed under the terms of the"),
 (None,    r"[Rr]eleased under the terms of the"),
 ("Apache-2.0", r"Apache License,?\s*\n?\s*Version 2\.0"),
 ("Apache-2.0", r"Licensed under the Apache License,\s*Version 2\.0"),
 ("Apache-2.0", r"each Contributor hereby grants to You a perpetual,\s*worldwide,\s*non-exclusive"),
 ("AGPL",  r"GNU AFFERO GENERAL PUBLIC LICENSE"),
 ("AGPL",  r"GNU Affero General Public License"),
 ("LGPL",  r"GNU LESSER GENERAL PUBLIC LICENSE"),
 ("LGPL",  r"GNU Lesser General Public License"),
 ("GPL",   r"GNU GENERAL PUBLIC LICENSE"),
 ("GPL",   r"GNU General Public License"),
 ("MPL-2.0", r"Mozilla Public License,?\s*(?:Version\s*)?2\.0"),
 ("MPL",   r"Mozilla Public License"),
 ("EPL",   r"Eclipse Public License"),
 ("OSL",   r"Open Software License"),
 ("AFL",   r"Academic Free License"),
 ("CDDL",  r"COMMON DEVELOPMENT AND DISTRIBUTION LICENSE"),
 ("CDDL",  r"Common Development and Distribution License"),
 ("Unlicense", r"This is free and unencumbered software released into the public domain"),
 ("CC0",   r"CC0 1\.0 Universal"),
 ("CC",    r"Creative Commons Attribution"),
 ("CC",    r"Creative Commons Attribuzione"),      # 151: el cuerpo real esta en ITALIANO
 ("CC",    r"Creative Commons Legal Code"),
 ("CC",    r"creativecommons\.org/licenses"),
 ("ODbL",  r"Open Database License"),
 ("EUPL",  r"European Union Public Licence"),
 ("Etalab-2.0", r"Etalab[- ]?2\.0"),               # 151: familia NUEVA, del Estado frances
 ("SSPL",  r"Server Side Public License"),
 ("BSL",   r"Business Source License"),
 ("BSL",   r"Sustainable Use License"),
 ("Elastic", r"Elastic License"),
 ("PolyForm", r"PolyForm \w+"),
 ("Zlib",  r"This software is provided 'as-is',\s*without any express or implied\s*warranty"),
 ("WTFPL", r"DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE"),
 ("BSD",   r"Permission to use,\s*copy,\s*modify,\s*and distribute this software and its\s*documentation"),
]

# --- familias reconocibles DENTRO de la ventana. EL ORDEN DECIDE: "AGPL" contiene "GPL". ---
FAMILIAS_VENTANA = [
 ("AGPL-3.0",  r"\bAGPL[-\s]?v?\.?\s?3(\.0)?\b|\bAffero\b"),
 ("LGPL-2.1",  r"\bLGPL[-\s]?v?\.?\s?2\.1\b"),
 ("LGPL-3.0",  r"\bLGPL[-\s]?v?\.?\s?3(\.0)?\b"),
 ("LGPL",      r"\bLGPL\b|\bLesser General Public\b"),
 ("GPL-3.0",   r"\bGPL[-\s]?v?\.?\s?3(\.0)?\b"),
 ("GPL-2.0",   r"\bGPL[-\s]?v?\.?\s?2(\.0)?\b"),
 ("GPL",       r"\bGPL\b|\bGeneral Public License\b"),
 ("Apache-2.0",r"\bApache(\s+License)?[,\s]*v?\.?\s?2(\.0)?\b"),
 ("BSD-3-Clause", r"\bBSD[-\s]?3([-\s]Clause)?\b"),
 ("BSD-2-Clause", r"\bBSD[-\s]?2([-\s]Clause)?\b"),
 ("MPL-2.0",   r"\bMPL[-\s]?v?\.?\s?2(\.0)?\b"),
 ("EPL-2.0",   r"\bEPL[-\s]?v?\.?\s?2(\.0)?\b"),
 ("EUPL",      r"\bEUPL\b"),
 ("Etalab-2.0",r"\bEtalab[-\s]?2\.0\b"),
 ("CC-BY-4.0", r"\bCC[-\s]?BY[-\s]?4\.0\b"),
 ("MIT",       r"\bMIT\b"),
 ("ISC",       r"\bISC\b"),
]

RESERVA = [
 r"No permission is granted", r"[Nn]ot granted",
 r"All [Rr]ights [Rr]eserved", r"Todos os direitos reservados",
 r"Todos los derechos reservados", r"N[\u00e3a]o [\u00e9e] concedida permiss[\u00e3a]o",
 r"No se concede permiso", r"[Pp]roprietary", r"Terms of Use",
 r"Tutti i diritti riservati",
]

VENTANA = 300   # +-300 caracteres: es la cifra que la nominacion 1 sello.

def _familia_en_ventana(txt, pos):
    ini = max(0, pos - VENTANA); fin = min(len(txt), pos + VENTANA)
    w = txt[ini:fin]
    for fam, rx in FAMILIAS_VENTANA:
        if re.search(rx, w):
            return fam
    return None

def _gpl_version(txt, pos):
    v = txt[max(0, pos-200):pos+2000]
    if re.search(r"version\s*2\.1|v2\.1", v, re.I): return "-2.1"
    if re.search(r"version\s*3(\.0)?\b|v3(\.0)?\b", v, re.I): return "-3.0"
    if re.search(r"version\s*2(\.0)?\b|v2(\.0)?\b", v, re.I): return "-2.0"
    return ""

def _bsd_clauses(raw):
    if re.search(r"Neither the name", raw): return "BSD-3-Clause"
    if re.search(r"^\s*3\.", raw, re.M): return "BSD-3-Clause"
    if re.search(r"Redistributions in binary form", raw): return "BSD-2-Clause"
    return "BSD (1 condicion)"

def _cc_variant(txt, pos):
    w = txt[pos:pos+600]
    # 151-D6: EL DEFECTO MAS GRAVE DE ESTA PASADA. "Creative Commons Legal Code" NO es una
    # frase que CONCEDA: es el BANNER con el que abren TODOS los ficheros de Creative Commons,
    # CC0 y CC-BY por igual. Con la regla estrella de v3 -- gana el OFFSET MAS BAJO -- el banner
    # del offset 0 le gana SIEMPRE al nombre real de la licencia, que esta 28 bytes mas abajo.
    # Resultado medido: `mak4lab/aphis-pet-travel-data` es CC0-1.0 ("CC0 1.0 Universal" @28,
    # y "Creative Commons Attribution" NO APARECE en el fichero) y el lector devolvia CC-BY.
    # 🔴 Y el dano no era una celda mal leida: era una INSTRUCCION DE EDICION para cambiar una
    # celda CORRECTA (`CC0`) por una INCORRECTA (`CC-BY`) -- y CC0 no obliga a atribuir y CC-BY si.
    # La regla del offset mas bajo es correcta entre GRANTS y toxica cuando el vocabulario
    # contiene un BANNER. Se resuelve CC0 antes que cualquier variante de atribucion.
    if re.search(r"CC0 1\.0 Universal", w, re.I): return "CC0"
    nc = bool(re.search(r"NonCommercial|Non-?Commercial|/by-nc", w, re.I))
    nd = bool(re.search(r"NoDerivat|/by-nd|by-nc-nd", w, re.I))
    sa = bool(re.search(r"ShareAlike|Share-?Alike|-sa", w, re.I))
    ver = "4.0" if "4.0" in w else ("3.0" if "3.0" in w else "")
    tag = "CC-BY"
    if nc: tag += "-NC"
    if nd: tag += "-ND"
    if sa and not nd: tag += "-SA"
    return tag + ("-" + ver if ver else "")

def _leer(path):
    try:
        return open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return None

def fam_of_v4(path):
    """(familia, offset, evidencia) -- UNA familia, la de offset mas bajo. Para 151-P1."""
    raw = _leer(path)
    if raw is None:
        return ("NINGUNA", -1, "sin cuerpo")
    txt = re.sub(r"\s+", " ", raw)
    best = None
    for fam, rx in CONCESIONES:
        m = re.search(rx, txt)
        if m and (best is None or m.start() < best[1]):
            best = (fam, m.start(), m.group(0)[:60])
    if best is not None:
        fam, pos, ev = best
        if fam is None:                                  # <-- la regla nueva
            fam = _familia_en_ventana(txt, pos) or "SIN_FAMILIA (frase sin familia en ventana)"
            # 151-D3: la via de VENTANA se saltaba la resolucion de VERSION, porque
            # _gpl_version solo corria en la via de NOMBRE COMPLETO. Resultado: dos cuerpos
            # que v3 daba como GPL-3.0 salieron como GPL a secas -- y 150-D4 ya dicto que
            # una familia SIN VERSION es una celda A MEDIAS. Los controles NO lo atraparon
            # porque NINGUNO tenia un cuerpo GPL con el nombre completo escrito.
            if fam in ("GPL", "LGPL", "AGPL") or fam == "LGPL":
                fam = fam + (_gpl_version(txt, pos) or ("-3.0" if fam == "AGPL" else ""))
        elif fam in ("GPL", "LGPL", "AGPL"):
            fam = fam + (_gpl_version(txt, pos) or ("-3.0" if fam == "AGPL" else ""))
        elif fam == "BSD":
            fam = _bsd_clauses(raw)
        elif fam == "CC":
            fam = _cc_variant(txt, pos)
        return (fam, pos, ev)
    for rx in RESERVA:
        m = re.search(rx, txt)
        if m:
            return ("SIN-CONCESION (reservados)", m.start(), m.group(0)[:60])
    return ("SIN_FAMILIA", -1, txt[:60])

# --- 151-P2: salida MULTI-FAMILIA [(familia, ambito)] ---
AMBITO = [
  r"\(\s*(?:cartella|carpeta|folder|directory)\s+([^)]{1,60})\)",
  r"\]\(\.?/([A-Za-z0-9_./-]{1,40})\)",
  r"\b(?:in|en|under|sotto)\s+(\./[A-Za-z0-9_./-]{1,40})",
]

def familias_v4(path):
    """Devuelve [(familia, ambito)] -- una entrada por CONCESION CON AMBITO PROPIO."""
    raw = _leer(path)
    if raw is None: return []
    salida, vistos = [], set()
    # 151-D4: SEXTO instrumento de la flota con el MISMO defecto de MODO DE COINCIDENCIA.
    # Se recorria por LINEA, pero la UNIDAD DE SIGNIFICADO es la DECLARACION, y en
    # `green-claims-it` la declaracion ocupa DOS lineas: el AMBITO ("Tutto il resto
    # (SKILL.md, references/, assets/...)") en la primera y la FAMILIA ("Creative Commons
    # Attribuzione 4.0 (CC BY 4.0)") en la segunda. Una linea sola no contiene nunca las dos,
    # asi que el lector devolvia 1 de 2 y la mitad que perdia era la del CONTENIDO -- la
    # mitad con obligacion de ATRIBUCION. Se agrupa en BLOQUES antes de buscar.
    bloques, actual = [], []
    for ln in raw.splitlines():
        if re.match(r"^\s*\d+\.\s", ln) or re.match(r"^#{1,6}\s", ln):
            if actual: bloques.append("\n".join(actual))
            actual = [ln]
        elif not ln.strip():
            if actual: bloques.append("\n".join(actual)); actual = []
        else:
            actual.append(ln)
    if actual: bloques.append("\n".join(actual))
    for ln in bloques:
        if not ln.strip(): continue
        fam = None
        for f, rx in FAMILIAS_VENTANA:
            if re.search(rx, ln): fam = f; break
        if fam is None: continue
        amb = None
        for rx in AMBITO:
            m = re.search(rx, ln)
            if m: amb = m.group(1).strip(); break
        if amb is None:
            m = re.search(r"^\s*\d+\.\s*([^:\n]{1,90}):", ln, re.M)
            if m: amb = m.group(1).strip()
        if amb is None: continue
        k = (fam, amb)
        if k not in vistos:
            vistos.add(k); salida.append(k)
    if salida: return salida
    fam, off, ev = fam_of_v4(path)
    return [(fam, "todo el repositorio")] if off != -1 or fam == "NINGUNA" else [(fam, "-")]

ABIERTOS = [0]

if __name__ == "__main__":
    modo = sys.argv[2] if len(sys.argv) > 2 else "uno"
    for line in open(sys.argv[1]):
        slug, br, sp, size = line.rstrip("\n").split("\t")[:4]
        p = None
        for cand in (slug.replace("/", "_"), slug.replace("/", "__")):
            q = os.path.join(sys.argv[3] if len(sys.argv) > 3 else "cuerpos", cand)
            if os.path.exists(q): p = q; break
        if br == "-" or p is None:
            print("\t".join([slug, br, sp, size, "NINGUNA", "-1", ""])); continue
        ABIERTOS[0] += 1
        if modo == "multi":
            fs = familias_v4(p)
            print("\t".join([slug, br, sp, size, "|".join("%s@%s" % (a, b) for a, b in fs), str(len(fs))]))
        else:
            fam, off, ev = fam_of_v4(p)
            print("\t".join([slug, br, sp, size, fam, str(off), ev]))
    sys.stderr.write("CUERPOS ABIERTOS: %d\n" % ABIERTOS[0])
