#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v3 -- pasada 127 (travel). IMPLEMENTA la regla del VERBO.

`Patrón 243` (pasada 126) dejo la regla ENUNCIADA y SIN IMPLEMENTAR:

    una concesion se reconoce por el VERBO QUE OTORGA, no por el titulo ni por el tamano.

v2 resolvia por LINEA DE TITULO y caia en la trampa que la 126 midio: un `NOTICE` de
Apache nombra la familia, pesa 2 KB y NO OTORGA NADA -- solo REMITE.

v3 separa DOS preguntas que v2 confundia en una:
  1. QUE FAMILIA nombra el fichero          -> familia()  (igual que v2, re.I)
  2. OTORGA el fichero esa familia?         -> concede()  (NUEVO: el verbo)

Un fichero puede nombrar Apache-2.0 y NO conceder. Eso no es un fallo del
clasificador: es el estado real del fichero, y v2 no podia expresarlo.

🔴 CONTROLES OBLIGATORIOS de la nominacion 1, en la misma tabla:
   - un MIT integro CONCEDE
   - un `NOTICE` de Apache NO CONCEDE
Se corren en --autotest y la salida los imprime SIEMPRE.
"""
import subprocess, sys, json, re

# ---------------------------------------------------------------- familias
TITULO = [
 ("EPL-2.0", r'Eclipse Public License\s*-?\s*v?\s*2\.0'),
 ("EUPL-1.2", r'EUROPEAN UNION PUBLIC LICEN[CS]E\s*v?\.?\s*1\.2'),
 ("OSL-3.0", r'Open Software License'),
 ("AFL-3.0", r'Academic Free License'),
 ("MPL-2.0", r'Mozilla Public License\s*,?\s*v(ersion)?\.?\s*2\.0'),
 ("LGPL-3.0", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("LGPL-2.1", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 2\.1'),
 ("LGPL", r'GNU LESSER GENERAL PUBLIC LICENSE|GNU LIBRARY GENERAL PUBLIC LICENSE'),
 ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'),
 ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("GPL-2.0", r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 2'),
 ("GPL", r'GNU GENERAL PUBLIC LICENSE'),
 ("Apache-2.0", r'Apache Licen[cs]e.{0,40}Version 2\.0|Apache-2\.0'),
 ("MIT", r'\bMIT Licen[cs]e\b'),
 ("BSD-3", r'BSD 3-Clause'), ("BSD-2", r'BSD 2-Clause'),
 ("ISC", r'\bISC Licen[cs]e\b'),
 ("CC-BY-SA-4.0", r'Attribution-ShareAlike 4\.0'),
 ("CC-BY-4.0", r'Attribution 4\.0'),
 ("CC0", r'CC0 1\.0'), ("ODbL", r'Open Database License'),
 ("Unlicense", r'\bThe Unlicense\b'),
 ("BUSL", r'Business Source License'), ("Elastic", r'Elastic License'),
]

# ------------------------------------------------- el VERBO que OTORGA
# Primera persona del otorgante. Cada entrada DEBE ser articulado operativo,
# no una mencion de la familia.
VERBO_OTORGA = [
 ("MIT/ISC: «Permission is hereby granted»", r'Permission is hereby granted'),
 ("ISC: «Permission to use, copy, modify»",  r'Permission to use, copy, modify'),
 ("BSD: «Redistribution and use … are permitted»",
  r'Redistribution and use in source and binary forms.{0,200}?are permitted'),
 ("Apache §2: «each Contributor (hereby) grants»",
  r'(each )?Contributor (hereby )?grants to You|(hereby )?grants to You a perpetual'),
 ("GPL/AGPL/LGPL: articulado operativo",
  r'TERMS AND CONDITIONS FOR COPYING|You may copy and distribute verbatim|'
  r'Each licensee is addressed as|You may convey|TERMS AND CONDITIONS\s*$'),
 ("OSL/AFL: «Licensor (hereby) grants You»", r'Licensor (hereby )?grants You'),
 ("Unlicense: dedicacion al dominio publico",
  r'free and unencumbered software released into the public domain'),
 ("CC: «Licensor hereby grants You»",
  r'Licensor hereby grants You a worldwide, royalty-free'),
 ("MPL: «hereby granted … by each Contributor»",
  r'hereby granted.{0,80}by each Contributor|Each Contributor hereby grants'),
 ("EUPL: «hereby grants … a worldwide, royalty-free»",
  r'hereby grants (You|the Licensee).{0,60}(worldwide|royalty-free)'),
]

# ---------------------------- el PUNTERO que solo REMITE (no otorga)
PUNTERO = [
 ("«You may obtain a copy of the License at»", r'You may obtain a copy of the Licen[cs]e at'),
 ("«except in compliance with the License»",   r'except in compliance with the Licen[cs]e'),
 ("«is licensed under the …»",   r'\bis licen[cs]ed under\b'),
 ("«under the terms of the GNU …»", r'under the terms of the GNU'),
 ("«See the LICENSE file»", r'[Ss]ee the (`)?(LICEN[CS]E|COPYING)'),
]

NIEGA = [
 ("plantilla de GitHub (YEAR/COPYRIGHT HOLDER)", r'^\s*(YEAR|COPYRIGHT HOLDER)\s*:'),
 ("«All rights reserved» sin verbo", r'All rights reserved'),
 ("«Proprietary»", r'\bProprietary\b'),
]


def familia(txt):
    """QUE familia NOMBRA el fichero. Insensible a caja (re.I), como v2."""
    cab = " \u00b7 ".join([l.strip() for l in txt.splitlines() if l.strip()][:5])
    for nom, pat in TITULO:
        if re.search(pat, cab, re.I):
            return nom, "TITULO"
    for nom, pat in TITULO:
        if re.search(pat, txt[:8000], re.I):
            return nom, "CUERPO"
    return None, "NINGUNO"


def concede(txt):
    """OTORGA el fichero? Devuelve (bool, verbos, punteros, negaciones).

    🔑 La regla de `Patrón 243`: la presencia de un VERBO DE OTORGAMIENTO manda.
    Un puntero NO resta si hay verbo (la Apache-2.0 integra contiene AMBOS: su
    apendice trae «You may obtain a copy», y su §2 trae «hereby grants»).
    """
    v = [n for n, p in VERBO_OTORGA if re.search(p, txt, re.M)]
    q = [n for n, p in PUNTERO if re.search(p, txt, re.M)]
    g = [n for n, p in NIEGA if re.search(p, txt, re.M)]
    return bool(v), v, q, g   # v = TODOS los verbos, no el primero (127-D2)


def analiza(txt):
    fam, via = familia(txt)
    ok, v, q, g = concede(txt)
    return {"familia_NOMBRADA": fam, "via_familia": via,
            "CONCEDE": ok, "verbos": v, "punteros": q, "niegan": g,
            "AGREGA_terceros": len(v) > 1,
            "bytes": len(txt.encode()),
            "titulo": " \u00b7 ".join(
                [l.strip() for l in txt.splitlines() if l.strip()][:2])[:120]}


def raw(slug, rama, ruta):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, ruta)
    r = subprocess.run(["curl", "-s", "-m", "25", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True)
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2:
        return None, "SIN_RESPUESTA"
    cuerpo, code = p[0], p[1].strip()
    if code != "200":
        return None, code
    return cuerpo, "200"


# --------------------------------------------------------------- controles
CTRL_MIT = """MIT License

