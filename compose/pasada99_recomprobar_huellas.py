#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-comprobacion de las huellas publicadas -- pasada 99 (travel). `99-P1`.

Lee de `pasada99_huellas.py` las AFIRMACIONES (slug + sha256 + bytes [+ ruta]),
baja el fichero por `raw.githubusercontent.com` y compara BYTES y los 12
primeros hex. `98-D7` fue la primera re-comprobacion de la KB y fallo.

🔴 `98-D9`/`89-D9` APLICADO: cuando la afirmacion NO publica ruta (obligacion
   117), se barren MUCHAS grafias x DOS ramas. Cuatro grafias "porque es rapido"
   es exactamente el error que esta KB compro y no aplico.
🔴 `curl -sI` es 403 en este entorno (vigesima pasada): se usa
   `curl -s -o fichero -w '%{http_code}'`.
"""
import re, sys, json, hashlib, subprocess, importlib.util, collections, os

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "license","license.md","license.txt","licence","licence.txt",
           "COPYING","COPYING.txt","COPYRIGHT","NOTICE","NOTICE.txt",
           "LICENSE-MIT","LICENSE-APACHE","LICENSE.rst","docs/LICENSE"]
RAMAS = ["main","master"]

def baja(slug, ruta, rama=None):
    """Devuelve (codigo, bytes) de raw.githubusercontent.com."""
    if rama:
        url = f"https://raw.githubusercontent.com/{slug}/{rama}/{ruta}"
    else:
        url = f"https://raw.githubusercontent.com/{slug}/{ruta}"
    dest = "/tmp/_h99.bin"
    r = subprocess.run(["curl","-s","-o",dest,"-w","%{http_code}",url],
                       capture_output=True, text=True, timeout=60)
    cod = (r.stdout or "").strip()
    if cod != "200":
        return cod, None
    return cod, open(dest,"rb").read()

def sonda(slug, ruta_pub):
    """Si la afirmacion trae ruta se usa ESA (puede traer rama embebida).
    Si no, se BARRE grafias x ramas y se declara cuantas se probaron."""
    intentos = 0
    if ruta_pub:
        r = ruta_pub
        if r.split("/")[0] in RAMAS:
            cod, b = baja(slug, "/".join(r.split("/")[1:]), r.split("/")[0]); intentos += 1
            if b is not None: return b, r, intentos
        for rama in RAMAS:
            cod, b = baja(slug, r, rama); intentos += 1
            if b is not None: return b, f"{rama}/{r}", intentos
    for rama in RAMAS:
        for g in GRAFIAS:
            cod, b = baja(slug, g, rama); intentos += 1
            if b is not None: return b, f"{rama}/{g}", intentos
    return None, None, intentos

if __name__ == "__main__":
    hu = carga("compose/pasada99_huellas.py", "hu99")
    af = [a for a in hu.extrae() if a["cardinalidad"] == (1,1)]
    # canal 2: slug en prosa con backticks
    RE_BT = re.compile(r'`([A-Za-z0-9][\w.-]*)/([\w.-]+)`')
    RE_SHA = re.compile(r'sha256[^`]{0,30}`([0-9a-f]{12,64})`')
    RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+)')
    for f in hu.FICHEROS:
        for i, l in enumerate(open(f, encoding='utf-8'), 1):
            if 'sha256' not in l.lower(): continue
            hs = RE_SHA.findall(l)
            if len(hs) != 1 or RE_SLUG.findall(l): continue
            bt = [f"{o}/{r}" for o,r in RE_BT.findall(l)
                  if not r.lower().startswith(('licen','copying','notice'))]
            if len(bt) != 1: continue
            bs = [hu.a_entero(b) for b in hu.RE_BYTES.findall(l)]
            bs = [b for b in bs if b and b > 40]
            af.append({"fichero": f, "linea": i, "slugs": bt, "huellas": hs,
                       "rutas": hu.RE_RUTA.findall(l), "bytes": bs, "canal": 2,
                       "texto": l.strip()[:200]})
    # 🔴 `99-D1`: `license-files` es un campo de pyproject, NO una ruta
    for a in af:
        a["rutas"] = [r for r in a["rutas"] if not r.lower().startswith("license-file")]
    print(f"AFIRMACIONES a re-comprobar: {len(af)}  "
          f"(canal 1: {sum(1 for a in af if a.get('canal')!=2)} · "
          f"canal 2: {sum(1 for a in af if a.get('canal')==2)})")
    print(f"  CON ruta publicada: {sum(1 for a in af if a['rutas'])}  ·  "
          f"SIN ruta: {sum(1 for a in af if not a['rutas'])}\n")
    res = []
    for a in af:
        slug = a["slugs"][0]; esperado = a["huellas"][0]
        bytes_pub = a["bytes"][0] if a["bytes"] else None
        ruta_pub = a["rutas"][0] if a["rutas"] else None
        b, ruta_real, intentos = sonda(slug, ruta_pub)
        if b is None:
            est = "NO_SE_PUDO_LEER"
            real = None; nb = None
        else:
            nb = len(b); real = hashlib.sha256(b).hexdigest()
            ok_h = real.startswith(esperado.lower())
            ok_b = (bytes_pub is None) or (nb == bytes_pub)
            est = "REPRODUCE" if (ok_h and ok_b) else ("BYTES_DISTINTOS" if not ok_b and not ok_h
                   else ("SOLO_HUELLA_DISTINTA" if not ok_h else "SOLO_BYTES_DISTINTOS"))
        res.append({"slug": slug, "fichero": a["fichero"], "linea": a["linea"],
                    "ruta_publicada": ruta_pub, "ruta_real": ruta_real,
                    "bytes_pub": bytes_pub, "bytes_real": nb,
                    "sha_pub": esperado, "sha_real": (real or "")[:12],
                    "estado": est, "intentos": intentos,
                    "canal": a.get("canal", 1)})
        marca = {"REPRODUCE":"✅"}.get(est, "🔴")
        print(f"  {marca} {est:<22} {slug:<45} pub={bytes_pub} B/{esperado[:12]} "
              f"real={nb} B/{(real or '-')[:12]} ruta={ruta_real} ({intentos} intentos)")
    c = collections.Counter(r["estado"] for r in res)
    print(f"\nRESULTADO: {dict(c)}")
    rep = c["REPRODUCE"]
    print(f"🔑 REPRODUCEN {rep} de {len(res)}"
          f"  ({100*rep/len(res):.1f} %)   n_min sellado = 18")
    # 99-P1c: con ruta vs sin ruta
    for k, etiq in ((True,"CON ruta publicada"), (False,"SIN ruta publicada")):
        sub = [r for r in res if bool(r["ruta_publicada"]) == k]
        if sub:
            ok = sum(1 for r in sub if r["estado"] == "REPRODUCE")
            print(f"   {etiq}: {ok}/{len(sub)} = {100*ok/len(sub):.1f} %")
    json.dump(res, open("compose/pasada99_huellas_resultado.json","w"), indent=1, ensure_ascii=False)
