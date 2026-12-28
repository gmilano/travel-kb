#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de FILAS por estrellas -- pasada 88 (travel).

OBLIGACION 12 / 72 (heredada 5, pagada en la 86 con `datatur` y en la 87 con
`cin` = 222.697 y 0/10): ANTE UN TERMINO EN INGLES O UNA SIGLA, LEANSE LAS 10
PRIMERAS FILAS POR ESTRELLAS ANTES DE USAR EL TOTAL.

OBLIGACION 11 / 10: UNA COTA SE PUBLICA CON SU PRECISION DE PAGINA, NUNCA CON SU
RATIO. Por eso aqui se imprime `n de m LEIDAS`, no un porcentaje suelto.

OBLIGACION 78 (nueva de la 87, seccion 665): `search/repositories` NO PUEDE
SOSTENER UNA AFIRMACION DE AUSENCIA. Este lector sirve para AUDITAR UN TOTAL,
no para cerrar un cero: todo cero se confirma aparte con `git ls-remote`.

DEFECTO DE FLOTA QUE ESTE FICHERO EVITA (`89-D8` de retail): un objeto de error
de la API no es ni vacio ni "null", de modo que contarlo como exito infla el
denominador. Aqui se comprueba la FORMA de la respuesta antes de usarla.
"""
import json, subprocess, sys, time

def rows(q, per_page=10, sort="stars"):
    cmd = ["gh", "api", "-X", "GET", "search/repositories",
           "-f", f"q={q}", "-f", f"per_page={per_page}"]
    if sort:
        cmd += ["-f", f"sort={sort}", "-f", "order=desc"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return None, f"gh salio {p.returncode}: {p.stderr.strip()[:160]}"
    try:
        d = json.loads(p.stdout)
    except json.JSONDecodeError as e:
        return None, f"respuesta no es JSON: {e}"
    # 89-D8 de retail: comprobar la FORMA antes de usarla
    if not isinstance(d, dict) or "items" not in d or "total_count" not in d:
        return None, f"forma inesperada: claves={list(d)[:6] if isinstance(d,dict) else type(d)}"
    return d, None

def show(q, per_page=10):
    d, err = rows(q, per_page)
    print("=" * 100)
    print(f"q = {q!r}")
    print("=" * 100)
    if err:
        print(f"  *** ERROR DE CANAL, NO CERO DE MERCADO: {err}")
        return
    print(f"  total_count = {d['total_count']}   filas servidas = {len(d['items'])}")
    if not d["items"]:
        print("  (el indice no sirvio ninguna fila -- NO es prueba de ausencia, obligacion 78)")
        return
    for i, r in enumerate(d["items"], 1):
        lic = (r.get("license") or {}).get("spdx_id") or "-"
        desc = (r.get("description") or "").replace("\n", " ")[:58]
        print(f"  {i:>2}. {r['full_name']:<50} {r.get('stargazers_count',0):>6}* "
              f"{lic:<14} push={str(r.get('pushed_at'))[:10]}  {desc}")

if __name__ == "__main__":
    qs = sys.argv[1:]
    for n, q in enumerate(qs):
        show(q)
        print()
        if n < len(qs) - 1:
            time.sleep(3)
