#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-P3a + 117-P4a -- concesion LEIDA DEL FICHERO de cada candidato nuevo.
Patron 173/204: nunca el badge, nunca el campo `license` de la API. Se publica ruta y bytes.
114-D5: la vivencia se mide con `git ls-remote`, nunca con https://github.com/<slug> (403 uniforme)."""
import json, os, re, subprocess, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from lector_concesion_mod import leer

CAND = {
 "felixsastre/typeb-reader":    "117-P4a -- lector Go de mensajes Type B de IATA (envelope, SSM, MVT)",
 "felixsastre/typeb-reader-ex": "117-P4a -- lector Elixir de mensajes Type B de IATA (envelope, SSM, MVT)",
 "VirajMishra1/wander-agent":   "117-P3a -- agente de viaje (consulta global)",
 "TelivityAI/otaip":            "117-P3a -- plataforma de agentes de operacion OTA",
 "carlyrichmond/context-engineering-ai-agent": "117-P3a -- travel planner de ejemplo (Vercel AI SDK)",
 "yealexchen/flyai":            "117-P3a -- VIVO en ls-remote pero 422 en search/repositories",
 "danatoku/travelcrm-suite":    "117-P3a -- VIVO en ls-remote pero 422 en search/repositories",
}
def vivo(s):
    return subprocess.run(["git","ls-remote","https://github.com/"+s,"HEAD"],
                          capture_output=True, text=True, timeout=60).returncode == 0
out = {}
for s, nota in CAND.items():
    v = vivo(s)
    h = leer(s) if v else []
    out[s] = {"nota": nota, "vivo_ls_remote": v, "n_ficheros": len(h),
              "familias": sorted({x["familia"] for x in h if x["familia"]}),
              "ficheros": [{"ruta":x["ruta"],"bytes":x["bytes"],"familia":x["familia"],
                            "primera_linea":x["primera_linea"]} for x in h],
              "sin_concesion_en_52_rutas": v and len(h) == 0}
    f0 = out[s]["ficheros"][0] if out[s]["ficheros"] else None
    print(f"{'✅' if out[s]['familias'] else '🔴'} {s:<46} vivo={v} familias={out[s]['familias']} "
          f"{(f0['ruta']+' · '+str(f0['bytes'])+' B') if f0 else '— sin fichero en 52 rutas'}")
json.dump(out, open(os.path.join(RAIZ,"compose/pasada117_p3a_resultado.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
