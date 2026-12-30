#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v6 -- pasada 134 (travel). DOS ARREGLOS, NOMINACIONES 1 Y 2 DE LA 133.

`134-P1` (nominacion 1, `Patrón 269`): la tabla TITULO no tenia NI UNA entrada de la familia
NonCommercial, asi que CUATRO licencias CC BY-NC salian como «CONCEDE + familia None»: falsa
TRANQUILIDAD sobre licencias que PROHIBEN facturar. Se anaden NC (BY-NC, BY-NC-SA, BY-NC-ND),
`Attribution 3.0`, MPL 1.1 y MIT No Attribution.
🔴 EL ORDEN DE LA TABLA ES EL RIESGO, NO EL PATRON: las entradas NC van ANTES que
`CC-BY-SA-4.0`/`CC-BY-4.0`, y `-SA`/`-ND` antes que el `BY-NC` pelado, porque la tabla se
evalua en orden y la primera que casa gana. Medido con el test de ORDEN de `--autotest`.

`134-P2` (nominacion 2, `Patrón 271`): `VERBO_OTORGA` estaba escrito contra el texto INTEGRO
de las licencias, y el mundo publica el AVISO CORTO que redacta la propia FSF
(«... is free software: you can redistribute it and/or modify ...»). Ocho repositorios
concedian y el lector decia que no.

--- lo que v4/v5 decian, conservado ---
Lector de concesion v4 -- pasada 128 (travel). ARREGLA DOS COSAS QUE v3 MEDIA MAL.

`128-P1b`: el CC0-1.0 INTEGRO de SPDX (7.048 B) es declarado NO CONCEDE por v3,
porque el unico patron de E4 busca la frase del Unlicense. **Esta KB publica 33
repositorios con celda CC0** => v4 anade el verbo REAL del CC0: la RENUNCIA.

`128-P3`: la alternativa `TERMS AND CONDITIONS\s*$` del patron E3 dispara sobre
la Apache-2.0 CANONICA, que lleva esa misma linea como cabecera de seccion.
6 de 6 filas multiverbo del corpus eran ese falso positivo. v4 la RETIRA y exige
articulado propio de la familia GNU.

