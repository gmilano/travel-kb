#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 117. ABORTA, no avisa (114-D5: un `warning` deja pasar muertos).
🔴 114-D5: la vivencia se mide con `git ls-remote`, NUNCA con `https://github.com/<slug>`
   (403 UNIFORME en este entorno = firma del CANAL, no de repositorios muertos).
🔴 Control del operador ANTES de juzgar: un slug FABRICADO debe fallar y uno CONOCIDO pasar."""
import concurrent.futures as cf, json, os, subprocess, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)

def vivo(slug):
    r = subprocess.run(["git","ls-remote","https://github.com/"+slug,"HEAD"],
                       capture_output=True, text=True, timeout=90)
    return r.returncode == 0 and bool(r.stdout.strip())

FABRICADO = "gmilano/no-such-repo-117-xxtex"
CONOCIDO  = "public-transport/hafas-client"
print("CONTROL DEL OPERADOR de la puerta (140), ANTES de juzgar nada:")
vf, vc = vivo(FABRICADO), vivo(CONOCIDO)
print(f"  fabricado `{FABRICADO}` ⇒ vivo={vf}   conocido `{CONOCIDO}` ⇒ vivo={vc}")
if vf or not vc: sys.exit("🔴 ABORTA: la puerta no distingue vivo de muerto")
print("  ⇒ CONTROL PASA\n")

# --- todo slug que esta pasada PUBLICA en una tabla nueva ---
P3A = json.load(open("compose/pasada117_p3a_resultado.json", encoding="utf-8"))
P1C = json.load(open("compose/pasada117_p1_corregido.json", encoding="utf-8"))
publicables = sorted(set(P3A) | {r["slug"] for r in P1C["recuperados"]})
print(f"=== {len(publicables)} slugs publicados por esta pasada, a verificar vivos")
with cf.ThreadPoolExecutor(max_workers=8) as ex:
    estado = dict(zip(publicables, ex.map(vivo, publicables)))
muertos = [s for s, v in estado.items() if not v]
fam = {r["slug"]: r["familias"] for r in P1C["recuperados"]}
for s in publicables:
    f = fam.get(s) or P3A.get(s, {}).get("familias") or ["— sin concesión"]
    print(f"  {'✅' if estado[s] else '🔴'} {s:<48} {', '.join(f)}")
if muertos: sys.exit(f"🔴 ABORTA: {len(muertos)} muertos {muertos}")

# --- cero borrados en los ocho ficheros de contenido ---
FIC = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
r = subprocess.run(["git","diff","--numstat","HEAD","--"]+FIC, capture_output=True, text=True)
print("\n=== git diff --numstat sobre los 8 ficheros de contenido:")
for l in r.stdout.strip().splitlines(): print("   ", l)
borrados = [l for l in r.stdout.strip().splitlines() if l and l.split("\t")[1] != "0"]
if borrados: sys.exit(f"🔴 ABORTA: líneas BORRADAS en {borrados}")
print("=== ✅ CERO líneas borradas en los ocho ficheros de contenido")

# --- el sello NO fue anotado ---
d = subprocess.run(["git","diff","HEAD","--","compose/predictions_pasada117.md"],
                   capture_output=True, text=True).stdout.strip()
if d: sys.exit("🔴 ABORTA: el sello fue anotado después de cerrarse")
print("=== ✅ el sello de la 117 NO fue anotado (git diff vacío)")

json.dump({"publicables": publicables, "vivos": len(publicables)-len(muertos), "muertos": muertos,
           "control_puerta": {"fabricado": vf, "conocido": vc, "estado": "PASA"},
           "numstat": r.stdout.strip().splitlines(), "lineas_borradas": 0,
           "sello_sin_anotar": True},
          open("compose/pasada117_puerta.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\n=== PUERTA PASA: {len(publicables)} vivos, 0 muertos, 0 borrados")
