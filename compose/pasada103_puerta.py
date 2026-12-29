#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 103 (travel). Verifica SOLO lo que esta pasada escribio.

🔴 `102-D10`: la frontera de lo nuevo NO se busca en el contenido (una cadena
   HEREDADA tampoco localiza, igual que un numero de linea -- obligacion 120).
   SE LE PREGUNTA AL CONTROL DE VERSIONES: `git diff -U0`, solo lineas `+`,
   desde el commit del SELLO, que se hizo a proposito en su propio commit.
"""
import subprocess, re, json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SELLO = "c13e8db"
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

d = subprocess.run(["git","diff","-U0",SELLO,"--"] + FICHEROS,
                   capture_output=True, text=True).stdout
nuevas = [l[1:] for l in d.split("\n") if l.startswith("+") and not l.startswith("+++")]
texto = "\n".join(nuevas)
print("lineas NUEVAS de contenido:", len(nuevas))

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)/([A-Za-z0-9._-]{1,100})')
slugs = sorted({"%s/%s" % (o, r.rstrip('.,);:`*')) for o, r in RE_SLUG.findall(texto)})
print("slugs citados por ESTA pasada:", len(slugs))

def vive(s):
    p = subprocess.run(["git","ls-remote","--exit-code","-h",
                        "https://github.com/%s" % s], capture_output=True, text=True, timeout=60)
    return p.returncode == 0

res = {"sello": SELLO, "lineas_nuevas": len(nuevas), "slugs": {}}
malos = []
for s in slugs:
    ok = vive(s)
    res["slugs"][s] = "VIVO" if ok else "NO RESUELVE"
    if not ok: malos.append(s)
    print(("  ✅ " if ok else "  🔴 ") + s)

# --- filas de cabecera o de ejemplo publicadas como DATO (barra de calidad de flota) ---
PROHIBIDAS = [r'\|\s*Nombre\s*\|\s*Repo\s*\|\s*Licencia\s*\|', r'\|\s*Agente\s*\|\s*Repo\s*\|\s*Licencia\s*\|\s*$',
              r'owner/repo', r'usuario/repositorio', r'example/example', r'tu-org/tu-repo']
plantilla = [p for p in PROHIBIDAS if re.search(p, texto, re.I | re.M)]
res["filas_de_plantilla_publicadas"] = plantilla
res["slugs_que_no_resuelven"] = malos
json.dump(res, open("compose/pasada103_puerta.json","w",encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("\nfilas de plantilla publicadas como dato:", plantilla or "NINGUNA ✅")
print("slugs que NO resuelven:", malos or "NINGUNO ✅")
sys.exit(1 if (malos or plantilla) else 0)
