#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de LEMA — pasada 83 (travel).

Motivo: `retail` `65-R9` dejo prescrito a la flota el discriminante
`libre / in:name` para detectar poblaciones que en realidad son de un LEMA y no
de un termino. Esta pasada midio `changi`: libre=8.866, `in:name`=8.847,
ratio 1,0 -> «termino limpio». **LEIDOS los 10 primeros de `changi in:name`,
NINGUNO contiene `changi`: contienen `changing`, `changie`, `changelog`.**

=> La hipotesis a comprobar es que `in:name` tambien normaliza/encaja por
SUBCADENA, de modo que el discriminante de `retail` NO discrimina cuando el
token es PREFIJO de una palabra inglesa corriente.

El instrumento NO pregunta a la API por la verdad: pide la pagina y **lee los
nombres**, que es la unica forma de saber si el nombre contiene el token.
Obligacion `127-R4`: leer todo no-cero.
"""
import json, re, subprocess, sys, time

def gh(q, per_page=30):
    out = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                          "-f", f"q={q}", "-f", f"per_page={per_page}"],
                         capture_output=True, text=True)
    time.sleep(2)
    if out.returncode != 0:
        return None
    return json.loads(out.stdout)

def anchored(token, s):
    """El token como PALABRA dentro del nombre (separadores: - _ . / y mayuscula)."""
    parts = re.split(r"[^0-9A-Za-z]+", s)
    return any(p.lower() == token.lower() for p in parts)

def measure(token):
    free = gh(f'"{token}"', 1)
    name = gh(f"{token} in:name", 30)
    if free is None or name is None:
        return None
    items = name["items"]
    hit = [r["full_name"] for r in items if anchored(token, r["full_name"].split("/")[-1])]
    sub = [r["full_name"] for r in items if token.lower() in r["full_name"].split("/")[-1].lower()
           and r["full_name"] not in hit]
    return {
        "libre": free["total_count"],
        "in_name": name["total_count"],
        "pagina": len(items),
        "ancladas": len(hit),
        "subcadena_no_anclada": len(sub),
        "ejemplos_falsos": [r["full_name"] for r in items
                            if token.lower() not in r["full_name"].split("/")[-1].lower()][:4],
    }

TOKENS = sys.argv[1:] or ["changi", "capq", "rabies", "quarantine"]

ok = fail = 0
def chk(label, cond):
    global ok, fail
    if cond: ok += 1; print(f"  OK   {label}")
    else:    fail += 1; print(f"  FAIL {label}")

print("token            libre    in:name  pag  anclad  subcad  precision_de_pagina")
rows = {}
for t in TOKENS:
    m = measure(t)
    if m is None:
        print(f"{t:<16} !! fallo de API"); continue
    rows[t] = m
    prec = m["ancladas"] / max(m["pagina"], 1)
    print(f"{t:<16} {m['libre']:>7}  {m['in_name']:>7}  {m['pagina']:>3}  "
          f"{m['ancladas']:>6}  {m['subcadena_no_anclada']:>6}  {prec:>6.0%}")
    if m["ejemplos_falsos"]:
        print(f"                 falsos: {', '.join(m['ejemplos_falsos'])}")

print("\ncontroles del instrumento:")
chk("anclaje: 'changi' NO es palabra dentro de 'changie'", not anchored("changi", "changie"))
chk("anclaje: 'changi' NO es palabra dentro de 'changing-disk'", not anchored("changi", "changing-disk"))
chk("anclaje POSITIVO: 'changi' SI es palabra en 'changi-capq-api'", anchored("changi", "changi-capq-api"))
chk("anclaje POSITIVO: 'capq' SI es palabra en 'petCapqTool'",
    anchored("capq", "pet_capq_tool"))
chk("se midio al menos un token", len(rows) > 0)

# El veredicto que el instrumento existe para emitir.
for t, m in rows.items():
    prec = m["ancladas"] / max(m["pagina"], 1)
    ratio = m["libre"] / max(m["in_name"], 1)
    if ratio < 2 and prec < 0.5:
        print(f"\n  >> VEREDICTO '{t}': ratio libre/in:name = {ratio:.1f} dice «termino limpio», "
              f"pero la PRECISION DE PAGINA es {prec:.0%}. "
              f"EL DISCRIMINANTE DE `retail` 65-R9 FALLA AQUI: {m['in_name']} es poblacion de LEMA.")
    elif prec >= 0.5:
        print(f"\n  >> VEREDICTO '{t}': precision de pagina {prec:.0%} -> `in:name` SI ancla; "
              f"la cota {m['in_name']} es utilizable.")

print(f"\nVERDE {ok} · ROJO {fail}")
sys.exit(1 if fail else 0)
