#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-D3`: el lector PARA en el primer fichero de concesion hallado. Un repositorio con
concesion DOBLE (`LICENSE-MIT` + `LICENSE-APACHE`, convencion de Rust) se publica como simple,
y CUAL de las dos mitades sale depende del ORDEN de la lista de nombres.
Esta sonda NO para: pide las dos mitades a TODOS los repos leidos, y cuenta."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open("compose/pasada112_concesiones.json", encoding="utf-8"))
PARES = [("LICENSE-MIT","LICENSE-APACHE"),("LICENSE-MIT","LICENSE-APACHE-2.0"),
         ("LICENSE-MIT.md","LICENSE-APACHE.md"),("LICENSE-MIT.txt","LICENSE-APACHE.txt")]
def cod(slug, rama, nombre):
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",
                        f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"],
                       capture_output=True, text=True, timeout=45)
    return p.stdout.strip()
dobles = []
for r in d["lecturas"]:
    s = r["slug"]; rama = (r["ruta"] or "main/").split("/")[0] or "main"
    for a, b in PARES:
        ca, cb = cod(s, rama, a), cod(s, rama, b)
        if ca == "200" and cb == "200":
            dobles.append({"slug": s, "rama": rama, "ficheros": [a, b],
                           "publicado_por_el_lector": r["familia_fichero"], "api": r["lic_api"]})
            print(f"  🔴 DOBLE  {s:<44} {a} + {b}  · lector dijo {r['familia_fichero']} · api {r['lic_api']}")
            break
print(f"\n=== repos con concesion DOBLE por fichero: {len(dobles)} de {len(d['lecturas'])}")
json.dump({"dobles": dobles, "denominador": len(d["lecturas"]),
           "defecto": "el lector para en el primer nombre que da 200; con LICENSE-MIT antes que "
                      "LICENSE-APACHE en la lista, un repo doble sale MIT y la API dice Apache-2.0: "
                      "ninguno de los dos canales ve la DISYUNCION"},
          open("compose/pasada112_dual.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
