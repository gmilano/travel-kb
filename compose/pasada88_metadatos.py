#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Metadatos de repositorio -- pasada 88 (travel).

`gh api repos/{slug}` es HTTP 403 en esta sesion ("sessions are bound to their
configured repositories"), luego estrellas, tamanyo y `pushed_at` se leen de
`search/repositories` con `q=repo:<slug>`.

🔴 OBLIGACION: el campo `license` de la API es UNA ASERCION DE TERCERO y en esta
   flota ya fue erroneo en direccion PERMISIVA (retail 89, 2 de 11 filas). Se
   imprime SOLO para contrastarlo con la concesion LEIDA AL CUERPO, nunca para
   publicarlo como licencia.
89-D8 de retail: se comprueba la FORMA de la respuesta antes de usarla; un
   objeto de error no es ni vacio ni "null".
"""
import json, subprocess, sys, time

def meta(slug):
    p = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", f"q=repo:{slug}", "-f", "per_page=1"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None, f"gh salio {p.returncode}"
    try:
        d = json.loads(p.stdout)
    except json.JSONDecodeError as e:
        return None, f"no es JSON: {e}"
    if not isinstance(d, dict) or "items" not in d:
        return None, "forma inesperada"
    it = d["items"]
    if not it:
        return None, "el indice NO lo sirve con repo: (NO es prueba de ausencia)"
    return it[0], None

print(f"{'repo':<34}{'estrellas':>10}{'fork':>7}{'KB':>9}  {'creado':<12}{'push':<12}{'apiLic (tercero)':<18}")
print("-" * 112)
for n, slug in enumerate(sys.argv[1:]):
    r, err = meta(slug)
    if err:
        print(f"{slug:<34}  *** {err}")
    else:
        lic = (r.get("license") or {}).get("spdx_id") or "-"
        print(f"{r['full_name']:<34}{r.get('stargazers_count',0):>10}"
              f"{str(r.get('fork')):>7}{r.get('size',0):>9}  "
              f"{str(r.get('created_at'))[:10]:<12}{str(r.get('pushed_at'))[:10]:<12}{lic:<18}")
        print(f"    desc: {(r.get('description') or '(sin descripcion)')[:100]}")
    if n < len(sys.argv) - 2:
        time.sleep(2)
