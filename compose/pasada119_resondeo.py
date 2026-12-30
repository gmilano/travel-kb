#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P2 -- re-sondeo del censo de ausencias de la 117. RED: solo raw.githubusercontent.com.

Juego de rutas SELLADO en el sobre: LICENSE, LICENSE.md, LICENSE.txt, package.json,
pyproject.toml x ramas main y master = 10 por slug. 56 slugs = 560 peticiones.
🔴 Un negativo en 10 rutas NO es un negativo en 62: toda ausencia se publica como
«ausente en 10 rutas», nunca como «sin concesion». Lo exige el sobre.

`curl -sI` es 403 en este entorno (17.a pasada): se usa -o /dev/null -w '%{http_code}'
para el codigo, y una descarga normal para el cuerpo.
"""
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pasada119_lector_abierto import lee_concesion

CEN = json.load(open("/home/user/travel-kb/compose/pasada117_p1_resultado.json", encoding="utf-8"))
SLUGS = sorted([f["slug"] for f in CEN["filas"] if not f.get("RECUPERA")])
RUTAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "package.json", "pyproject.toml"]
RAMAS = ["main", "master"]

def trae(url):
    r = subprocess.run(["curl", "-s", "--max-time", "20", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True)
    sal = r.stdout
    if "\n" not in sal:
        return None, 0
    cuerpo, _, codigo = sal.rpartition("\n")
    try: codigo = int(codigo.strip())
    except ValueError: codigo = 0
    return (cuerpo if codigo == 200 else None), codigo

filas, peticiones = [], 0
for s in SLUGS:
    hallazgos, codigos = [], {}
    for rama in RAMAS:
        for ruta in RUTAS:
            url = f"https://raw.githubusercontent.com/{s}/{rama}/{ruta}"
            cuerpo, codigo = trae(url); peticiones += 1
            codigos[f"{rama}/{ruta}"] = codigo
            if cuerpo is not None:
                lec = lee_concesion(cuerpo, ruta)
                lec["ruta"] = f"{rama}/{ruta}"
                hallazgos.append(lec)
    concede = [h for h in hallazgos if h["clase"] == "FAMILIA"]
    filas.append({
      "slug": s,
      "ficheros_hallados_en_10_rutas": len(hallazgos),
      "CONCEDE_HOY": len(concede) > 0,
      "familias": sorted({h["familia"] for h in concede if h["familia"]}),
      "clases": sorted({h["clase"] for h in hallazgos}),
      "detalle": hallazgos,
      "codigos": codigos,
    })
    print(f"  {s}: {len(hallazgos)} ficheros, concede={len(concede)>0}", file=sys.stderr)

conceden = sorted([f["slug"] for f in filas if f["CONCEDE_HOY"]])
desconocidas = [{"slug": f["slug"], "ruta": h["ruta"], "primeros_200B": h.get("primeros_200B", "")}
                for f in filas for h in f["detalle"] if h["clase"] == "FAMILIA DESCONOCIDA"]
no_concede = [{"slug": f["slug"], "ruta": h["ruta"]} for f in filas for h in f["detalle"]
              if h["clase"] == "NO CONCEDE"]
vacios = [{"slug": f["slug"], "ruta": h["ruta"]} for f in filas for h in f["detalle"] if h["clase"] == "VACIO"]

out = {
 "COTA_119_P2": {
   "enunciado": "<= 3 de los 56 tendran concesion legible hoy",
   "denominador": len(SLUGS), "CONCEDEN_HOY": len(conceden), "quienes": conceden,
   "VEREDICTO": "ACIERTO" if len(conceden) <= 3 else "REFUTADA",
 },
 "peticiones": peticiones,
 "rutas_por_slug": len(RUTAS) * len(RAMAS),
 "AVISO_OBLIGADO_DEL_SOBRE": "ausencia aqui = «ausente en 10 rutas», NUNCA «sin concesion». La 117 sondeo 62 rutas.",
 "clase_FAMILIA_DESCONOCIDA": {"cuantas": len(desconocidas), "detalle": desconocidas},
 "clase_NO_CONCEDE": {"cuantas": len(no_concede), "detalle": no_concede},
 "clase_VACIO": {"cuantas": len(vacios), "detalle": vacios},
 "filas": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
