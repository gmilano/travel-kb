#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`99-P5`: la API de GitHub contra los BYTES, sobre los repos con huella
re-comprobada en `99-P1`.

🔴🔴 `99-D6`, DEFECTO MIO Y EL MAS PELIGROSO DE LA PASADA, cazado al leer el
   resultado: la primera version dejo un bucle muerto que hacia `api.pop(s)`
   sobre el propio diccionario de respuestas y lo VACIABA. El instrumento
   imprimio **"DISCREPAN 23 de 23"** -- una cifra dramatica, verosimil y
   COMPLETAMENTE FALSA. 🔑 Y lo que la hace peligrosa es la DIRECCION: "la API
   se equivoca en todo" **confirma exactamente lo que esta KB ya cree**, asi que
   habria pasado la lectura sin friccion. Un fallo que concuerda con el prejuicio
   es el que menos preguntas recibe.

🔴 `99-D7`, TAMBIEN MIO Y ES `Patron 130` OTRA VEZ: detectaba la familia
   barriendo EL CUERPO ENTERO a primera coincidencia, y **los textos de licencia
   CITAN otras licencias** -- el apendice de compatibilidad de la EUPL-1.2 lista
   GPL/AGPL/LGPL/MPL/EPL, asi que `eurocontrol/pybada` (EUPL) salia **GPL**.
   🔑 Y esta KB YA TIENE un lector por TITULO (`pasada78_licencia_por_titulo.py`,
   `pasada77_licencia_por_bytes.py`): escribi uno peor teniendo el bueno. Se lee
   el TITULO (primeras lineas no vacias), no el cuerpo.
"""
import json, subprocess, re, collections, sys

def api_spdx(slug):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "--jq",".items[]|.license.spdx_id // \"null\""],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return "ERROR_API"
    v = (r.stdout or "").strip()
    return v if v else "SIN_ITEM"

# 🔴 El TITULO, no el cuerpo. Orden: lo mas especifico primero.
TITULOS = [
    (r'universal permissive', "UPL-1.0"),
    (r'european union public licen[cs]e', "EUPL"),
    (r'mozilla public licen[cs]e', "MPL-2.0"),
    (r'eclipse public licen[cs]e', "EPL"),
    (r'gnu affero general public licen[cs]e', "AGPL"),
    (r'gnu lesser general public licen[cs]e', "LGPL"),
    (r'gnu general public licen[cs]e', "GPL"),
    (r'apache licen[cs]e', "Apache-2.0"),
    (r'\bmit licen[cs]e\b', "MIT"),
    (r'bsd \d-clause|\bbsd licen[cs]e\b', "BSD"),
    (r'open database licen[cs]e|\bodbl\b', "ODbL-1.0"),
    (r'cc0|creative commons zero', "CC0-1.0"),
    (r'attribution[- ]sharealike', "CC-BY-SA"),
    (r'\battribution\b.*international|creative commons', "CC-BY"),
    (r'the unlicense', "Unlicense"),
    (r'isc licen[cs]e', "ISC"),
]

def familia_por_titulo(texto, n=4):
    """Lee las PRIMERAS lineas no vacias. Un titulo, no un cuerpo."""
    lineas = [l.strip(" #*=-_\t") for l in (texto or "").split("\n")]
    lineas = [l for l in lineas if l.strip()][:n]
    cab = " ".join(lineas)
    for pat, fam in TITULOS:
        if re.search(pat, cab, re.I):
            return fam, cab[:70]
    return "SIN_TITULO_RECONOCIDO", cab[:70]

def bytes_de(slug, ruta):
    r = subprocess.run(["curl","-s",f"https://raw.githubusercontent.com/{slug}/{ruta}"],
                       capture_output=True, text=True, timeout=60)
    return r.stdout or ""

if __name__ == "__main__":
    res = json.load(open("compose/pasada99_huellas_resultado.json"))
    vistos, filas = set(), []
    for r in res:
        s = r["slug"]
        if s in vistos: continue
        vistos.add(s)
        fam, cab = familia_por_titulo(bytes_de(s, r["ruta_real"]))
        a = api_spdx(s)
        afirma = a not in ("NOASSERTION","null","SIN_ITEM","ERROR_API","")
        if not afirma:
            est = "LA_API_NO_AFIRMA"
        elif fam == "SIN_TITULO_RECONOCIDO":
            est = "SIN_TITULO"
        elif fam.split("-")[0].lower() in a.lower() or a.lower().startswith(fam.split("-")[0].lower()):
            est = "COINCIDE"
        else:
            est = "DISCREPA"
        filas.append({"slug": s, "api": a, "bytes": fam, "estado": est,
                      "ruta": r["ruta_real"], "titulo": cab})
    c = collections.Counter(f["estado"] for f in filas)
    print(f"{'':2}{'repo':<43}{'API spdx':<16}{'titulo leido':<14} estado")
    for f in filas:
        m = {"COINCIDE":"✅","DISCREPA":"🔴","LA_API_NO_AFIRMA":"⬜","SIN_TITULO":"⚠️"}[f["estado"]]
        print(f"{m} {f['slug']:<43}{f['api']:<16}{f['bytes']:<14} {f['estado']}")
    print(f"\nRESULTADO sobre {len(filas)} repositorios: {dict(c)}")
    for f in filas:
        if f["estado"] in ("DISCREPA","SIN_TITULO","LA_API_NO_AFIRMA"):
            print(f"   {f['estado']:<18} {f['slug']:<40} API={f['api']:<14} "
                  f"titulo={f['titulo'][:46]!r}")
    json.dump(filas, open("compose/pasada99_api_resultado.json","w"), indent=1, ensure_ascii=False)
