#!/usr/bin/env python3
# Cruce CERO RED: el campo `license.spdx_id` de la API contra la concesion LEIDA EN BYTES.
# Ambas columnas ya estaban medidas; esto no gasta una sola sonda nueva.
api = {}
for ln in open("items148_uniq.tsv"):
    p = ln.rstrip("\n").split("\t")
    if len(p) >= 3: api[p[0]] = p[2]
ac = de = ko = 0; rows = []
for ln in open("concesion148.tsv"):
    p = ln.rstrip("\n").split("\t")
    slug, status, fam = p[0], p[2], p[5] if len(p) > 5 else "-"
    a = api.get(slug, "?")
    byt = (fam.upper() if status == "GRANT" else ("NO_FAMILY" if status == "NO_FAMILY" else "NONE"))
    a_says_grant = a not in ("null", "NOASSERTION", "?")
    b_says_grant = status == "GRANT"
    if a_says_grant == b_says_grant: ac += 1
    else:
        de += 1; rows.append((slug, a, byt, "API DE MAS" if a_says_grant else "API DE MENOS"))
print(f"ACUERDO {ac}/{ac+de}   DESACUERDO {de}")
for r in rows: print("\t".join(r))
