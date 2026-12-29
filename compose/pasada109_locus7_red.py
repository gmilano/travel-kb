#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`109-P3` -- LOCUS 7 (el mapa que apunta FUERA del repositorio), DECIMOCUARTA pasada y la
PRIMERA CON RED. La 108 dejo la pregunta bien puesta: de las 12 celdas < 500 B, ¿cuantas tienen
un fichero de concesion que CONTIENE una URL AL ABRIRLO?
Tasa base declarada en el sobre: URL en la FILA = 0,8704 (no distingue nada) · URL en la CELDA = 0.
🔴 `108-D6`: nada de `https://github.com/<slug>`. Canal: `raw.githubusercontent.com`.
"""
import subprocess, json, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
d = json.load(open("compose/pasada108_locus7.json", encoding="utf-8"))
celdas = [c for c in d["celdas_pequenyas"] if c["bytes"] < 500]
print(f"=== celdas < 500 B heredadas: {len(celdas)} (sellado 12) "
      f"{'✅' if len(celdas)==12 else '🔴 DIFIERE'}")

RX_SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)')
RX_SHA  = re.compile(r'`([0-9a-f]{12})`')
pares = {}
for c in celdas:
    m = RX_SLUG.search(c["linea_texto"])
    slug = m.group(1).rstrip('.,);:') if m else None
    sha = RX_SHA.search(c["celda"])
    k = (slug, c["bytes"])
    pares.setdefault(k, {"slug": slug, "bytes": c["bytes"],
                         "sha_citado": sha.group(1) if sha else None, "celdas": []})
    pares[k]["celdas"].append(f"{c['fichero']}:{c['linea']}")
print(f"\n=== `109-P3a` pares (repo, bytes) DISTINTOS a los que resuelven las 12 celdas: {len(pares)}")
print(f"    bar sellado: clase [4, 10]  =>  "
      f"{'✅ ACIERTO' if 4 <= len(pares) <= 10 else '🔴 REFUTADA'}")
for (slug, b), v in sorted(pares.items(), key=lambda kv: kv[1]["bytes"]):
    print(f"    {str(slug):<42} {b:>4} B  sha={v['sha_citado']}  x{len(v['celdas'])} celdas")

NOMBRES = ["LICENSE","LICENCE","LICENSE.md","LICENCE.md","LICENSE.txt","LICENCE.txt","COPYING",
           "COPYING.txt","license","licence","LICENSE-MIT","NOTICE","LICENSE.rst","COPYRIGHT"]
RAMAS = ["main","master"]
RX_URL = re.compile(r'(https?://|www\.)[^\s`\)\|<>"]+', re.I)

def raw(slug, rama, nombre):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",url],
                       capture_output=True, text=True, timeout=60)
    if p.stdout.strip() != "200": return None
    return subprocess.run(["curl","-s",url], capture_output=True, text=True, timeout=60).stdout

print(f"\n=== `109-P3b` ABRIENDO los {len(pares)} ficheros ({len(NOMBRES)}x{len(RAMAS)} nombres)")
res = []
for (slug, b), v in sorted(pares.items(), key=lambda kv: kv[1]["bytes"]):
    if not slug:
        res.append({**v, "estado": "SIN SLUG EN LA FILA"}); print(f"  🔴 (sin slug) {b} B"); continue
    hallado = None
    for rama in RAMAS:
        for nombre in NOMBRES:
            t = raw(slug, rama, nombre)
            if t is None: continue
            nb = len(t.encode())
            urls = RX_URL.findall(t)
            todas = [m.group(0) for m in RX_URL.finditer(t)]
            hallado = {"rama": rama, "fichero": nombre, "bytes_reales": nb,
                       "bytes_citados": b, "cuadran": nb == b,
                       "CONTIENE_URL": bool(todas), "urls": todas[:4],
                       "texto": t.strip()[:200]}
            break
        if hallado: break
    if hallado:
        est = "200"
        print(f"  {'🔗' if hallado['CONTIENE_URL'] else '  '} {slug:<42} "
              f"{hallado['fichero']}@{hallado['rama']} {hallado['bytes_reales']} B "
              f"(citado {b}: {'✅' if hallado['cuadran'] else '🔴 NO CUADRA'})"
              f"  URL={'SI -> ' + str(hallado['urls'][:2]) if hallado['CONTIENE_URL'] else 'NO'}")
    else:
        est = "NO ALCANZADO"
        print(f"  🔴 {slug:<42} NO ALCANZADO en {len(NOMBRES)}x{len(RAMAS)} sondas")
    res.append({**v, "estado": est, "lectura": hallado})

alc = [r for r in res if r["estado"] == "200"]
con = [r for r in alc if r["lectura"]["CONTIENE_URL"]]
noalc = [r for r in res if r["estado"] != "200"]
print(f"\n=== RESULTADO")
print(f"    alcanzados a HTTP 200: {len(alc)}/{len(res)}")
if alc:
    print(f"    `109-P3b` de los alcanzados, los que CONTIENEN una URL: {len(con)}/{len(alc)} "
          f"= {len(con)/len(alc):.4f}   bar: >= 0,50  (tasa base: URL en la CELDA = 0,0000)")
    print(f"    => {'✅ ACIERTO' if len(con)/len(alc) >= 0.50 else '🔴 REFUTADA'}")
print(f"    `109-P3c` ficheros NO alcanzados: {len(noalc)}   bar: >= 1  =>"
      f" {'✅ ACIERTO' if len(noalc) >= 1 else '🔴 REFUTADA'}")
nocuadran = [r for r in alc if not r["lectura"]["cuadran"]]
print(f"\n    📌 ADEMAS (no sellado, se declara): bytes citados que NO cuadran con los reales:"
      f" {len(nocuadran)}/{len(alc)}")
for r in nocuadran:
    print(f"       🔴 {r['slug']}: la KB cita {r['bytes']} B, el fichero mide "
          f"{r['lectura']['bytes_reales']} B")

json.dump({"celdas": len(celdas), "pares_distintos": len(pares),
           "109-P3a": {"pares": len(pares), "bar": [4, 10],
                       "veredicto": "ACIERTO" if 4 <= len(pares) <= 10 else "REFUTADA"},
           "109-P3b": {"alcanzados": len(alc), "con_url": len(con),
                       "tasa": (len(con)/len(alc)) if alc else None, "bar": 0.50,
                       "tasa_base_url_en_celda": 0.0,
                       "veredicto": ("ACIERTO" if alc and len(con)/len(alc) >= 0.50 else "REFUTADA")},
           "109-P3c": {"no_alcanzados": len(noalc), "bar": 1,
                       "veredicto": "ACIERTO" if len(noalc) >= 1 else "REFUTADA"},
           "bytes_no_cuadran": [{"slug": r["slug"], "citados": r["bytes"],
                                 "reales": r["lectura"]["bytes_reales"]} for r in nocuadran],
           "detalle": res},
          open("compose/pasada109_locus7_red.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_locus7_red.json")
