#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificacion de candidatos de la pasada 121 (travel). CON RED.

Puntua la mitad GLOBAL y la mitad REGIONAL de `121-P6`.
Cada candidato: (1) existencia por `ls-remote`, (2) metadatos por
`search/repositories`, (3) **licencia LEIDA del fichero de concesion**, nunca el campo
`license` de la API (es afirmacion de tercero y la flota la midio equivocada 2 de 11
veces, las dos en direccion permisiva), (4) si no hay fichero: se busca DECLARACION en
README y se dice «declara X, no concede X».
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from lector_concesion_mod import NOMBRES

CANDIDATOS = [
  # de `github trending travel AI 2026` y `top open source AI agents travel 2026 github MIT`
  "zero-to-mastery/travel-guide", "alibaba-flyai/flyai-skill", "Trunks820/Yuntu",
  "mater1996/travel-planning", "RajveerSingh-24/ai_travel_agent",
  "virajmishra1/wander-agent", "pydevcasts/travelai",
  "michaelpersonal/trip-optimizer",
  # del hueco de `121-P4`
  "AutomateLab-tech/citation-intelligence", "pixelcove-co/citation-tracker",
  "citestamp/mcp",
  # verticales de `open source platform travel ERP CRM MIT Apache`
  "apache/ofbiz-framework", "hcengineering/platform", "krayin/laravel-crm",
]
CORPUS = set()
for f in ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
          "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]:
    t = open(os.path.join(RAIZ, f), encoding='utf-8').read()
    for o, r in re.findall(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)', t):
        CORPUS.add(("%s/%s" % (o, r.rstrip('.'))).lower())

RAW = "https://raw.githubusercontent.com/%s/%s/%s"
def code(url):
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",url],
                       capture_output=True, text=True)
    return p.stdout.strip() or "000"
def body(url):
    p = subprocess.run(["curl","-s","--max-time","25",url], capture_output=True, text=True)
    return p.stdout

FAMILIAS = [
  ("MIT", r'\bMIT License\b|Permission is hereby granted, free of charge'),
  ("Apache-2.0", r'\bApache License\b[\s\S]{0,80}Version 2\.0'),
  ("BSD-3-Clause", r'Redistribution and use in source and binary forms[\s\S]{0,2000}Neither the name'),
  ("BSD-2-Clause", r'Redistribution and use in source and binary forms'),
  ("ISC", r'\bISC License\b'),
  ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'),
  ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,80}Version 3'),
  ("GPL-2.0", r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,80}Version 2'),
  ("LGPL", r'GNU LESSER GENERAL PUBLIC LICENSE'),
  ("MPL-2.0", r'Mozilla Public License Version 2\.0'),
  ("Unlicense", r'This is free and unencumbered software released into the public domain'),
]
def familia(txt):
    for n, rx in FAMILIAS:
        if re.search(rx, txt, re.IGNORECASE): return n
    return None
# controles del lector en los dos sentidos, ANTES de usarlo (obligacion 140)
CTRL_LECTOR = {
  "positivo_MIT": familia("MIT License\n\nPermission is hereby granted, free of charge"),
  "positivo_Apache": familia("Apache License\nVersion 2.0, January 2004"),
  "negativo_prosa": familia("Este proyecto se distribuye libremente, consulte al autor"),
  "negativo_vacio": familia(""),
}

RE_SEC   = re.compile(r'^#{1,4}\s*\**\s*Licen[cs]e', re.IGNORECASE | re.MULTILINE)
RE_PROSA = re.compile(r'(?:under|licensed under)\s+(?:the\s+)?'
                      r'(MIT|Apache[- ]?2\.0|BSD[- ]?\d|GPL|AGPL|ISC)\b', re.IGNORECASE)

def verifica(slug):
    out = {"slug": slug, "YA_EN_EL_CORPUS": slug.lower() in CORPUS}
    ls = subprocess.run(["git","ls-remote","--heads","https://github.com/%s" % slug],
                        capture_output=True, text=True)
    cab = [l.split("refs/heads/")[1] for l in ls.stdout.splitlines() if "refs/heads/" in l]
    out["EXISTE"] = bool(cab)
    out["n_cabezas"] = len(cab)
    if not cab:
        out["nota"] = "ls-remote no devuelve cabezas: NO SE PUBLICA"
        return out
    rama = "main" if "main" in cab else ("master" if "master" in cab else cab[0])
    out["rama"] = rama
    api = subprocess.run(["gh","api","-X","GET","search/repositories","-f","q=repo:%s" % slug,
                          "--jq",".items[]|{stars:.stargazers_count,pushed:.pushed_at,"
                          "created:.created_at,api_license:.license.spdx_id,desc:.description}"],
                         capture_output=True, text=True)
    try:
        out["API"] = json.loads(api.stdout.strip().splitlines()[0]) if api.stdout.strip() else None
    except Exception:
        out["API"] = {"error_de_la_api": api.stdout.strip()[:120] or api.stderr.strip()[:120]}
    # licencia LEIDA
    hall = []
    for n in NOMBRES:
        if code(RAW % (slug, rama, n)) == "200":
            t = body(RAW % (slug, rama, n))
            hall.append({"ruta": n, "bytes": len(t), "FAMILIA_LEIDA": familia(t)})
    out["FICHEROS_DE_CONCESION"] = hall
    out["LICENCIA_LEIDA"] = hall[0]["FAMILIA_LEIDA"] if hall else None
    if not hall:
        rd = body(RAW % (slug, rama, "README.md")) if code(RAW % (slug, rama, "README.md")) == "200" else ""
        sec, pro = RE_SEC.search(rd), RE_PROSA.findall(rd)
        out["SIN_FICHERO_declara_en_README"] = bool(sec or pro)
        out["declaracion_en_README"] = (rd[sec.end():sec.end()+120].strip() if sec
                                       else (sorted(set(p.upper() for p in pro)) if pro else None))
        out["AVISO"] = "ausente en 26 rutas de la rama %s; DECLARA no es CONCEDE" % rama
    # discrepancia API vs fichero
    a = (out.get("API") or {}).get("api_license")
    out["API_vs_FICHERO_DISCREPAN"] = bool(a and out["LICENCIA_LEIDA"] and a != out["LICENCIA_LEIDA"])
    return out

with ThreadPoolExecutor(max_workers=6) as ex:
    R = list(ex.map(verifica, CANDIDATOS))

existen = [r for r in R if r.get("EXISTE")]
nuevos  = [r for r in existen if not r["YA_EN_EL_CORPUS"]]
con_fichero = [r for r in existen if r.get("FICHEROS_DE_CONCESION")]
print(json.dumps({
  "CONTROLES_DEL_LECTOR": CTRL_LECTOR,
  "corpus_al_verificar": len(CORPUS),
  "candidatos": len(CANDIDATOS),
  "EXISTEN": len(existen), "NO_EXISTEN": [r["slug"] for r in R if not r.get("EXISTE")],
  "NUEVOS_no_en_el_corpus": [r["slug"] for r in nuevos],
  "con_fichero_de_concesion": len(con_fichero),
  "DISCREPAN_API_vs_FICHERO": [r["slug"] for r in R if r.get("API_vs_FICHERO_DISCREPAN")],
  "filas": R,
}, ensure_ascii=False, indent=1))
