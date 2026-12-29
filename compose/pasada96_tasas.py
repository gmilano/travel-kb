#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tasas de adopcion, ESTRATIFICADAS -- pasada 96 (travel).

PUNTUA `96-P1(a)`, `96-P2(a)`, `96-P2(b)`, `96-P3(a)`, `96-P3(b)` y `96-P4`.

🔴 LAS REGLAS DEL SOBRE, APLICADAS EN CODIGO Y NO SOLO CITADAS:
  - `feed_license` SOLO sobre `E5`. `attributions.txt` y `licenses.txt` SOLO
    sobre `E4`. Mezclarlos en una frase es lo que este fichero impide.
  - `n_min_adopcion = 30`: por debajo, INPUNTUABLE con el denominador PEGADO.
    Rige IGUAL por region, aunque incomode.
  - NO se agrega un total mundial: la muestra sobre-representa a proposito las
    regiones pequenyas (APAC 0,484 · LATAM 1,000 contra North America 0,046).
    Se publica un total DE LA MUESTRA, etiquetado como tal, y NUNCA «del mundo».
"""
import json, collections, pathlib, sys

R = json.loads(pathlib.Path("compose/pasada96_adopcion_resultado.json").read_text())
M = json.loads(pathlib.Path("compose/pasada96_muestra.json").read_text())
N_MIN = 30
REGS = ["North America", "EMEA", "APAC", "LATAM"]


def prop(num, den, etq=""):
    pre = f"{etq}: " if etq else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0*num/den:.2f} %"


def tasa(num, den, etq=""):
    pre = f"{etq}: " if etq else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas)"
    if den < N_MIN:
        return (f"{pre}INPUNTUABLE ({num}/{den}: denominador < "
                f"n_min_adopcion={N_MIN} sellado en el sobre)")
    return f"{pre}{num}/{den} = {100.0*num/den:.2f} %"


por = collections.defaultdict(list)
for d in R:
    por[d["region"]].append(d)

print("=" * 100)
print("LOS CINCO DENOMINADORES, POR REGION")
print("=" * 100)
print(f"  {'region':<16}{'E1':>7}{'E2':>6}{'E3':>6}{'E4':>6}{'E5':>6}   "
      f"{'E3/E2 (canal)':>16}")
print("  " + "-" * 94)
T = {}
for r in REGS:
    v = por[r]
    e1 = M["E1"].get(r, 0)
    e2 = len(v)
    e3 = sum(1 for d in v if d["e3"])
    e4 = sum(1 for d in v if d.get("e4"))
    e5 = sum(1 for d in v if d.get("e5"))
    T[r] = dict(e1=e1, e2=e2, e3=e3, e4=e4, e5=e5)
    print(f"  {r:<16}{e1:>7}{e2:>6}{e3:>6}{e4:>6}{e5:>6}   "
          f"{100.0*e3/e2 if e2 else 0:>14.2f} %")
tot = {k: sum(T[r][k] for r in REGS) for k in ["e1", "e2", "e3", "e4", "e5"]}
print(f"  {'MUESTRA (no el mundo)':<16}".replace("MUESTRA (no el mundo)", "MUESTRA")
      + f"{tot['e1']:>7}{tot['e2']:>6}{tot['e3']:>6}{tot['e4']:>6}{tot['e5']:>6}"
      + f"   {100.0*tot['e3']/tot['e2']:>14.2f} %")
print(f"\n  🔴 El total es DE LA MUESTRA, no del mundo: las fracciones de muestreo")
print(f"     son 0,046 (NA) · 0,058 (EMEA) · 0,484 (APAC) · 1,000 (LATAM).")

print()
print("=" * 100)
print("`96-P1(a)` -- EL CANAL ESPEJO. Sellado: clase >= 85 % sobre E2 >= 100")
print("=" * 100)
print(f"  {prop(tot['e3'], tot['e2'], 'espejo (E3/E2)')}")
print(f"  E2 = {tot['e2']} {'>=' if tot['e2']>=100 else '<'} 100 "
      f"=> {'PUNTUABLE' if tot['e2']>=100 else 'INPUNTUABLE'}")
codes = collections.Counter(d["code"] for d in R)
print(f"  codigos HTTP: " + " · ".join(f"{k}={v}" for k, v in codes.most_common()))
print(f"  🔴 `95-D4`: un `000` NO se lee como «dominio caido». Los no-200, con su motivo:")
for d in R:
    if not d["e3"]:
        print(f"     {d['region'][:4]} id={d['id']:<6} code={d['code']:<5} "
              f"{(d.get('err') or '(sin traza)')[:62]}")
malz = [d for d in R if d["e3"] and not d.get("e4")]
print(f"  descargados que NO abren como zip: {len(malz)}")
for d in malz:
    print(f"     id={d['id']} {d.get('zerr','')[:70]}  ({d['bytes']} B)")

print()
print("=" * 100)
print("`96-P2` -- TASA DE `feed_license` SOBRE `E5`. Sellado: clase 10-50 %, y")
print("            factor >= 2x entre la region mas alta y la mas baja (ambas E5>=30)")
print("=" * 100)
print(f"  {'region':<16}{'E5':>6}{'con feed_license':>18}   tasa")
print("  " + "-" * 94)
fl = {}
for r in REGS:
    v = [d for d in por[r] if d.get("e5")]
    con = sum(1 for d in v if d.get("feed_license") is not None)
    fl[r] = (con, len(v))
    print(f"  {r:<16}{len(v):>6}{con:>18}   {tasa(con, len(v))}")
cg = sum(x[0] for x in fl.values()); dg = sum(x[1] for x in fl.values())
print(f"  {'MUESTRA':<16}{dg:>6}{cg:>18}   {tasa(cg, dg)}")
puntuables = {r: (c, d) for r, (c, d) in fl.items() if d >= N_MIN}
print(f"\n  regiones con `E5 >= {N_MIN}`: "
      f"{', '.join(puntuables) if puntuables else 'NINGUNA'}")
if len(puntuables) >= 2:
    ts = {r: 100.0*c/d for r, (c, d) in puntuables.items()}
    alta = max(ts, key=ts.get); baja = min(ts, key=ts.get)
    factor = (ts[alta]/ts[baja]) if ts[baja] else float("inf")
    print(f"  mas alta: {alta} {ts[alta]:.2f} %  ·  mas baja: {baja} {ts[baja]:.2f} %"
          f"  ·  factor = {factor:.2f}x")
    print(f"  => `96-P2(b)`: {'ACIERTO' if factor >= 2 else 'REFUTADA'} "
          f"(falsador: factor < 2x)")
else:
    print(f"  => `96-P2(b)` INPUNTUABLE: menos de dos regiones alcanzan E5={N_MIN}")

print()
print("=" * 100)
print("`96-P3` -- QUE CONTIENE EL CAMPO (`G95-5`). Sellado: >50 % URL, y CERO SPDX desnudo")
print("=" * 100)
vals = [(d["region"], d["id"], d["cc"], d["feed_license"], d["clase_valor"])
        for d in R if d.get("e5") and d.get("feed_license") is not None]
clases = collections.Counter(c for *_, c in vals)
print(f"  valores de `feed_license` leidos: {len(vals)}")
for k, v in clases.most_common():
    print(f"    {k:<16}{v:>4}   {prop(v, len(vals))}")
no_vacios = [t for t in vals if t[4] != "columna VACIA"]
print(f"\n  NO VACIOS (el denominador de `96-P3`): {len(no_vacios)}")
if len(no_vacios) < 10:
    print(f"  => `96-P3` INPUNTUABLE: < 10 valores no vacios (umbral del sobre)")
else:
    urls = sum(1 for t in no_vacios if t[4] == "URL")
    spdx = sum(1 for t in no_vacios if t[4] == "SPDX desnudo")
    print(f"  {prop(urls, len(no_vacios), 'URL')}")
    print(f"  SPDX desnudo: {spdx}")
    print(f"  => `96-P3(a)`: {'ACIERTO' if urls*2 > len(no_vacios) else 'REFUTADA'}"
          f"  ·  `96-P3(b)`: {'ACIERTO' if spdx == 0 else 'REFUTADA'}")
print(f"\n  LOS VALORES, UNO A UNO (obligacion 6/127-R4: se leen antes de contarlos):")
for reg, i, cc, v, c in sorted(vals, key=lambda t: (t[0], t[2] or "")):
    print(f"    {reg[:4]:<5}{(cc or '--'):<4}id={i:<7}[{c:<14}] {(v or '(vacio)')[:66]}")

print()
print("=" * 100)
print("`96-P4` -- `attributions.txt` SOBRE `E4` (`G95-7`). Sellado: >=1 feed, clase 0-15 %")
print("=" * 100)
print(f"  {'region':<16}{'E4':>6}{'attributions':>14}{'licenses.txt':>14}")
print("  " + "-" * 94)
at = {}
for r in REGS:
    v = [d for d in por[r] if d.get("e4")]
    a = sum(1 for d in v if d.get("tiene_attributions.txt"))
    l = sum(1 for d in v if d.get("tiene_licenses.txt"))
    at[r] = (a, len(v))
    print(f"  {r:<16}{len(v):>6}{a:>14}{l:>14}")
ag = sum(x[0] for x in at.values()); adg = sum(x[1] for x in at.values())
lg = sum(1 for d in R if d.get("tiene_licenses.txt"))
print(f"  {'MUESTRA':<16}{adg:>6}{ag:>14}{lg:>14}")
print(f"\n  {tasa(ag, adg, 'attributions.txt sobre E4')}")
print(f"  {tasa(lg, adg, 'licenses.txt sobre E4')}")
if adg >= N_MIN:
    pct = 100.0*ag/adg
    print(f"  => `96-P4`: {'ACIERTO' if (ag >= 1 and pct <= 15) else 'REFUTADA'} "
          f"(falsador: 0 feeds, O tasa > 15 %)")
else:
    print(f"  => `96-P4` INPUNTUABLE: E4 < {N_MIN}")
print(f"\n  los feeds CON `attributions.txt`:")
for d in R:
    if d.get("tiene_attributions.txt"):
        print(f"    {d['region'][:4]:<5}{(d['cc'] or '--'):<4}id={d['id']:<7}"
              f"{(d['prov'] or '')[:56]}")
