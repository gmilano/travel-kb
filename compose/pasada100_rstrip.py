#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`100-P1` -- el `rstrip()` sobre las huellas publicadas. Pasada 100 (travel).

Nominacion 1 de la 99, con DOS correcciones medidas antes de sellar:
  (1) el denominador NO es 26: es `100-M2` = **30** (la 99 publico 4 nuevas).
  (2) la premisa *"cero red: los bytes ya estan descargados"* es **FALSA**
      (`100-M5`): en el clon hay 0 cuerpos. Esta pasada BAJA los bytes.

Se calculan TRES huellas por fichero:
   H_crudo   = sha256(bytes tal como se sirven)      <- `Patron 131`
   H_rstrip  = sha256(bytes.rstrip())                 <- el metodo de `98-D7`
   H_rstripn = sha256(bytes.rstrip(b'\\n'))            <- solo saltos finales
y se cuentan los BLANCOS FINALES, que es el rasgo que la 99 atribuye al `riege`.

🔴 `curl -sI` es 403 en este entorno (vigesimosegunda pasada): se usa
   `curl -s -o fichero -w '%{http_code}'`.
🔴 `89-D9`/`99-D9`: el barrido es de MUCHAS grafias x DOS ramas. Cuatro grafias
   "porque es rapido" es el error que esta KB compro y no aplico.
