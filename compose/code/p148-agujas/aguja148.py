#!/usr/bin/env python3
# 148-P2: la aguja CASTELLANA enumerada por `updated` vs por `stars`.
# Lexico de dominio SELLADO en compose/predictions_pasada148.md. No se amplia aqui.
import json, subprocess, sys, unicodedata

LEX_LONG = ["viaj","viagem","travel","itinerar","roteiro","turismo","tourism","vacacion",
            "ferias","holiday","hotel","vuelo","flight","destino","destination",
            "excursion","crucero","cruise","mochil","backpack"]
LEX_SHORT = ["trip","tour"]          # <= 4 letras -> frontera por token (trampa sellada)

def strip(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()

def tokens(s):
    out, cur = [], []
    for ch in s:
        if ch.isalnum(): cur.append(ch)
        elif cur: out.append("".join(cur)); cur = []
    if cur: out.append("".join(cur))
    return out

def in_domain(full_name, desc):
    hay = strip(full_name + " " + (desc or ""))
    for w in LEX_LONG:
        if w in hay: return True, w
    tk = tokens(hay)
    for w in LEX_SHORT:
        if w in tk: return True, w + "(token)"
    return False, "-"

def fetch(order):
    cmd = ["gh","api","-X","GET","search/repositories","-f","q=itinerario de viaje",
           "-f","sort="+order,"-f","order=desc","-f","per_page=30"]
    d = json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout)
    return d.get("total_count"), d.get("items", [])

rows = {}
for order in ("updated","stars"):
    total, items = fetch(order)
    hits = 0
    rows[order] = []
    for it in items[:30]:
        ok, why = in_domain(it["full_name"], it.get("description"))
        hits += ok
        rows[order].append((it["full_name"], it.get("stargazers_count"),
                            (it.get("license") or {}).get("spdx_id") or "null",
                            it.get("pushed_at","")[:10], "DOMINIO" if ok else "FUERA", why))
    print(f"## order={order}  total_count={total}  EN DOMINIO {hits}/30")
    for r in rows[order]:
        print("\t".join(str(x) for x in r))
    print()
