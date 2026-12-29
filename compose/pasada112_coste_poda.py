#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Addendum de `112-P1c`: QUE termino sostenia cada fila perdida, y el conflicto 242/243.
CERO RED. No reescribe `pasada106_capas.py` (108-D2)."""
import json, os, re, sys, importlib.util, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
capa_de, CAPAS, _hay_b = lib.capa_de, lib._NS["CAPAS"], lib._NS["_hay_b"]
PODA = ["bsp","crs","dtc","gds","ota","otp","rms","sca"]
P = json.load(open("compose/pasada112_poda.json", encoding="utf-8"))

RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
def filas_de(ruta):
    out = {}
    for l in open(ruta, encoding="utf-8").read().splitlines():
        if not l.startswith("|"): continue
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        m = re.search(RX_SLUG, celdas[0]) or next((mm for c in celdas[1:3] if (mm := re.search(RX_SLUG, c))), None)
        if not m: continue
        slug = m.group(1).rstrip('.,);:')
        desc = re.sub(r'[*`]', ' ', " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c) for c in celdas[1:]))
        if slug not in out or len(desc) > len(out[slug]): out[slug] = desc
    return out
FOUND = filas_de("repos/foundations.md")

print("=== `112-P1c` -- QUE TERMINO SOSTENIA CADA FILA PERDIDA (y si es un homonimo o el termino real)")
detalle = {}
for s in P["112-P1c"]["perdidas"]:
    txt = s.replace("-"," ").replace("_"," ").replace("/"," ") + " " + FOUND[s]
    hits = sorted({w for v in CAPAS.values() for w in _hay_b(v, txt)})
    podados = [w for w in hits if w in PODA]
    donde = []
    for w in podados:
        en_slug = bool(_hay_b([w], s.replace("-"," ").replace("_"," ").replace("/"," ")))
        donde.append(f"{w}({'slug' if en_slug else 'desc'})")
    detalle[s] = {"terminos_que_la_sostenian": hits, "podados": podados, "donde": donde}
    print(f"  {s:<46} <- {', '.join(donde)}   [todos sus terminos: {hits}]")

print("\n=== EL CONFLICTO 242 / 243, re-derivado")
etq = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))
filas = etq["filas"]
slugs = [f["slug"] for f in filas]
dup = [s for s, n in collections.Counter(slugs).items() if n > 1]
con_campo = [f for f in filas if f.get("capa")]
admite_hoy = [f for f in filas if capa_de(f["slug"], f.get("desc",""))[0]]
set_campo = {f["slug"] for f in con_campo}
set_hoy = {f["slug"] for f in admite_hoy}
print(f"  filas: {len(filas)} · slugs distintos: {len(set(slugs))} · slugs DUPLICADOS: {len(dup)} {dup[:6]}")
print(f"  con el campo `capa` escrito por la 111: {len(con_campo)} (filas) / {len(set_campo)} (slugs distintos)")
print(f"  admitidas al re-derivar aqui:           {len(admite_hoy)} (filas) / {len(set_hoy)} (slugs distintos)")
solo_campo = [f for f in con_campo if not capa_de(f["slug"], f.get("desc",""))[0]]
solo_hoy   = [f for f in admite_hoy if not f.get("capa")]
print(f"  🔴 con campo pero NO admitida hoy: {len(solo_campo)}")
for f in solo_campo[:8]:
    print(f"       {f['slug']:<40} aguja={f['aguja']:<6} campo.capa={f['capa']!r} desc={f.get('desc','')[:40]!r}")
print(f"  🔴 admitida hoy pero SIN campo:    {len(solo_hoy)}")
for f in solo_hoy[:8]:
    print(f"       {f['slug']:<40} aguja={f['aguja']:<6} desc={f.get('desc','')[:40]!r}")

json.dump({"coste_por_fila": detalle,
           "conflicto_242_243": {"filas": len(filas), "slugs_distintos": len(set(slugs)),
                                 "duplicados": dup, "con_campo_capa": len(con_campo),
                                 "admite_al_rederivar": len(admite_hoy),
                                 "con_campo_pero_no_admitida": [f["slug"] for f in solo_campo],
                                 "admitida_pero_sin_campo": [f["slug"] for f in solo_hoy]}},
          open("compose/pasada112_coste_poda.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_coste_poda.json")
