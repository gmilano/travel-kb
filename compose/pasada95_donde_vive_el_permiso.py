#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DONDE VIVE EL PERMISO HOY, si no vive en `licenses.txt` -- pasada 95 (travel).

`G94-6` queda contestado por `pasada95_canal_espejo.py`: 0 de 80 espejos abiertos
publican `licenses.txt`. Esa es una respuesta NEGATIVA, y una respuesta negativa
no es un entregable: un cliente no puede hacer nada con ella.

ESTE INSTRUMENTO CONTESTA LA PREGUNTA UTIL: de los ficheros que el feed SI trae,
cual lleva algo parecido a un permiso o a una atribucion? Se leen las CABECERAS de
`feed_info.txt` y `attributions.txt` -- los dos sitios donde la norma GTFS permite
declarar editor y atribucion -- y se cuenta que columnas aparecen de verdad.

Obligacion 82: lo que se afirma es "esta columna aparece en N de D3 feeds", nunca
"el feed tiene/no tiene licencia".
Obligacion 112: el denominador es D3'' y se declara: feeds de ESTA muestra abiertos.
"""
import json, glob, os, sys, io, zipfile, collections, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

CAT = sys.argv[1]
N = int(os.environ.get("N_MUESTRA", "32"))

fuentes = []
for f in sorted(glob.glob(os.path.join(CAT, "catalogs/sources/gtfs/schedule/*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    u = (d.get("urls") or {})
    if u.get("latest"):
        fuentes.append({"id": d.get("mdb_source_id"), "url": u["latest"],
                        "cc": ((d.get("location") or {}).get("country_code")),
                        "prov": d.get("provider"),
                        "url_licencia_catalogo": u.get("license")})
# Muestra determinista: se toma 1 de cada k para cubrir el catalogo entero,
# no la cabeza (que esta sesgada por `mdb_source_id` = orden de alta).
k = max(1, len(fuentes) // N)
muestra = fuentes[::k][:N]
print(f"D1 = {len(fuentes)} fuentes con espejo | muestra 1 de cada {k} => {len(muestra)}")

def baja(x):
    fd, tmp = tempfile.mkstemp(suffix=".zip"); os.close(fd)
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "70",
                            "--max-filesize", "60000000", "-o", tmp,
                            "-w", "%{http_code}", x["url"]],
                           capture_output=True, text=True, timeout=95)
        code = int(r.stdout.strip() or 0) if r.stdout.strip().isdigit() else 0
        body = open(tmp, "rb").read() if os.path.getsize(tmp) else b""
    except Exception:
        return dict(x, code=0, cabeceras=None)
    finally:
        try: os.unlink(tmp)
        except OSError: pass
    if code != 200 or not body:
        return dict(x, code=code, cabeceras=None)
    try:
        z = zipfile.ZipFile(io.BytesIO(body))
        nombres = z.namelist()
        cab = {}
        for interes in ("feed_info.txt", "attributions.txt", "agency.txt"):
            for n in nombres:
                if n.rsplit("/", 1)[-1].lower() == interes:
                    with z.open(n) as fh:
                        linea = fh.readline().decode("utf-8-sig", "replace").strip()
                    cab[interes] = [c.strip().strip('"') for c in linea.split(",")]
                    break
        return dict(x, code=code, nombres=nombres, cabeceras=cab)
    except (zipfile.BadZipFile, KeyError, OSError):
        return dict(x, code=code, cabeceras=None)

with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(baja, muestra))

abiertos = [r for r in res if r.get("cabeceras") is not None]
D3 = len(abiertos)
print(f"D3'' (abiertos y con cabeceras leidas) = {D3} de {len(res)} intentos")
print()
print("=" * 96)
print("QUE COLUMNAS TRAEN DE VERDAD LOS DOS FICHEROS DONDE LA NORMA ADMITE ATRIBUCION")
print("=" * 96)
for fich in ("feed_info.txt", "attributions.txt"):
    tiene = [r for r in abiertos if fich in r["cabeceras"]]
    print(f"\n  `{fich}` presente en {len(tiene)} de {D3} feeds abiertos")
    cols = collections.Counter()
    for r in tiene:
        for c in r["cabeceras"][fich]: cols[c] += 1
    for c, n in cols.most_common():
        marca = "  🔑 PERMISO" if ("licen" in c.lower() or "attribu" in c.lower()
                                   or "copyright" in c.lower()) else ""
        print(f"    {c:<34}{n:>4} de {len(tiene)}{marca}")

print()
print("=" * 96)
print("EL CATALOGO FRENTE AL FEED -- DOS AFIRMACIONES, DOS DUENYOS")
print("=" * 96)
con_cat = [r for r in abiertos if r.get("url_licencia_catalogo")]
lic_txt = [r for r in abiertos
           if any(n.rsplit("/", 1)[-1].lower() == "licenses.txt" for n in r.get("nombres", []))]
print(f"  feeds abiertos ............................................ {D3}")
print(f"  con `urls.license` en el CATALOGO (lo afirma MobilityData) . {len(con_cat)}"
      f"  ({100.0*len(con_cat)/D3:.2f} % de D3'')" if D3 else "")
print(f"  con `licenses.txt` DENTRO del zip (lo afirma EL PRODUCTOR) . {len(lic_txt)}"
      f"  ({100.0*len(lic_txt)/D3:.2f} % de D3'')" if D3 else "")
print()
print("  🔑 La diligencia de hoy se resuelve por el CATALOGO o no se resuelve. El")
print("     fichero de la norma no esta en el campo, y el campo del catalogo cubre")
print("     una parte. Ese delta es el riesgo que un engagement hereda.")
for r in con_cat[:6]:
    print(f"     ej. {r['id']} {r['cc']}: {str(r['url_licencia_catalogo'])[:78]}")
