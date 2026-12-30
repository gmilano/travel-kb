#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P2a -- la mitad NUEVA de la nominacion 3: el repositorio HERMANO bajo OTRO dueno.

Precedente: `yealexchen/flyai` (sin concesion en 52 rutas, pasada 117) tiene un hermano
`alibaba-flyai/flyai-skill` MIT con 1322 estrellas (pasada 118). Un slug no es un producto.

Operador SELLADO en el sobre: `<nombre-del-repo> in:name`, el nombre tomado del slug del
censo, y la concesion del hermano se LEE DEL FICHERO, nunca del campo `license`.
Control obligatorio: el propio slug aparece en su busqueda por nombre (positivo) y un
nombre inventado no devuelve nada (negativo).
119-D2 (medido esta pasada): `master` es ALIAS de `main` en repos que solo tienen `main`,
asi que aqui se sondea una sola rama por nombre y se dice.
"""
import json, subprocess, time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pasada119_lector_abierto import lee_concesion

CEN = json.load(open("/home/user/travel-kb/compose/pasada117_p1_resultado.json", encoding="utf-8"))
SLUGS = sorted([f["slug"] for f in CEN["filas"] if not f.get("RECUPERA")])

def busca_nombre(nombre):
    r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", "q=%s in:name" % nombre, "-f", "per_page=30",
                        "--jq", '.items[] | "\(.full_name)\t\(.stargazers_count)\t\(.license.spdx_id)"'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return [], r.stderr.strip()[:150]
    out = []
    for l in r.stdout.splitlines():
        p = l.split("\t")
        if len(p) == 3:
            out.append({"slug": p[0], "estrellas": int(p[1]) if p[1].isdigit() else 0, "spdx_API": p[2]})
    return out, None

def trae(url):
    r = subprocess.run(["curl", "-s", "--max-time", "20", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True)
    s = r.stdout
    if "\n" not in s: return None
    cuerpo, _, cod = s.rpartition("\n")
    return cuerpo if cod.strip() == "200" else None

# --- control del canal, los dos sentidos, ANTES de usar nada (140) ---
ctrl_pos, e1 = busca_nombre("flyai")
ctrl_neg, e2 = busca_nombre("zzqxinventadonoexistetravelkb")
CTRL = {"positivo_flyai_devuelve": len(ctrl_pos), "error_pos": e1,
        "el_propio_slug_aparece": any(x["slug"].lower() == "yealexchen/flyai" for x in ctrl_pos),
        "negativo_espera_0": len(ctrl_neg), "error_neg": e2}

filas = []
for s in SLUGS:
    dueno, nombre = s.split("/", 1)
    cands, err = busca_nombre(nombre)
    hermanos = [c for c in cands if c["slug"].lower() != s.lower()
                and c["slug"].split("/", 1)[1].lower() == nombre.lower()]
    # se LEE la concesion de los hermanos con mas estrellas (tope 3 por slug, por coste)
    hermanos.sort(key=lambda c: -c["estrellas"])
    leidos = []
    for h in hermanos[:3]:
        lec = None
        for ruta in ("LICENSE", "LICENSE.md", "package.json"):
            cuerpo = trae(f"https://raw.githubusercontent.com/{h['slug']}/HEAD/{ruta}")
            if cuerpo is not None:
                l = lee_concesion(cuerpo, ruta)
                if l["clase"] == "FAMILIA":
                    lec = dict(l, ruta=f"HEAD/{ruta}"); break
                lec = dict(l, ruta=f"HEAD/{ruta}")
        leidos.append({**h, "concesion_LEIDA": lec})
    concede = [h for h in leidos if h["concesion_LEIDA"] and h["concesion_LEIDA"]["clase"] == "FAMILIA"]
    filas.append({"slug_del_censo": s, "nombre": nombre,
                  "hermanos_con_el_MISMO_nombre_y_OTRO_dueno": len(hermanos),
                  "leidos": leidos, "HERMANOS_QUE_CONCEDEN": len(concede), "error": err})
    print(f"  {s}: {len(hermanos)} hermanos, {len(concede)} conceden", file=sys.stderr)
    time.sleep(2.5)

con_hermano_que_concede = [f for f in filas if f["HERMANOS_QUE_CONCEDEN"] > 0]
out = {
 "COTA_119_P2a": {
   "enunciado": ">= 1 de los 56 tendra un hermano bajo OTRO dueno que SI concede",
   "denominador": len(SLUGS),
   "SLUGS_CON_HERMANO_QUE_CONCEDE": len(con_hermano_que_concede),
   "quienes": [{"censo": f["slug_del_censo"],
                "hermanos": [{"slug": h["slug"], "estrellas": h["estrellas"],
                              "familia_LEIDA": h["concesion_LEIDA"]["familia"],
                              "ruta": h["concesion_LEIDA"]["ruta"],
                              "spdx_API": h["spdx_API"]}
                             for h in f["leidos"]
                             if h["concesion_LEIDA"] and h["concesion_LEIDA"]["clase"] == "FAMILIA"]}
               for f in con_hermano_que_concede],
   "VEREDICTO": "ACIERTO" if len(con_hermano_que_concede) >= 1 else "REFUTADA",
 },
 "CONTROL_DEL_CANAL": CTRL,
 "slugs_con_algun_hermano_de_mismo_nombre": len([f for f in filas if f["hermanos_con_el_MISMO_nombre_y_OTRO_dueno"] > 0]),
 "filas": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
