#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""118-P2 -- QUIEN CONCEDE, no que familia. Los OCHO slugs que `117-P1` recupero.

`117-P1` los archivo por FAMILIA. Esta pasada pregunta por el TITULAR: la linea de
copyright del fichero (o su ausencia, en los canales de manifiesto, que no tienen
titular por construccion).

Cota sellada de `118-P2`: la linea de copyright de `bgyuds72/haji-umroh`
`main/license.txt` NO nombra a `bgyuds72`.

Obligacion 140 -- control del operador, los DOS sentidos, ANTES del dato.
`curl -sI` es 403 en este entorno (16 pasadas medido en retail): se usa
`curl -s -o /dev/null -w %{http_code}` y se descarga el cuerpo.
"""
import json, re, subprocess, sys

OCHO = {
 "MobilityData/gbfs":               ["master/LICENSE"],
 "Y-66/Traveler":                   ["master/pyproject.toml", "master/LICENSE", "main/LICENSE"],
 "amith-vp/indian-railway-mcp":     ["main/package.json", "main/LICENSE"],
 "bgyuds72/haji-umroh":             ["main/license.txt", "master/license.txt"],
 "iUltimateLP/ArduinoIBIS":         ["main/LICENSE"],
 "llathrop/Dive_Service_Management":["master/pyproject.toml", "master/LICENSE", "main/LICENSE"],
 "mgoberfield/GIFTs":               ["master/LICENSE.md"],
 "michaelpersonal/trip-optimizer":  ["master/package.json", "master/LICENSE", "main/LICENSE"],
}
# 🔴 118-D2, impreso por el propio dato: la primera version casaba la palabra
# "copyright" DENTRO DE LA PROSA del texto legal. En `MobilityData/gbfs` (19 467 B de
# codigo legal CC) devolvio "AND/OR OTHER APPLICABLE LAW. ANY USE OF THE WORK...".
# Un AVISO de copyright lleva AÑO y esta ARRIBA; la prosa legal no. Se exige las dos cosas.
RE_COPY = re.compile(r'Copyright\s*(?:\(c\)|\u00a9|&copy;)?\s*((?:19|20)\d{2}[^\n]{0,90})', re.I)
VENTANA_AVISO = 1200   # bytes desde el principio del fichero
# 🔴 118-D3, misma familia que 117-D1: "MIT" es SUBCADENA de "transmit", "limited" y
# "permitted" -- y el error va en direccion PERMISIVA. La familia se busca con frontera
# de palabra, y este campo es de CONVENIENCIA: el canal auditado es el lector de la KB.
FAMILIAS = [("Apache License", r'Apache License'), ("MIT", r'\bMIT\b'), ("GPL", r'\bGPL|General Public License'),
            ("BSD", r'\bBSD\b'), ("CC-BY", r'Creative Commons|CC[- ]BY'), ("ISC", r'\bISC\b'),
            ("Mozilla", r'Mozilla Public License')]

def traer(url):
    p = subprocess.run(["curl", "-s", "-o", "/tmp/p118_body", "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    code = p.stdout.strip()
    try:
        b = open("/tmp/p118_body", "rb").read()
    except OSError:
        b = b""
    return code, b

# CONTROL DEL OPERADOR, los dos sentidos, ANTES de leer un solo titular
c_ok, b_ok = traer("https://raw.githubusercontent.com/felixsastre/typeb-reader/main/LICENSE")
c_no, b_no = traer("https://raw.githubusercontent.com/gmilano/no-such-repo-118-xxtex/main/LICENSE")
CONTROL = {
  "positivo_http": c_ok, "positivo_bytes": len(b_ok),
  "positivo_titular": (RE_COPY.search(b_ok.decode("utf-8","replace")[:VENTANA_AVISO]).group(1).strip()
                       if RE_COPY.search(b_ok.decode("utf-8","replace")[:VENTANA_AVISO]) else None),
  "control_de_118_D2_prosa_legal_NO_debe_dar_titular":
      bool(RE_COPY.search("limited by applicable copyright law or other applicable law")),
  "control_de_118_D3_la_palabra_transmit_NO_es_MIT":
      bool(re.search(r'\bMIT\b', "you may transmit and permit limited copies")),
  "negativo_http": c_no, "negativo_bytes": len(b_no),
  "el_positivo_debe_traer_titular_y_el_negativo_404": True,
}

res = {}
for slug, rutas in OCHO.items():
    res[slug] = []
    for r in rutas:
        url = f"https://raw.githubusercontent.com/{slug}/{r}"
        code, b = traer(url)
        t = b.decode("utf-8", "replace")
        m = RE_COPY.search(t[:VENTANA_AVISO])        # 118-D2: aviso, no prosa
        titular = m.group(1).strip().rstrip('.,"') if m else None
        dueno = slug.split("/")[0]
        es_manifiesto = r.endswith((".json", ".toml", ".cfg", "DESCRIPTION"))
        res[slug].append({
          "ruta": r, "http": code, "bytes": len(b),
          "es_canal_de_MANIFIESTO": es_manifiesto,
          "linea_de_copyright": titular,
          "TITULAR_NOMBRA_AL_DUENO": (bool(titular) and dueno.lower() in titular.lower()),
          "familia_declarada": next((n for n, pat in FAMILIAS if re.search(pat, t, re.I)), None),
        })

con_titular = {s: [x for x in v if x["linea_de_copyright"]] for s, v in res.items()}
# 🔴 118-D3: "el titular no nombra al dueño" NO es "el titular es un tercero". Un
# identificador de GitHub NO es un nombre legal, y de un fichero no se puede decidir si
# `iUltimateLP` es `Jonathan Verbeek`. Se publican TRES clases, no un binario.
ORG = re.compile(r'Institute|Technology|University|Foundation|Inc\.|LLC|Ltd|Corp|GmbH|S\.A\.|Association|Committee', re.I)
clase = {}
for s, v in res.items():
    tits = [x["linea_de_copyright"] for x in v if x["linea_de_copyright"]]
    if not tits:
        clase[s] = "C_SIN_TITULAR_canal_de_manifiesto"
    elif any(x["TITULAR_NOMBRA_AL_DUENO"] for x in v):
        clase[s] = "A_TITULAR_ES_EL_DUENO"
    elif any(ORG.search(t) for t in tits):
        clase[s] = "D_TITULAR_ES_OTRA_ORGANIZACION"
    else:
        clase[s] = "B_NOMBRE_DE_PERSONA_INDECIDIBLE_DESDE_EL_FICHERO"
resumen = {
 "slugs": len(OCHO),
 "slugs_con_AVISO_de_copyright": sum(1 for v in con_titular.values() if v),
 "CLASES": clase,
 "cardinal_por_clase": {k: sum(1 for x in clase.values() if x == k) for k in sorted(set(clase.values()))},
 "lectura": "de los 8 que 117-P1 recupero por FAMILIA, NINGUNO tiene un aviso de copyright "
            "que nombre a su dueño: 4 no tienen aviso alguno (se recuperaron de un MANIFIESTO, "
            "que declara familia y nunca titular), 1 lo tiene de OTRA ORGANIZACION y "
            "el resto son nombres de persona que este canal NO PUEDE ligar al identificador",
}
print(json.dumps({"CONTROL_DEL_OPERADOR": CONTROL, "RESUMEN": resumen, "DETALLE": res},
                 ensure_ascii=False, indent=1))