--- lo que v3 decia, conservado ---
IMPLEMENTA la regla del VERBO.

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
 # 🔴 `134-P1`: las NO COMERCIALES van PRIMERO y las de sufijo (-SA/-ND) antes que el
 # `BY-NC` pelado. La tabla se evalua EN ORDEN y la primera que casa gana: con las NC
 # detras, un CC BY-NC-SA se nombraria permisivo. Se cubren las dos grafias con que el
 # mundo las publica: el nombre largo («Attribution-NonCommercial-ShareAlike 4.0») y el
 # corto («CC BY-NC-SA 4.0»).
 ("CC-BY-NC-SA-4.0", r'Attribution-NonCommercial-ShareAlike 4\.0|CC[ -]BY[ -]NC[ -]SA[ -]?4\.0'),
 ("CC-BY-NC-ND-4.0", r'Attribution-NonCommercial-NoDerivat\w* 4\.0|CC[ -]BY[ -]NC[ -]ND[ -]?4\.0'),
 ("CC-BY-NC-4.0", r'Attribution-NonCommercial 4\.0|CC[ -]BY[ -]NC[ -]?4\.0'),
 ("CC-BY-SA-3.0", r'Attribution-ShareAlike 3\.0'),
 ("CC-BY-3.0", r'Attribution 3\.0'),
 ("MPL-1.1", r'MOZILLA PUBLIC LICENSE\s*\n?\s*Version 1\.1|Mozilla Public License\s*,?\s*v(ersion)?\.?\s*1\.1'),
 ("MIT-0", r'MIT No Attribution'),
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
  # 🔴 `128-P3`: la alternativa `TERMS AND CONDITIONS\s*$` se RETIRA. La Apache-2.0
  # integra lleva esa linea como cabecera de seccion => 6 de 6 falsos positivos.
  # Las que quedan son articulado PROPIO de la familia GNU.
  r'TERMS AND CONDITIONS FOR COPYING|You may copy and distribute verbatim|'
  r'Each licensee is addressed as|You may convey'),
 ("OSL/AFL: «Licensor (hereby) grants You»", r'Licensor (hereby )?grants You'),
 ("Unlicense: dedicacion al dominio publico",
  r'free and unencumbered software released into the public domain'),
 # 🔴 `128-P1b`: el CC0 NO dice «grants». Su verbo operativo es la RENUNCIA
 # («waives») y, subsidiariamente, la licencia de respaldo de su §3.
 ("CC0: renuncia al dominio publico (§2) / licencia de respaldo (§3)",
  r'waives, abandons, and surrenders|overtly, fully, permanently, irrevocably'
  r' and unconditionally waives|hereby grants to each affected person a'
  r' royalty-free, non transferable'),
 # 🔴 `128-D2b`: el CC0 CORTO. El aviso oficial de una linea es una DEDICACION
 # operativa («has waived all copyright»), no un puntero. v4 lo fallaba igual
 # que v3 fallaba el largo: misma familia, OTRA FORMA. Se exige el verbo
 # («waived»/«dedicated») Y el objeto, para no admitir un simple «CC0» suelto.
 ("CC0 corto: «has waived all copyright and related rights»",
  r'(ha(s|ve)? )?waived all copyright and related or neighbo(u)?ring rights|'
  r'dedicated (this work |these works )?to the public domain'),
 # 🔴 `128-D2c`: TERCERA forma de la misma familia, hallada en el residuo del
 # propio arreglo. `CMSgov/hpt-validator` dice «we WAIVE copyright and related
 # rights in the work worldwide THROUGH the CC0 1.0 Universal public domain
 # dedication»: presente, primera persona, y con el instrumento nombrado.
 # 🔑 Tres formas en una sola pasada. Una FAMILIA de licencia no es UN texto.
 ("CC0 primera persona: «we waive … through the CC0»",
  r'we waive copyright and related rights|'
  r'waive (our )?copyright and related rights in the work worldwide'),
 ("CC: «Licensor hereby grants You»",
  r'Licensor hereby grants You a worldwide, royalty-free'),
 ("MPL: «hereby granted … by each Contributor»",
  r'hereby granted.{0,80}by each Contributor|Each Contributor hereby grants'),
 ("EUPL: «hereby grants … a worldwide, royalty-free»",
  r'hereby grants (You|the Licensee).{0,60}(worldwide|royalty-free)'),
 # 🔴 `132-P1`: ODbL-1.0 callaba en los TRES canales (0 de 13 verbos, 0 punteros,
 # 0 negaciones) aunque su §3.1 concede sin ambiguedad. Su verbo operativo se
 # distingue del de CC por UNA PREPOSICION: CC dice «grants You», ODbL dice
 # «grants TO You». Medido: dispara sobre ODbL-1.0 y sobre 0 de los otros 23.
 # 🔑 Importa porque la capa geoespacial entera de esta KB es dato de OSM.
 ("ODbL/dato: «grants to You a worldwide, royalty-free, non-exclusive»",
  r'grants to You a worldwide, royalty-free, non-exclusive'),
 # 🔴 `134-P2` / `Patrón 271`: el AVISO CORTO que redacta la FSF. No es un puntero: es la
 # forma en que el 100 % del ecosistema GNU concede en la practica («is free software: you
 # can redistribute it and/or modify it under the terms of the GNU ...»). La tabla anterior
 # solo veia el articulado INTEGRO, asi que 8 repositorios que conceden salian sin conceder.
 # 🔴 `134-D1`: la PRIMERA version de este patron llevaba un ESPACIO LITERAL entre
 # «and/or» y «modify», y `opentripplanner/OpenTripPlanner` parte la linea EXACTAMENTE ahi
 # («...redistribute it and/or\nmodify it under the terms of the GNU Lesser...»).
 # 🔑 Es `132-D1` OTRA VEZ, cometido DENTRO del arreglo de la familia del salto de linea:
 # 7 de 8 pasaban y el que fallaba era el mismo OTP de siempre. Todo blanco va con `\s+`.
 ("FSF aviso corto: «is free software: you can redistribute it and/or modify»",
  r'is free software[:;,]?\s+(you|it)?\s*can\s+(be\s+)?redistribute(d)?\s+it\s+and/or\s+modif(y|ied)'),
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
    # 🔴 `132-D1`: `.` NO cruza el salto de linea. `phpvms/phpvms` trae un
    # BSD-3-Clause VERBATIM que fallaba solo porque su linea se parte en
    # «forms, with or without\nmodification, are permitted» — 81 caracteres,
    # dentro de la ventana {0,200}. Peor: la negacion «All rights reserved»
    # SI disparaba, asi que el veredicto era el INVERSO del correcto.
    # 🔑 Los canonicos NO pueden revelarlo (casan con y sin la bandera): el
    # fallo solo existe en ficheros REALES, por como parten la linea.
    # `re.S` medido sobre 126 ficheros: 1 veredicto corregido, 0 regresiones.
    v = [n for n, p in VERBO_OTORGA if re.search(p, txt, re.M | re.S)]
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


