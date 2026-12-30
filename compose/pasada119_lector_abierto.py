#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P3a -- el lector de concesiones, ABIERTO POR DISENO.

Nominacion 4 de la 118: `117-D4` (licencia a medida) y `118-D4` (`CC0`) son DOS pasadas
seguidas en que una lista CERRADA no supo nombrar una concesion real y devolvio `None`.
`None` se parece demasiado a «no concede», y esa confusion ya costo filas publicadas.

REGLA NUEVA: este lector NUNCA devuelve None para un cuerpo no vacio.
  - cuerpo de 0 B / solo espacios  -> clase `VACIO`          (distinguible, 119-P3a lo exige)
  - familia reconocida             -> clase `FAMILIA`, con el nombre
  - no reconocida                  -> clase `FAMILIA DESCONOCIDA` + los primeros 200 B
  - declara NO conceder            -> clase `NO CONCEDE` (UNLICENSED, proprietary, all rights reserved)

118-D3: todo nombre de familia va anclado por limite de palabra, NUNCA por subcadena
        (`MIT` vive dentro de `transmit`, `limited` y `permitted`).
118-D2: un aviso de copyright lleva ANO y esta ARRIBA; no se casa `copyright` en prosa legal.
117-D1: `UNLICENSED` (no concede) no es `Unlicense` (dominio publico). Se resuelven en ese orden.
102/retail nominacion 2: se anaden ES y PT, porque su ausencia sesga toda medida LATAM
        hacia `UNKNOWN` y el sesgo PARECE un fallo de descarga.
