#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-D5` -- ARREGLO DEL LECTOR DE FAMILIA, y es un defecto MIO contra un patron que esta KB
YA TENIA ESCRITO (`Patron 153`: «resolver la familia por ORDEN, y comprobarla por TAMANYO»).

Dos errores, los dos en `pasada107_agujas_verifica.py`, los dos por no ATAR LA VERSION:
  (1) `bustimes/bustimes.org` -> mi lector dijo GPL-3.0; el fichero abre «Mozilla Public License
      Version 2.0». El texto de la MPL-2.0 NOMBRA la GNU GPL en su clausula de licencias
      secundarias, y mi lista probaba GPL ANTES que MPL => gano la subcadena. La API decia
      MPL-2.0 y TENIA RAZON.
  (2) `open-ndc/ndc-validator` -> mi lector dijo GPL-3.0; el fichero abre «GNU GENERAL PUBLIC
      LICENSE Version 2, June 1991». Mi patron no comprobaba la version. La API decia GPL-2.0 y
      TAMBIEN TENIA RAZON.
🔑 Las dos veces el canal que esta KB trata como «asercion de tercero» acerto y el instrumento
   propio fallo. Se arregla: (a) MPL y las familias con nombre propio se resuelven ANTES, y
   (b) la version se exige en el patron, no se supone.
"""
import re, json, subprocess, hashlib, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# ORDEN: primero las familias con NOMBRE PROPIO, luego GNU CON VERSION ATADA
FAM = [("MPL-2.0",      r'Mozilla Public License\s*,?\s*Version 2\.0'),
       ("EPL-2.0",      r'Eclipse Public License\s*-?\s*v?\s*2\.0'),
       ("EUPL-1.2",     r'European Union Public Licence\s*v?\s*1\.2'),
       ("Apache-2.0",   r'Apache License\s*,?\s*Version 2\.0'),
       ("AGPL-3.0",     r'GNU AFFERO GENERAL PUBLIC LICENSE\s*,?\s*Version 3'),
       ("LGPL-3.0",     r'GNU LESSER GENERAL PUBLIC LICENSE\s*,?\s*Version 3'),
       ("LGPL-2.1",     r'GNU LESSER GENERAL PUBLIC LICENSE\s*,?\s*Version 2\.1'),
       ("GPL-3.0",      r'GNU GENERAL PUBLIC LICENSE\s*,?\s*Version 3'),
       ("GPL-2.0",      r'GNU GENERAL PUBLIC LICENSE\s*,?\s*Version 2'),
       ("CC0-1.0",      r'CC0 1\.0|Creative Commons Zero|No Rights Reserved'),
       ("CC-BY-SA-4.0", r'Attribution[- ]ShareAlike 4\.0 International'),
       ("CC-BY-NC-SA-4.0", r'Attribution[- ]NonCommercial[- ]ShareAlike 4\.0'),
       ("CC-BY-4.0",    r'Attribution 4\.0 International'),
       ("ODbL",         r'Open Database License|ODbL'),
       ("MIT",          r'\bMIT License\b|Permission is hereby granted, free of charge'),
       ("BSD-3-Clause", r'Redistribution and use in source and binary forms'),
       ("Unlicense",    r'This is free and unencumbered')]
# CONTROLES, antes de cualquier veredicto (104-D2)
CTRL = [("Mozilla Public License Version 2.0 ... GNU General Public License, version 2.0", "MPL-2.0"),
        ("GNU GENERAL PUBLIC LICENSE Version 2, June 1991", "GPL-2.0"),
        ("GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007", "GPL-3.0"),
        ("GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007", "AGPL-3.0"),
        ("Apache License Version 2.0, January 2004", "Apache-2.0"),
        ("## ODC Open Database License (ODbL) ### Preamble", "ODbL"),
        ("MIT License Copyright (c) 2026", "MIT")]
def familia(t):
    return next((f for f, rx in FAM if re.search(rx, t, re.I)), "SIN_FAMILIA_RECONOCIDA")
print("=== CONTROLES del lector arreglado (se leen ANTES de tocar la red)")
ok = True
for t, esp in CTRL:
    got = familia(t); bien = got == esp
    print(f"  {'✅' if bien else '🔴'} {esp:<14} <- {t[:52]!r} dio {got}"); ok &= bien
if not ok: raise SystemExit("🔴 ABORTA: el lector arreglado no pasa sus controles")

REVISAR = {"bustimes/bustimes.org": ["main/LICENSE"],
           "open-ndc/ndc-validator": ["master/LICENSE"],
           "danbillingsley/TransXChange2GTFS": ["main/LICENSE","master/LICENSE"],
           "itsleeds/UK2GTFS": ["main/LICENSE","master/LICENSE"],
           "RHerAle/SkiNav": ["main/LICENSE-DATA"]}
print("\n=== RE-LECTURA de los que el lector viejo pudo errar")
out = {}
for slug, rutas in REVISAR.items():
    for r in rutas:
        p = subprocess.run(["curl","-s","--max-time","25",
                            f"https://raw.githubusercontent.com/{slug}/{r}"],
                           capture_output=True, text=True)
        t = p.stdout
        if not t.strip(): continue
        b = t.encode("utf-8","replace")
        f = familia(t)
        out.setdefault(slug, {})[r] = {"bytes": len(b), "sha12": hashlib.sha256(b).hexdigest()[:12],
                                       "familia_LEIDA_v2": f, "primeras": " ".join(t.split())[:100]}
        print(f"  {slug:<42} {r:<18} {len(b):>6} B  => {f}")
        break
json.dump({"lector_v2_FAM": [[f, rx] for f, rx in FAM], "controles": CTRL, "relectura": out,
           "107-D5": ("el lector v1 resolvia la familia por ORDEN sin atar la VERSION: llamo GPL-3.0 "
                      "a una MPL-2.0 (cuyo texto nombra la GNU GPL) y a una GPL-2.0. Las dos veces "
                      "el campo `license` de la API acerto y el instrumento propio fallo. Patron 153 "
                      "de esta misma KB ya lo decia.")},
          open("compose/pasada107_lector_version.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_lector_version.json")
