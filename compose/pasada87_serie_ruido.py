#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #27 -- pasada 87 (travel). Resuelve `87-P5`.

(a) IDIOMA: precision de PAGINA de `"short-term rental"` contra
    `"alquiler de corta duracion"`. Se sella que gana el INGLES, CONTRA la forma
    de la 86 (que midio que gana el castellano), porque el vocabulario de este
    plano es REGULATORIO EUROPEO y nace en ingles.
(b) OBLIGACION 72 (de 86/Patron 103): ANTE UN TERMINO EN INGLES O UNA SIGLA,
    LEANSE LAS 10 PRIMERAS FILAS ORDENADAS POR ESTRELLAS ANTES DE USAR EL TOTAL.
    Se sella que `cin` suelto da >=80% de resultados ajenos al turismo.

Obligacion 10: se publica la PRECISION DE PAGINA, nunca el ratio.
Obligacion 73 (86-D3): una misma cadena se comprueba de UNA SOLA MANERA.
Obligacion 11 (89-D1 de retail): nunca `grep -c ... || echo 0`.
"""
import json, subprocess, sys, re

def api(q, sort=None, n=20):
    cmd = ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={q}",
           "-f", f"per_page={n}"]
    if sort:
        cmd += ["-f", f"sort={sort}", "-f", "order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        return None, []
    d = json.loads(r.stdout)
    return d.get("total_count"), d.get("items", [])

# vocabulario de pertenencia: alojamiento / padron / viaje. Se aplica al par
# nombre+descripcion, de UNA SOLA MANERA para los dos idiomas (obligacion 73).
PERT = ["rental", "alquiler", "alloggi", "affitt", "lodging", "hotel", "hostel",
        "airbnb", "booking", "tourism", "turismo", "turistic", "travel", "viaje",
        "viagem", "guest", "huesped", "hosped", "stay", "vacation", "vacacional",
        "property manager", "pms", "bnb", "b&b", "casa vacanz", "locazion",
        "accommodation", "struttur ricettiv", "cin ", "ricettiv"]

def pertenece(it):
    t = f"{it.get('full_name','')} {it.get('description') or ''}".lower()
    return any(p in t for p in PERT)

print("=" * 92)
print("SERIE DE RUIDO #27 -- pasada 87 (travel).  Resuelve 87-P5")
print("=" * 92)

print("\n(a) PRECISION DE PAGINA POR IDIOMA (obligacion 10: precision, no ratio)")
print("-" * 92)
res_a = {}
for q in ['"short-term rental"', '"alquiler de corta duracion"',
          # control POSITIVO pegado: un termino que esta KB ya midio con precision alta
          '"cadastur"']:
    total, items = api(q, n=20)
    if total is None:
        print(f"  {q:<34} *** ERROR DE CANAL -- no se publica cifra")
        continue
    ok = sum(1 for it in items if pertenece(it))
    res_a[q] = (total, ok, len(items))
    print(f"  {q:<34} total={total:<6} precision de pagina = {ok}/{len(items)}")

print("\n(b) OBLIGACION 72: LAS 10 PRIMERAS FILAS POR ESTRELLAS, ANTES DEL TOTAL")
print("-" * 92)
for q in ["cin", '"codice identificativo nazionale"']:
    total, items = api(q, sort="stars", n=10)
    if total is None:
        print(f"  {q}: *** ERROR DE CANAL")
        continue
    ok = sum(1 for it in items if pertenece(it))
    print(f"\n  `{q}` -- total={total}, cabecera del ranking: {ok}/{len(items)} de turismo")
    for it in items:
        marca = "TUR" if pertenece(it) else "AJENO"
        print(f"    {it['stargazers_count']:>7}* {marca:<6} {it['full_name'][:44]:<44} "
              f"{(it.get('description') or '')[:52]}")

print("\n" + "=" * 92)
print("VEREDICTO DE 87-P5")
print("=" * 92)
en = res_a.get('"short-term rental"')
es = res_a.get('"alquiler de corta duracion"')
if en and es:
    print(f"  (a) ingles {en[1]}/{en[2]}  contra  castellano {es[1]}/{es[2]}")
    if en[1] > es[1]:
        print("      => SELLO ACERTADO: gana el INGLES. La forma de la 86 (gana el")
        print("         castellano) NO es general: depende del ORIGEN del vocabulario.")
    elif en[1] < es[1]:
        print("      => SELLO REFUTADO: gana el castellano, como en la 86.")
    else:
        print("      => EMPATE: el sello pedia que el ingles GANARA; no gana.")