"""
import re, json

FAMILIAS = [
 ("Apache-2.0",   r'Apache License,?\s*Version 2\.0|\bApache-2\.0\b'),
 ("MIT",          r'\bMIT License\b|Permission is hereby granted, free of charge|\bMIT\b'),
 ("BSD-3-Clause", r'\bBSD-3-Clause\b|Redistributions of source code must retain.{0,400}Neither the name'),
 ("BSD-2-Clause", r'\bBSD-2-Clause\b'),
 ("AGPL-3.0",     r'\bAGPL-3\.0\b|GNU AFFERO GENERAL PUBLIC LICENSE'),
 ("LGPL-3.0",     r'\bLGPL-3\.0\b|GNU LESSER GENERAL PUBLIC LICENSE'),
 ("GPL-3.0",      r'\bGPL-3\.0\b|GNU GENERAL PUBLIC LICENSE.{0,200}Version 3'),
 ("GPL-2.0",      r'\bGPL-2\.0\b|GNU GENERAL PUBLIC LICENSE.{0,200}Version 2'),
 ("MPL-2.0",      r'\bMPL-2\.0\b|Mozilla Public License'),
 ("ISC",          r'\bISC License\b|\bISC\b'),
 ("CC0-1.0",      r'\bCC0\b|waived all copyright|Creative Commons Zero'),
 ("CC-BY-4.0",    r'\bCC-BY-4\.0\b|Creative Commons Attribution 4\.0'),
 ("CC-BY-3.0",    r'\bCC-BY-3\.0\b|Creative Commons Attribution 3\.0'),
 ("EPL-2.0",      r'\bEPL-2\.0\b|Eclipse Public License'),
 ("OSL-3.0",      r'\bOSL-3\.0\b|Open Software License'),
 ("AFL-3.0",      r'\bAFL-3\.0\b|Academic Free License'),
 ("Unlicense",    r'\bUnlicense\b|This is free and unencumbered software released into the public domain'),
 ("PolyForm",     r'\bPolyForm\b'),
 ("BUSL-1.1",     r'\bBUSL\b|Business Source License'),
 ("SSPL",         r'\bSSPL\b|Server Side Public License'),
 ("Elastic-2.0",  r'Elastic License'),
 ("EUPL-1.2",     r'\bEUPL\b|European Union Public Licence'),
]
# 117-D1: se resuelve ANTES que `Unlicense`, y en ES y PT tambien.
NO_CONCEDE = (r'\bUNLICENSED\b|\bproprietary\b|All rights reserved(?!.{0,80}(?:MIT|BSD|Apache|ISC))|'
              r'\bPROPIETARIO\b|TODOS LOS DERECHOS RESERVADOS|TODOS OS DIREITOS RESERVADOS')
# ES / PT, para que una concesion en castellano o portugues no caiga en DESCONOCIDA
FAMILIAS += [
 ("GPL-es/pt",  r'Licencia P.blica General|Licen.a P.blica Geral'),
 ("MIT-es",     r'Se concede permiso.{0,120}de forma gratuita'),
]

def lee_concesion(cuerpo: str, nombre_fichero: str = ""):
    """Devuelve SIEMPRE un dict con `clase`. Nunca None."""
    if cuerpo is None:
        return {"clase": "SIN FICHERO", "familia": None, "bytes": 0}
    if not cuerpo.strip():
        return {"clase": "VACIO", "familia": None, "bytes": len(cuerpo.encode())}
    # un manifiesto declara su licencia en un campo, no en prosa
    if nombre_fichero.endswith(('.json',)):
        m = re.search(r'"license"\s*:\s*"([^"]+)"', cuerpo)
        if m:
            val = m.group(1)
            if re.search(NO_CONCEDE, val, re.IGNORECASE):
                return {"clase": "NO CONCEDE", "familia": val, "bytes": len(cuerpo.encode()),
                        "canal": "campo license de manifiesto"}
            return {"clase": "FAMILIA", "familia": val, "bytes": len(cuerpo.encode()),
                    "canal": "campo license de manifiesto"}
    if nombre_fichero.endswith(('.toml',)):
        m = re.search(r'^\s*license\s*=\s*[\{"\']*\s*(?:text\s*=\s*)?["\']([^"\']+)', cuerpo, re.MULTILINE)
        if m:
            return {"clase": "FAMILIA", "familia": m.group(1), "bytes": len(cuerpo.encode()),
                    "canal": "clave license de pyproject"}
    cab = cuerpo[:4000]
    if re.search(NO_CONCEDE, cab, re.IGNORECASE) and not re.search(r'\bUnlicense\b', cab):
        return {"clase": "NO CONCEDE", "familia": None, "bytes": len(cuerpo.encode()),
                "primeros_200B": cuerpo[:200]}
    for nombre, patron in FAMILIAS:
        if re.search(patron, cab, re.IGNORECASE | re.DOTALL):
            return {"clase": "FAMILIA", "familia": nombre, "bytes": len(cuerpo.encode())}
    # 119-P3a: NUNCA None. Se devuelve la clase y los bytes para que un humano la nombre.
    return {"clase": "FAMILIA DESCONOCIDA", "familia": None, "bytes": len(cuerpo.encode()),
            "primeros_200B": cuerpo[:200]}

if __name__ == "__main__":
    CASOS = {
      "117-D4 licencia a medida": ("Permission is hereby granted to the Client for internal use only.", "LICENSE"),
      "118-D4 CC0":               ("y8y has waived all copyright and related or neighboring rights.", "LICENSE"),
      "control + MIT real":       ("MIT License\n\nPermission is hereby granted, free of charge", "LICENSE"),
      "control - transmit":       ("You may transmit limited copies as permitted herein.", "LICENSE"),
      "control VACIO 0B":         ("", "LICENSE"),
      "control solo espacios":    ("   \n\n  ", "LICENSE"),
      "control UNLICENSED manif": ('{"name":"x","license":"UNLICENSED"}', "package.json"),
      "control Unlicense real":   ("This is free and unencumbered software released into the public domain", "LICENSE"),
      "control ES propietario":   ("TODOS LOS DERECHOS RESERVADOS. Prohibida su reproduccion.", "LICENCIA"),
      "control PT GPL":           ("Licenca Publica Geral GNU, versao 3", "LICENCA"),
      "control SIN FICHERO":      (None, "LICENSE"),
    }
    print(json.dumps({k: lee_concesion(v[0], v[1]) for k, v in CASOS.items()},
                     ensure_ascii=False, indent=1))
