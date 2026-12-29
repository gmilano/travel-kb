#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-P3` -- nominacion 3 de la 106: UN LECTOR QUE LEA MAS DE UN FICHERO POR REPOSITORIO.
Denominador 14, RE-DERIVADO aqui del artefacto (obligacion 116): las filas que `106-D6` clasifico
como `KB_CORRECTA`, que son las que publican DOBLE concesion. El artefacto tiene 17 veredictos;
14 son `KB_CORRECTA` y esas son las del sello. Se comprueba en codigo y se imprime.

🔴 `89-D9` de `retail`, comprado y luego no aplicado alli: una sonda de CUATRO grafias casi publica
   dos Apache-2.0 como repos sin licencia. Aqui se barren 20 grafias x 2 ramas, con la grafia
   BRITANICA (`LICENCE`) y `COPYING` incluidas, porque esta KB ya tiene filas en las dos.
🔴 `retail` 16 pasadas: `curl -sI` es 403 en este entorno. Se usa `-o /dev/null -w '%{http_code}'`
   para existencia y una descarga aparte para los bytes.
"""
import json, os, subprocess, collections
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

V = json.load(open("compose/pasada106_cc_filas.json", encoding="utf-8"))["veredicto_por_fila"]
SLUGS = sorted(s for s, x in V.items() if x["clase"] == "KB_CORRECTA")
print(f"=== DENOMINADOR re-derivado: {len(SLUGS)} filas `KB_CORRECTA` de {len(V)} veredictos "
      f"(sello: 14)  {'✅' if len(SLUGS)==14 else '🔴 CAMBIO'}")

GRAFIAS = ["LICENSE","LICENSE.txt","LICENSE.md","LICENCE","LICENCE.txt","LICENCE.md",
           "COPYING","COPYING.txt","COPYRIGHT","NOTICE","LICENSE-MIT","LICENSE-APACHE",
           "LICENSES/CC-BY-4.0.txt","LICENSES/CC0-1.0.txt","LICENSES/MIT.txt",
           "LICENSE.CC-BY-4.0","DATA_LICENSE","data/LICENSE","LICENSE-DATA","LICENSE.data"]
RAMAS = ["main","master"]

def trae(args):
    slug, rama, g = args
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{g}"
    p = subprocess.run(["curl","-s","--max-time","25","-w","\n%{http_code}",url],
                       capture_output=True, text=True)
    if p.returncode != 0: return (slug, rama, g, None, None)
    partes = p.stdout.rsplit("\n", 1)
    if len(partes) != 2: return (slug, rama, g, None, None)
    cuerpo, cod = partes
    return (slug, rama, g, cod.strip(), cuerpo)

tareas = [(s, r, g) for s in SLUGS for r in RAMAS for g in GRAFIAS]
print(f"    sondeo: {len(SLUGS)} repos x {len(RAMAS)} ramas x {len(GRAFIAS)} grafias = {len(tareas)}")
hallados = collections.defaultdict(dict)
with ThreadPoolExecutor(max_workers=16) as ex:
    for slug, rama, g, cod, cuerpo in ex.map(trae, tareas):
        if cod == "200" and cuerpo is not None and len(cuerpo.strip()) > 0:
            import hashlib
            b = cuerpo.encode("utf-8", "replace")
            hallados[slug][f"{rama}/{g}"] = {"bytes": len(b),
                                             "sha12": hashlib.sha256(b).hexdigest()[:12],
                                             "primeras": " ".join(cuerpo.split())[:110]}

# contenidos DISTINTOS: dos rutas con el mismo sha son EL MISMO fichero (main y master a la vez)
print("\n=== resultado por repositorio")
res = {}
for s in SLUGS:
    h = hallados.get(s, {})
    por_sha = collections.defaultdict(list)
    for ruta, v in h.items(): por_sha[v["sha12"]].append(ruta)
    distintos = len(por_sha)
    res[s] = {"rutas_200": sorted(h), "contenidos_distintos": distintos,
              "por_sha": {k: {"rutas": v, "bytes": h[v[0]]["bytes"],
                              "primeras": h[v[0]]["primeras"]} for k, v in por_sha.items()}}
    marca = "✅ DOS O MAS" if distintos >= 2 else ("· uno" if distintos == 1 else "🔴 NINGUNO")
    print(f"  {marca:<12} {s}  ({distintos} contenido(s) distinto(s), {len(h)} ruta(s) 200)")
    for sha, v in res[s]["por_sha"].items():
        print(f"        {sha}  {v['bytes']:>6} B  {v['rutas'][:3]}")
        print(f"          :: {v['primeras'][:95]}")

dos = [s for s in SLUGS if res[s]["contenidos_distintos"] >= 2]
uno = [s for s in SLUGS if res[s]["contenidos_distintos"] == 1]
cero = [s for s in SLUGS if res[s]["contenidos_distintos"] == 0]
n = len(SLUGS)
print(f"\n=== `107-P3a` AMBOS ficheros alcanzables por raw: {len(dos)} de {n} = {len(dos)/n:.4f}")
print(f"    bar sellado: >= 0,50 (>= 7). Falsador: <= 6")
e3a = "ACIERTO" if len(dos) >= 7 else "REFUTADA"
print(f"    VEREDICTO: {e3a}")
print(f"\n=== `107-P3b` segunda concesion SOLO EN PROSA (un solo fichero alcanzable, o ninguno):"
      f" {len(uno)+len(cero)} de {n} = {(len(uno)+len(cero))/n:.4f}")
print(f"    (desglose: {len(uno)} con UN fichero, {len(cero)} con NINGUNO)")
print(f"    bar sellado: [0,07 , 0,50] = 1 a 7 de 14. Falsador de DOS LADOS: 0 o >= 8")
k = len(uno) + len(cero)
e3b = "ACIERTO" if 1 <= k <= 7 else "REFUTADA"
print(f"    VEREDICTO: {e3b}")
json.dump({"denominador": n, "slugs": SLUGS,
           "107-P3a": {"bar": ">= 0,50 (>=7)", "medido": len(dos), "tasa": round(len(dos)/n,4),
                       "estado": e3a, "ambos": dos},
           "107-P3b": {"bar": "[0,07 , 0,50] = 1 a 7", "medido": k, "tasa": round(k/n,4),
                       "estado": e3b, "un_fichero": uno, "ningun_fichero": cero},
           "grafias": GRAFIAS, "ramas": RAMAS, "por_repo": res},
          open("compose/pasada107_dos_ficheros.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_dos_ficheros.json")
