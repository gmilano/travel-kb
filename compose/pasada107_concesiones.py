#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-M5` -- LA TABLA PUBLICABLE: concesion LEIDA DEL FICHERO para los repos que trajeron LAS
AGUJAS, con el lector v3. CERO confianza en el campo `license` de la API, y CERO confianza en mi
propio lector v1 y v2, que fallaron asi:

🔴 `107-D5` -- el lector v1 resolvia la familia POR NOMBRE SIN ATAR LA VERSION, y **un texto de
   licencia que NOMBRA a otra familia lo derrota**. Tres veces, las tres en la misma direccion:
     MPL-2.0   -> dicho GPL-3.0   (la MPL nombra la GNU GPL en licencias secundarias)
     GPL-2.0   -> dicho GPL-3.0   (sin comprobar la version)
     GPL-3.0   -> dicho AGPL-3.0  (el §13 de la GPL-3.0 se titula «Use with the GNU AFFERO GPL»)
   🔑 **Las tres veces el campo `license` de la API ACERTO y mi instrumento propio fallo.** Esta
   KB trata ese campo como «asercion de tercero» y tiene razon en principio; esta pasada mide que
   en estos tres casos el tercero estaba bien y el propio mal.
🔴 `107-D6` -- el re-lector v2 quito la comprobacion de `%{http_code}` y leyo **«404: Not Found»,
   14 bytes, COMO SI FUERA UN FICHERO DE CONCESION**. El v1 si la comprobaba. **El arreglo fue
   peor que lo arreglado, en un modo nuevo.** Familia de `106-D1` y de `89-D8` de `retail`.
⇒ v3: (a) version atada, (b) familias con nombre propio primero, (c) `%{http_code}` == 200
   OBLIGATORIO, (d) y el TAMANYO se contrasta con la huella empirica de `107-M2` (`Patron 153`).
"""
import re, json, subprocess, hashlib, os, sys
from concurrent.futures import ThreadPoolExecutor
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
exec(open("compose/pasada107_lector_version.py", encoding="utf-8").read().split("# CONTROLES")[0]
     .split("import re, json, subprocess, hashlib, os")[1].split("os.chdir")[1].split("\n",1)[1])
def familia(t):
    return next((f for f, rx in FAM if re.search(rx, t, re.I)), "SIN_FAMILIA_RECONOCIDA")
HUELLA = json.load(open("compose/pasada107_huella_empirica.json", encoding="utf-8"))["107-M2_huella_empirica"]

CTRL = [("Mozilla Public License Version 2.0 ... GNU General Public License, version 2.0","MPL-2.0"),
        ("GNU GENERAL PUBLIC LICENSE Version 2, June 1991","GPL-2.0"),
        ("GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007 ... 13. Use with the GNU Affero General Public License","GPL-3.0"),
        ("GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007","AGPL-3.0"),
        ("Apache License Version 2.0, January 2004","Apache-2.0"),
        ("## ODC Open Database License (ODbL)","ODbL"), ("MIT License Copyright (c) 2026","MIT"),
        ("404: Not Found","SIN_FAMILIA_RECONOCIDA")]
print("=== CONTROLES del lector v3 (incluido el cuerpo de un 404)")
ok=True
for t,esp in CTRL:
    g=familia(t); print(f"  {'✅' if g==esp else '🔴'} {esp:<22} dio {g}"); ok &= g==esp
if not ok: raise SystemExit("🔴 ABORTA: controles del v3")

SLUGS = ["itsleeds/UK2GTFS","planarnetwork/transxchange2gtfs","danbillingsley/TransXChange2GTFS",
    "HTenkanen/transx2gtfs","Transporter-Project/transxchange-to-gtfs","schurch/ferry-timetable-parser",
    "stev-0/TransXChange2GTFS","aclong/docker_for_transx_to_gtfs_conversion","bustimes/bustimes.org",
    "ciaranmccormick/pytxc","airtechzone/ndc-xml-172","open-ndc/ndc-validator","airtechzone/ndc-json-172",
    "jinahya/iata-ndc-bind-2133-javax","chrisstina/ndc-json2xml","damadov/iata-ndc-java-api",
    "fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator","mbarrera00/RosettaAir"]
GRAFIAS = ["LICENSE","LICENSE.txt","LICENSE.md","LICENCE","LICENCE.txt","COPYING","COPYING.txt",
           "LICENSE-MIT","LICENSE-APACHE","NOTICE","LICENSE.rst","COPYRIGHT","DESCRIPTION"]
RAMAS = ["main","master"]
def trae(a):
    s,r,g = a
    p=subprocess.run(["curl","-s","--max-time","20","-w","\n%{http_code}",
                      f"https://raw.githubusercontent.com/{s}/{r}/{g}"],capture_output=True,text=True)
    if p.returncode!=0: return (s,r,g,None,None)
    q=p.stdout.rsplit("\n",1)
    if len(q)!=2: return (s,r,g,None,None)
    return (s,r,g,q[1].strip(),q[0])
fich={}
with ThreadPoolExecutor(max_workers=16) as ex:
    for s,r,g,cod,cuerpo in ex.map(trae,[(s,r,g) for s in SLUGS for r in RAMAS for g in GRAFIAS]):
        if cod!="200" or not cuerpo or not cuerpo.strip(): continue     # 107-D6: el codigo MANDA
        b=cuerpo.encode("utf-8","replace"); f=familia(cuerpo)
        coincide = (f in HUELLA and abs(len(b)-HUELLA[f]["moda"])<=3)
        fich.setdefault(s,{})[f"{r}/{g}"]={"bytes":len(b),"sha12":hashlib.sha256(b).hexdigest()[:12],
            "familia":f,"huella_coincide":coincide,"primeras":" ".join(cuerpo.split())[:110]}
print(f"\n=== CONCESION LEIDA DEL FICHERO ({len(SLUGS)} repos x {len(RAMAS)} x {len(GRAFIAS)})")
tabla={}
for s in SLUGS:
    h=fich.get(s,{})
    if not h:
        print(f"  🔴 {s:<52} SIN CONCESION en {len(GRAFIAS)}x{len(RAMAS)}")
        tabla[s]={"familia":"NINGUNA","nota":f"sin fichero de concesion en {len(GRAFIAS)} grafias x {len(RAMAS)} ramas"}
        continue
    pr=sorted(h.items(), key=lambda kv: (kv[1]["familia"]=="SIN_FAMILIA_RECONOCIDA", -kv[1]["bytes"]))
    ruta,x=pr[0]
    tabla[s]={"familia":x["familia"],"bytes":x["bytes"],"sha12":x["sha12"],"ruta":ruta,
              "huella_coincide":x["huella_coincide"],"rutas_todas":sorted(h),
              "primeras":x["primeras"]}
    hm = "✅huella" if x["huella_coincide"] else ("—" if x["familia"] not in HUELLA else "⚠️tamanyo")
    print(f"  {x['familia']:<22} {x['bytes']:>7} B {x['sha12']} {hm:<9} {s}  [{ruta}]")
json.dump({"107-M5_tabla_publicable":tabla,"grafias":GRAFIAS,"ramas":RAMAS,
           "lector":"v3: version atada + nombre propio primero + http_code 200 + contraste de huella"},
          open("compose/pasada107_concesiones.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("\n  escrito compose/pasada107_concesiones.json")
