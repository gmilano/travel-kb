#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🥇🥇🥇 `104-M5` -- LA CONCESION VACIA: un fichero puede NO CONTENER NINGUNA CONCESION
y ser leido como `MIT` por todos los instrumentos de esta KB. pasada 104 (travel).

MECANISMO: `FAMILIAS` casa `\\bMIT License\\b`, que es **EL TITULO**. Un fichero con el
titulo y la linea de copyright, SIN el parrafo operativo ("Permission is hereby granted,
free of charge..."), **no concede nada** y sin embargo sale `MIT`.

CASO QUE LO DESTAPO: `salaamalykum/Chinese-Muslim-Travel`, `main/LICENSE`, **45 B**:
    MIT License\\n\\nCopyright (c) 2026 Salaamalykum\\n
Es la firma que `retail` midio en su pasada 89 (ficheros de PARAMETROS de plantilla de
licencia de GitHub, 43-64 B) -- pero aqui NO cae en el residuo `UNKNOWN`: cae en
**PERMISIVA VERIFICADA**, que es el lado caro del error.
"""
import json, re, os, subprocess, collections

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# el parrafo OPERATIVO de cada familia permisiva: sin el, no hay concesion
OPERATIVO = {
 "MIT":          r'Permission is hereby granted, free of charge',
 "Apache-2.0":   r'Licensed under the Apache License|TERMS AND CONDITIONS FOR USE',
 "BSD-3-Clause": r'Redistribution and use in source and binary forms',
 "BSD-2-Clause": r'Redistribution and use in source and binary forms',
 "ISC":          r'Permission to use, copy, modify',
}
def cuerpo(slug, ruta):
    r = subprocess.run(["curl","-sL","--max-time","25",
        f"https://raw.githubusercontent.com/{slug}/{ruta}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

d = json.load(open("compose/pasada104_dataset_resultado.json", encoding="utf-8"))
conc = d["104-P4b"]["concesiones"]
cand = {s: r for s, r in conc.items()
        if isinstance(r, dict) and "bytes" in r and r["concesion"] in OPERATIVO}
print(f"=== denominador: {len(cand)} ficheros clasificados en una familia PERMISIVA con parrafo operativo conocido")
vacias, llenas, errores = [], [], []
for s, r in sorted(cand.items()):
    t = cuerpo(s, r["ruta"])
    if t is None: errores.append(s); continue
    rx = OPERATIVO[r["concesion"]]
    if re.search(rx, t, re.I | re.S): llenas.append((s, r))
    else:
        vacias.append({"slug": s, "familia_leida": r["concesion"], "bytes": r["bytes"],
                       "huella": r["huella"], "ruta": r["ruta"],
                       "contenido": t.strip().replace("\n", "\\n")[:120]})
print(f"    CON parrafo operativo (concesion de verdad): {len(llenas)}")
print(f"    🔴 SIN parrafo operativo (NO CONCEDEN NADA):  {len(vacias)}")
print(f"    errores de red: {len(errores)}")
print(f"    suma comprobada: {len(llenas)+len(vacias)+len(errores)} = {len(cand)}")
for v in vacias:
    print(f"\n    🔴 {v['slug']}")
    print(f"       leida como `{v['familia_leida']}` · {v['bytes']} B · {v['huella']} · {v['ruta']}")
    print(f"       contenido COMPLETO: «{v['contenido']}»")
tam = sorted(r["bytes"] for _, r in llenas)
print(f"\n    tamanyo de las que SI conceden: min={tam[0] if tam else None} max={tam[-1] if tam else None}")
print(f"    tamanyo de las VACIAS: {[v['bytes'] for v in vacias]}")
json.dump({"denominador": len(cand), "con_concesion": len(llenas), "sin_concesion": len(vacias),
           "errores": errores, "vacias": vacias,
           "mecanismo": "FAMILIAS casa el TITULO (\\bMIT License\\b), no el parrafo operativo"},
          open("compose/pasada104_grant_vacio.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada104_grant_vacio.json")
