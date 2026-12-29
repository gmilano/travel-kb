#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 115. ABORTA, no avisa (114-D5: un `warning` deja pasar
«35 muertos» a un fichero de contenido).
🔴 114-D5: la vivencia se mide con `git ls-remote`, NUNCA con `https://github.com/<slug>`
   (403 UNIFORME en este entorno = firma del CANAL, no de repositorios muertos).
🔴 Control del operador ANTES de juzgar: un slug FABRICADO debe dar rc!=0 y uno CONOCIDO rc=0."""
import concurrent.futures as cf, json, os, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def vivo(slug):
    r = subprocess.run(["git","ls-remote","https://github.com/"+slug,"HEAD"],
                       capture_output=True, text=True, timeout=60)
    return r.returncode == 0 and bool(r.stdout.strip())

FABRICADO = "gmilano/no-such-repo-115-xxtex"
CONOCIDO  = "public-transport/hafas-client"
print("CONTROL DEL OPERADOR de la puerta (140), ANTES de juzgar nada:")
vf, vc = vivo(FABRICADO), vivo(CONOCIDO)
print(f"  fabricado `{FABRICADO}` ⇒ vivo={vf}   conocido `{CONOCIDO}` ⇒ vivo={vc}")
if vf or not vc: sys.exit("🔴 ABORTA: la puerta no distingue vivo de muerto")
print("  ⇒ CONTROL PASA\n")

P = json.load(open("compose/pasada115_puntuacion.json", encoding="utf-8"))
C = json.load(open("compose/pasada115_concesiones.json", encoding="utf-8"))["hallazgos"]
publicables = sorted(set(P["115-P1c"]["slugs"]) |
                     {s for v in P["115-P2"]["por_norma"].values()
                        for s, *_ in v["puentes_con_concesion_LEIDA"]})
print(f"=== {len(publicables)} slugs a publicar, TODOS con concesion leida del fichero")
with cf.ThreadPoolExecutor(max_workers=12) as ex:
    estado = dict(zip(publicables, ex.map(vivo, publicables)))
muertos = [s for s, v in estado.items() if not v]
for s in publicables:
    f = C[s]["ficheros"][0]
    print(f"  {'✅' if estado[s] else '🔴'} {s:<52} {f['familia']:<14} {f['ruta']:<22} {f['bytes']:>6}B")
if muertos: sys.exit(f"🔴 ABORTA: {len(muertos)} muertos {muertos}")

# --- cero borrados en los ocho ficheros de contenido ---
FIC = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
r = subprocess.run(["git","diff","--numstat","HEAD","--"]+FIC, capture_output=True, text=True)
borrados = [l for l in r.stdout.strip().splitlines() if l and l.split("\t")[1] != "0"]
print(f"\n=== git diff --numstat sobre los 8 ficheros de contenido:")
for l in r.stdout.strip().splitlines(): print("   ", l)
if borrados: sys.exit(f"🔴 ABORTA: lineas BORRADAS en {borrados}")
print("=== ✅ CERO lineas borradas en los ocho ficheros de contenido")
json.dump({"publicables": publicables, "vivos": len(publicables)-len(muertos),
           "muertos": muertos, "control_puerta": {"fabricado": vf, "conocido": vc, "estado": "PASA"},
           "numstat": r.stdout.strip().splitlines()},
          open("compose/pasada115_puerta.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"=== PUERTA PASA: {len(publicables)} vivos, 0 muertos")
