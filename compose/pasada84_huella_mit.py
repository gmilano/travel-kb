#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Huella MIT con el CORTE correcto — pasada 84 (travel).

DEFECTO PROPIO DECLARADO (84-D2). `pasada84_lector_concesion.py` huelleo el
fichero ENTERO y devolvio 8 ficheros MIT con 8 huellas DISTINTAS, de donde se
habria concluido que la constante heredada de la flota no se reproduce.
Eso es FALSO y el error es del instrumento: la constante de esta KB es
  MIT = 1.038 B de CUERPO + la linea de copyright
y la linea de copyright lleva el titular y el anyo, que cambian por repo.
Huellear el fichero entero mide el TITULAR, no el permiso.
=> Aqui se CORTA la linea de copyright y se huellea el CUERPO.
   La "frontera del corte" 1.038/1.037 que la pasada 83 publico es justamente
   si la linea se mide con su salto de linea o sin el: se reportan los dos.
"""
import hashlib, re, subprocess

MIT = [
    "IATA-Cargo/ONE-Record", "IATA-Cargo/one-record-server-java",
    "ddoeppner/one-record-server-first-steps", "zabidok/php-onerecord-entities",
    "CAUC-ONERecord-Laboratory/AWBPage-ONERecord", "muneeb-io/skycargo-oss",
    "Aircraft-Turnaround-Operations-Manager/aircraft-turnaround-docs",
    "lucasfernandezchamp/Luna", "arvl130/rrg-freight-services-web",
    "Umarfarook1/Cargo-Concierge",
]
RAMAS = ["main", "master"]
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt"]

def fetch(u):
    p = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", u],
                       capture_output=True, text=True, timeout=40)
    o = p.stdout.rsplit("\n", 1)
    return (int(o[1]) if len(o) == 2 and o[1].strip().isdigit() else 0,
            o[0] if len(o) == 2 else "")

RE_CR = re.compile(r'^\s*(copyright|\(c\)|©).*$', re.I | re.M)

print(f"{'repo':<50}{'total':>7}{'cuerpo':>8}{'cuerpoNL':>9}  huella_cuerpo")
print("-" * 92)
filas = []
for slug in MIT:
    body = None
    for r in RAMAS:
        for g in GRAFIAS:
            c, t = fetch(f"https://raw.githubusercontent.com/{slug}/{r}/{g}")
            if c == 200 and t.strip():
                body = t
                break
        if body:
            break
    if not body:
        print(f"{slug:<50}{'NO ENCONTRADO':>24}")
        continue
    total = len(body.encode())
    # cortar TODAS las lineas de copyright
    cuerpo_sin = RE_CR.sub("", body)
    # (a) sin el salto de linea de la(s) linea(s) de copyright
    a = len(re.sub(r'\n{2,}', '\n', cuerpo_sin).strip().encode())
    # (b) conservando los saltos
    b = len(cuerpo_sin.strip().encode())
    norm = " ".join(cuerpo_sin.lower().split()).encode()
    hp = hashlib.sha256(norm).hexdigest()[:12]
    print(f"{slug:<50}{total:>7}{a:>8}{b:>9}  {hp}")
    filas.append((slug, total, a, b, hp))

print("-" * 92)
import collections
g = collections.defaultdict(list)
for slug, total, a, b, hp in filas:
    g[hp].append((slug, total, a, b))
print("\nAGRUPADO POR HUELLA DEL CUERPO (el permiso), no del fichero (el titular):")
for hp, m in sorted(g.items(), key=lambda x: -len(x[1])):
    print(f"  huella {hp}  n={len(m)}  cuerpo={sorted({a for _,_,a,_ in m})} B  "
          f"(con saltos {sorted({b for _,_,_,b in m})} B)")
    for slug, total, a, b in m:
        print(f"      {slug}  (fichero {total} B)")
print("\nCONTRASTE con la constante heredada de la flota: MIT = 1.038 B de cuerpo")
print("  + linea de copyright, huella 0cf21bdfd196 con n=7 (publicada por la pasada 83).")
