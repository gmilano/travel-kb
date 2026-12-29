#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Adopcion medida EN EL ZIP -- pasada 96 (travel). Resuelve `96-P2`, `96-P3`, `96-P4`.

Lee la muestra CONGELADA por `pasada96_censo_adopcion.py` (semilla 96) y, para
cada feed: descarga por el canal ESPEJO, abre el zip DESDE MEMORIA, lee su tabla
de contenidos y, si hay `feed_info.txt`, lee la CABECERA y el VALOR de
`feed_license`.

🔴 EL ZIP NUNCA TOCA EL DISCO (`BytesIO`). La 95 bajo 722 MB al disco por
   descubrir tarde que `Range` esta anulado en este proxy (`95-D3`).
🔴 `--max-filesize` lo aplica el CLIENTE con el `Content-Length`: los feeds que
   lo superan se CUENTAN Y SE DECLARAN, no se ocultan. Sesgan la muestra hacia
   feeds pequenyos y eso se publica con la cifra.
🔴 `95-D4`: un `000` NO se lee como «el dominio esta caido».
"""
import json, io, csv, re, sys, collections, pathlib, concurrent.futures as cf
import importlib.util

spec = importlib.util.spec_from_file_location(
    "censo", "/home/user/travel-kb/compose/pasada96_censo_adopcion.py")

# Se reutilizan las funciones del censo SIN reescribirlas (obligacion 114).
import subprocess, zipfile
sys.argv = ["censo"]
_src = pathlib.Path("compose/pasada96_censo_adopcion.py").read_text(encoding="utf-8")
_corte = _src.index("autotest()\n\n# ----")
_mod = {}
exec(compile(_src[:_corte], "pasada96_censo_adopcion.py", "exec"), _mod)
http, abrir, leer_feed_info, clase_valor = (
    _mod["http"], _mod["abrir"], _mod["leer_feed_info"], _mod["clase_valor"])
N_MIN = _mod["N_MIN_ADOPCION"]
print(f"  ✅ heredadas 4 funciones del censo SIN reescribirlas; n_min={N_MIN}")

M = json.loads(pathlib.Path("compose/pasada96_muestra.json").read_text())
FICHEROS_INTERES = ["licenses.txt", "attributions.txt", "feed_info.txt",
                    "agency.txt", "translations.txt", "fare_attributes.txt"]


def uno(reg, f):
    d = {"region": reg, "id": f["id"], "cc": f["cc"], "prov": f["prov"],
         "url_licencia_catalogo": f["url_licencia"]}
    code, body, err = http(f["url"])
    d["code"] = code
    d["bytes"] = len(body)
    d["err"] = err[:70] if err else ""
    d["e3"] = bool(code == 200 and body)
    if not d["e3"]:
        d["e4"] = d["e5"] = False
        return d
    z, nombres, zerr = abrir(body)
    if z is None:
        d.update({"e4": False, "e5": False, "zerr": zerr})
        return d
    base = [n.rsplit("/", 1)[-1].lower() for n in nombres]
    d["e4"] = True
    d["n_ficheros"] = len(nombres)
    for fi in FICHEROS_INTERES:
        d[f"tiene_{fi}"] = fi in base
    tiene_fi, cols, val = leer_feed_info(z, nombres)
    d["e5"] = bool(tiene_fi)
    d["cols_feed_info"] = cols
    d["feed_license"] = val
    d["clase_valor"] = clase_valor(val)
    # `licenses.txt`: si esta, se lee su cabecera (la 95 lo midio 0 de 80)
    if d.get("tiene_licenses.txt"):
        ruta = next(n for n in nombres if n.rsplit("/", 1)[-1].lower() == "licenses.txt")
        try:
            t = z.read(ruta).decode("utf-8-sig", "replace")
            d["licenses_txt_cabecera"] = (list(csv.reader(io.StringIO(t))) or [[]])[0]
        except Exception as e:
            d["licenses_txt_cabecera"] = f"ilegible: {e}"
    return d


tareas = [(r, f) for r, v in M["muestra"].items() for f in v]
print(f"  descargando {len(tareas)} feeds por el canal ESPEJO, 8 en paralelo...")
res = []
hecho = 0
with cf.ThreadPoolExecutor(max_workers=8) as ex:
    for d in ex.map(lambda t: uno(*t), tareas):
        res.append(d)
        hecho += 1
        if hecho % 20 == 0:
            print(f"    {hecho}/{len(tareas)}", flush=True)
pathlib.Path("compose/pasada96_adopcion_resultado.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"  guardado: compose/pasada96_adopcion_resultado.json ({len(res)} filas)")
