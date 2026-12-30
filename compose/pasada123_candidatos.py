#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-P5 (travel). Verifica los candidatos NUEVOS del canal global.

Cadena de verificacion de esta KB, en orden:
  1. existencia + RAMA POR DEFECTO  -> git ls-remote --symref   (gh api repos/{slug} = 403)
  2. estrellas / pushed_at          -> gh api search/repositories
  3. licencia                      -> LEIDA DEL FICHERO en raw.githubusercontent.com
                                      sobre la rama REAL, en 21 grafias (89-D9: britanicas y COPYING)
  4. DOMINIO travel                -> README, a mano. Padding con licencia verificada sigue siendo padding.
"""
import json, re, subprocess, urllib.request

CAND = ["travelkitdev/mcp","Gustor1/ultimate-travel-agent","DPK516/TripMate-AI-Using-MCP",
        "wilsonccccc/mcp-tb-1493965247","vardhan9/Multi-Agent-Travel-Planner",
        "raghavc25/travel-mcp-server","1214443427/mcp-travel-agent-port",
        "NitinTiwari/TravelAgent","aiconec/garp-hotel"]

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENSE.TXT","license","license.md",
           "license.txt","LICENCE","LICENCE.md","LICENCE.txt","licence","licence.md",
           "COPYING","COPYING.txt","COPYING.LESSER","LICENSE.rst","NOTICE",
           "LICENSE-MIT","LICENSE-APACHE","LICENSE-AGPL","MIT-LICENSE"]

TIT = [("MIT", r'^#?\s*MIT Licen[cs]e|Permission is hereby granted, free of charge'),
       ("Apache-2.0", r'Apache Licen[cs]e'), ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC'),
       ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE'), ("LGPL", r'GNU LESSER GENERAL PUBLIC'),
       ("BSD", r'Redistribution and use in source'), ("MPL-2.0", r'Mozilla Public Licen[cs]e'),
       ("ISC", r'^#?\s*ISC Licen[cs]e'), ("PolyForm", r'^#?\s*PolyForm \w+ Licen[cs]e \d'),
       ("Unlicense", r'This is free and unencumbered')]

def rama(s):
    r = subprocess.run(["git","ls-remote","--symref","https://github.com/%s"%s,"HEAD"],
                       capture_output=True, text=True, timeout=90)
    m = re.search(r'ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout)
    return m.group(1) if m else None

def get(url):
    try:
        with urllib.request.urlopen(url, timeout=45) as f:
            return f.read().decode("utf-8","replace")
    except Exception:
        return None

def api(s):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f","q=repo:%s"%s,
                        "--jq",'.items[0] | "\\(.stargazers_count)|\\(.license.spdx_id)|\\(.pushed_at)|\\(.created_at)|\\(.fork)"'],
                       capture_output=True, text=True, timeout=90)
    o = r.stdout.strip()
    return o if o and o != "null" else None

out = {}
for s in CAND:
    br = rama(s)
    if br is None:
        out[s] = {"existe": False, "estado": "NO_RESUELVE_ls_remote"}; continue
    a = api(s)
    st, lic_api, push, creado, fk = (a.split("|") if a else [None]*5)
    fich, fam, by, titulo = None, None, None, None
    for g in GRAFIAS:
        c = get("https://raw.githubusercontent.com/%s/%s/%s" % (s, br, g))
        if c and c.strip():
            fich, by = g, len(c)
            titulo = next((l.strip() for l in c.split("\n") if l.strip()), "")[:100]
            for n, p in TIT:
                if re.search(p, c[:3000], re.I | re.M): fam = n; break
            break
    rd = get("https://raw.githubusercontent.com/%s/%s/README.md" % (s, br)) or ""
    out[s] = {"existe": True, "rama_por_defecto": br,
              "rama_NO_ESTANDAR": br not in ("main","master"),
              "estrellas": st, "licencia_API": lic_api, "pushed_at": push,
              "created_at": creado, "es_fork_segun_API": fk,
              "INDEXADO_en_search": a is not None,
              "fichero_licencia": fich, "bytes": by, "titulo": titulo,
              "LICENCIA_LEIDA_DEL_FICHERO": fam,
              "readme_bytes": len(rd),
              "readme_primera_linea": next((l.strip() for l in rd.split("\n") if l.strip()), "")[:120]}

sal = {"instrumento":"123-P5 (candidatos nuevos del canal global)",
 "cadena":"ls-remote --symref -> search/repositories -> fichero de licencia en raw -> dominio a mano",
 "n_candidatos": len(CAND),
 "n_resuelven": sum(1 for v in out.values() if v.get("existe")),
 "n_con_licencia_LEIDA": sum(1 for v in out.values() if v.get("LICENCIA_LEIDA_DEL_FICHERO")),
 "n_rama_NO_ESTANDAR": sum(1 for v in out.values() if v.get("rama_NO_ESTANDAR")),
 "n_NO_indexados_en_search": sum(1 for v in out.values() if v.get("existe") and not v.get("INDEXADO_en_search")),
 "detalle": out}
print(json.dumps(sal, ensure_ascii=False, indent=1))