Copyright (c) 2026 Control

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction."""

CTRL_NOTICE = """Mustangproject
Copyright 2014 Jochen Staerk

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0"""


def autotest():
    a = analiza(CTRL_MIT)
    b = analiza(CTRL_NOTICE)
    filas = [("CONTROL + : MIT integro", a, True), ("CONTROL - : NOTICE Apache", b, False)]
    ok = True
    print("%-28s %-12s %-9s %s" % ("control", "familia", "CONCEDE", "veredicto"))
    for nom, r, esperado in filas:
        bien = r["CONCEDE"] == esperado
        ok = ok and bien
        print("%-28s %-12s %-9s %s" % (nom, r["familia_NOMBRADA"], r["CONCEDE"],
                                       "OK" if bien else "🔴 FALLA"))
    print("\nLOS DOS CONTROLES:", "PASAN" if ok else "🔴 NO PASAN -- no se publica nada")
    return ok


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        sys.exit(0 if autotest() else 1)
    if not autotest():
        sys.exit("controles no pasan")
    print()
    out = {}
    for arg in sys.argv[1:]:
        slug, rama, ruta = arg.split("|")
        cuerpo, code = raw(slug, rama, ruta)
        out["%s@%s/%s" % (slug, rama, ruta)] = (
            {"http": code} if cuerpo is None else dict(analiza(cuerpo), http=code))
    print(json.dumps(out, ensure_ascii=False, indent=1))