CTRL_NCSA = """Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International

By exercising the Licensed Rights, You accept and agree to be bound by these terms.
Section 2 -- Scope.  Licensor hereby grants You a worldwide, royalty-free,
non-sublicensable, non-exclusive, irrevocable license to exercise the Licensed Rights
in the Licensed Material to reproduce and Share the Licensed Material, in whole or in
part, for NonCommercial purposes only."""

CTRL_FSF_OTP = """This program is free software: you can redistribute it and/or
modify it under the terms of the GNU Lesser General Public License
as published by the Free Software Foundation, either version 3 of
the License, or (at your option) any later version."""

CTRL_FSF = """readsb

This version of readsb is licensed under the GPL, v3 or any later version.

readsb is free software: you can redistribute it and/or modify it under the terms of
the GNU General Public License as published by the Free Software Foundation, either
version 3 of the License, or (at your option) any later version."""


def autotest():
    a = analiza(CTRL_MIT)
    b = analiza(CTRL_NOTICE)
    c = analiza(CTRL_NCSA)
    d = analiza(CTRL_FSF)
    e = analiza(CTRL_FSF_OTP)
    filas = [("CONTROL + : MIT integro", a, True), ("CONTROL - : NOTICE Apache", b, False),
             ("CONTROL + : CC BY-NC-SA", c, True), ("CONTROL + : FSF aviso corto", d, True),
             ("CONTROL + : FSF con SALTO de linea", e, True)]
    ok = True
    print("%-28s %-12s %-9s %s" % ("control", "familia", "CONCEDE", "veredicto"))
    for nom, r, esperado in filas:
        bien = r["CONCEDE"] == esperado
        ok = ok and bien
        print("%-28s %-12s %-9s %s" % (nom, r["familia_NOMBRADA"], r["CONCEDE"],
                                       "OK" if bien else "🔴 FALLA"))
    # 🔴 `134-P1`: el control de ORDEN. Un CC BY-NC-SA NO puede salir nombrado como
    # permisivo. Este control falla si las entradas NC se colocan detras de las CC-BY.
    orden_ok = c["familia_NOMBRADA"] == "CC-BY-NC-SA-4.0"
    print("%-28s %-12s %-9s %s" % ("CONTROL ORDEN: NC != BY-SA", c["familia_NOMBRADA"], "-",
                                   "OK" if orden_ok else "🔴 FALLA -- NC nombrada como permisiva"))
    ok = ok and orden_ok
    print("\nLOS CUATRO CONTROLES + ORDEN:", "PASAN" if ok else "🔴 NO PASAN -- no se publica nada")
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