"""
import re, os, sys, json, hashlib, subprocess, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

LOC = carga("compose/pasada100_medida_local.py", "loc100")

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "license","license.md","license.txt","licence","licence.md","licence.txt",
           "COPYING","COPYING.txt","COPYRIGHT","NOTICE","NOTICE.txt",
           "LICENSE-MIT","LICENSE-APACHE","LICENSE.rst","docs/LICENSE","LICENSE-2.0.txt"]
RAMAS = ["main","master"]
RE_RUTA = re.compile(r'`((?:main|master)?/?(?:LICEN[CS]E|COPYING|NOTICE)[\w./-]*)`', re.I)
RE_BYTES = re.compile(r'([0-9][0-9.,]*)\s*B\b')

def a_entero(s):
    s = s.strip().replace(".", "").replace(",", "")
    try: return int(s)
    except Exception: return None

def baja(slug, ruta, rama=None):
    url = (f"https://raw.githubusercontent.com/{slug}/{rama}/{ruta}" if rama
           else f"https://raw.githubusercontent.com/{slug}/{ruta}")
    dest = "/tmp/_h100.bin"
    try:
        r = subprocess.run(["curl","-s","-o",dest,"-w","%{http_code}",url],
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return "timeout", None
    if (r.stdout or "").strip() != "200": return (r.stdout or "").strip(), None
    return "200", open(dest,"rb").read()

def sonda(slug, ruta_pub):
    intentos = 0
    if ruta_pub:
        r = ruta_pub
        if r.split("/")[0] in RAMAS:
            c, b = baja(slug, "/".join(r.split("/")[1:]), r.split("/")[0]); intentos += 1
            if b is not None: return b, r, intentos
        for rama in RAMAS:
            c, b = baja(slug, r, rama); intentos += 1
            if b is not None: return b, f"{rama}/{r}", intentos
    for rama in RAMAS:
        for g in GRAFIAS:
            c, b = baja(slug, g, rama); intentos += 1
            if b is not None: return b, f"{rama}/{g}", intentos
    return None, None, intentos

if __name__ == "__main__":
    c1, c2 = LOC.afirmaciones()
    af = ([{"canal":1,"fichero":f,"linea":i,"slug":s,"sha":h,"texto":t} for f,i,s,h,t in c1] +
          [{"canal":2,"fichero":f,"linea":i,"slug":s,"sha":h,"texto":t} for f,i,s,h,t in c2])
    for a in af:
        rs = [r for r in RE_RUTA.findall(a["texto"])
              if not r.lower().startswith("license-file")]   # 99-D1
        a["ruta_pub"] = rs[0] if rs else None
        bs = [a_entero(x) for x in RE_BYTES.findall(a["texto"])]
        bs = [b for b in bs if b and b > 40]
        a["bytes_pub"] = bs[0] if bs else None
    print(f"AFIRMACIONES ({'100-M2'}): {len(af)}  "
          f"(canal 1: {sum(1 for a in af if a['canal']==1)} · "
          f"canal 2: {sum(1 for a in af if a['canal']==2)})")
    print(f"  CON ruta publicada: {sum(1 for a in af if a['ruta_pub'])} · "
          f"SIN ruta: {sum(1 for a in af if not a['ruta_pub'])}  (obligación 117)\n")

    res = []
    for a in af:
        b, ruta_real, intentos = sonda(a["slug"], a["ruta_pub"])
        if b is None:
            res.append({**a, "estado":"NO_SE_PUDO_LEER", "intentos":intentos}); 
            print(f"  🔴 NO_SE_PUDO_LEER      {a['slug']:<42} ({intentos} intentos)")
            continue
        h_crudo  = hashlib.sha256(b).hexdigest()
        h_rstrip = hashlib.sha256(b.rstrip()).hexdigest()
        h_rsn    = hashlib.sha256(b.rstrip(b"\n")).hexdigest()
        cola = len(b) - len(b.rstrip())
        esp = a["sha"].lower()
        rep_crudo  = h_crudo.startswith(esp)
        rep_rstrip = h_rstrip.startswith(esp)
        cambia = (h_crudo != h_rstrip)
        res.append({**a, "estado":"LEIDO", "ruta_real":ruta_real, "intentos":intentos,
                    "bytes_real":len(b), "h_crudo":h_crudo[:12], "h_rstrip":h_rstrip[:12],
                    "h_rstrip_n":h_rsn[:12], "cola_blancos":cola,
                    "reproduce_crudo":rep_crudo, "reproduce_rstrip":rep_rstrip,
                    "rstrip_cambia":cambia})
        m = "✅" if rep_crudo else "🔴"
        print(f"  {m} {a['slug']:<42} {len(b):>6} B  pub={esp[:12]} crudo={h_crudo[:12]}"
              f" rstrip={h_rstrip[:12]} cola={cola} {'CAMBIA' if cambia else 'igual'}")

    leidos = [r for r in res if r["estado"] == "LEIDO"]
    n = len(leidos)
    cambian   = [r for r in leidos if r["rstrip_cambia"]]
    cola_gt1  = [r for r in cambian if r["cola_blancos"] > 1]
    rep_crudo = [r for r in leidos if r["reproduce_crudo"]]
    rep_rstr  = [r for r in leidos if r["reproduce_rstrip"]]

    print("\n" + "="*78)
    print(f"RESULTADO sobre {n} leídos de {len(af)} afirmaciones")
    print("="*78)
    print(f"  `100-P1a`  rstrip() CAMBIA la huella : {len(cambian)} de {n}"
          f"   (n_min sellado = 27)  -> {'✅ ACIERTO' if len(cambian) >= 27 else '🔴 REFUTADA'}")
    print(f"  `100-P1b`  de ésas, con MÁS de 1 blanco final: {len(cola_gt1)}"
          f"   (bar sellado ≤ 5)  -> {'✅ ACIERTO' if len(cola_gt1) <= 5 else '🔴 REFUTADA'}")
    print(f"  `100-P1c`  reproducen SIN rstrip()    : {len(rep_crudo)} de {n}"
          f"   (n_min sellado = 27)  -> {'✅ ACIERTO' if len(rep_crudo) >= 27 else '🔴 REFUTADA'}")
    print(f"       reproducen CON rstrip()          : {len(rep_rstr)} de {n}")
    dist = collections.Counter(r["cola_blancos"] for r in leidos)
    print(f"\n  distribución de BLANCOS FINALES: {dict(sorted(dist.items()))}")
    print(f"  🔑 ficheros que terminan en exactamente 1 blanco: {dist.get(1,0)}"
          f" · en 0 blancos: {dist.get(0,0)} · en >1: {sum(v for k,v in dist.items() if k>1)}")
    for r in cola_gt1:
        print(f"     cola={r['cola_blancos']}  {r['slug']}  ({r['fichero']}:{r['linea']})")
    nolee = [r for r in res if r["estado"] != "LEIDO"]
    if nolee:
        print(f"\n  🔴 NO LEÍDOS ({len(nolee)}): " + ", ".join(r["slug"] for r in nolee))
    json.dump(res, open("compose/pasada100_rstrip_resultado.json","w"), indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada100_rstrip_resultado.json")
