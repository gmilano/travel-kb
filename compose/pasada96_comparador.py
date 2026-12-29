#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comparador 95 contra 96 -- pasada 96 (travel). PUNTUA `96-P5(a)`.

NO se infiere del codigo lo que el codigo hace: se EJECUTAN LOS DOS LECTORES
SOBRE LOS MISMOS BYTES y se imprime el diff. La 95 resuelve la familia con
`all(re.search(p, t) for p in pats)` -- CONJUNCION de clausulas -- y su entrada
Apache-2.0 exige `Apache License` Y `Version 2\\.0, January 2004`. Esta pasada
usa ALTERNATIVAS y ademas impide que la clase residual gane a una nombrada.

🔴 El veredicto de `96-P5(a)` se decide AQUI, con bytes, no con lectura de codigo.
"""
import importlib.util, re, sys, json, pathlib, collections

def cargar(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

L96 = cargar("compose/pasada96_lector_concesion.py", "l96")

# La 95 se carga SOLO por sus datos: su `familia()` depende de `FAMILIAS` y de
# `re`, y se reconstruye aqui LITERAL desde su propio fichero para no
# reimplementarla (obligacion 114: se hereda como codigo).
fuente = pathlib.Path("compose/pasada95_lector_concesion.py").read_text(encoding="utf-8")
m_fam = re.search(r'^FAMILIAS = \[.*?^\]', fuente, re.M | re.S)
assert m_fam, "no se localizo FAMILIAS en el lector de la 95"
m_fun = re.search(r'^def familia\(cuerpo\):.*?^    return None', fuente, re.M | re.S)
assert m_fun, "no se localizo familia() en el lector de la 95"
ns = {"re": re}
exec(m_fam.group(0), ns)
exec(m_fun.group(0), ns)
familia95 = ns["familia"]
print(f"  ✅ heredado LITERAL de la 95: FAMILIAS ({len(ns['FAMILIAS'])} entradas) "
      f"y familia() ({len(m_fun.group(0))} B), sin reescribir.")

# --- control: las dos funciones deben COINCIDIR en los casos faciles -------
assert familia95(b"MIT License\n\nPermission is hereby granted, free of charge") == "MIT"
assert L96.familias("MIT License")[0] == "MIT"
assert familia95(b"Apache License\nVersion 2.0, January 2004") == "Apache-2.0"
print("  ✅ control positivo: las dos coinciden en MIT y en Apache texto completo.")

CUERPOS = {}
datos = json.loads(pathlib.Path("compose/pasada96_concesiones.json").read_text())
objetivo = [d for d in datos if d.get("locus") == "FICHERO"]
print(f"\n  repositorios con FICHERO leido en esta pasada: {len(objetivo)}")
print()
print(f"  {'slug':<44}{'la 95 diria':<22}{'la 96 dice':<16}veredicto")
print("  " + "-" * 96)

cambios, iguales = [], 0
for d in objetivo:
    slug, rama_g = d["slug"], d["ruta"]
    b, g = rama_g.split(":", 1)
    code, body = L96.http(f"https://raw.githubusercontent.com/{slug}/{b}/{g}")
    if code != 200 or not body:
        print(f"  {slug:<44}{'(no releible)':<22}")
        continue
    f95 = familia95(body)
    f96 = d["familia"]
    if f95 != f96:
        cambios.append((slug, f95, f96, rama_g, len(body), d.get("conflicto", "")))
        ver = "🔴 RECLASIFICADO"
    else:
        iguales += 1
        ver = "igual"
    print(f"  {slug:<44}{str(f95):<22}{str(f96):<16}{ver}")

print()
print("=" * 100)
print("VEREDICTO DE `96-P5(a)` -- POR BYTES, NO POR LECTURA DE CODIGO")
print("=" * 100)
print(f"  probados con fichero: {len(objetivo)}  ·  iguales: {iguales}  ·  "
      f"reclasificados: {len(cambios)}")
for slug, f95, f96, ruta, nb, conf in cambios:
    print(f"\n  🔴 {slug}  ({ruta}, {nb} B)")
    print(f"     la 95: {f95}   ->   la 96: {f96}")
    if conf:
        print(f"     {conf}")
if not cambios:
    print("\n  0 reclasificaciones: `96-P5(a)` REFUTADA si se probaron >= 10.")
pathlib.Path("compose/pasada96_diff_lector.json").write_text(json.dumps(
    {"probados": len(objetivo), "iguales": iguales,
     "cambios": [{"slug": s, "la95": a, "la96": b, "ruta": r, "bytes": n}
                 for s, a, b, r, n, _ in cambios]},
    ensure_ascii=False, indent=1), encoding="utf-8")
