#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`108-P3` (locus 7: el mapa que apunta FUERA del repositorio) y `108-P4` (huella GPL-3.0).
CERO RED. 🔴 SOLO LA CELDA, NUNCA LA LINEA (`106-D6`/`Patron 156`).
🔴 El separador de millares de esta KB es el PUNTO y tambien el ESPACIO (`107-D2`).
"""
import re, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
SEP = r'\.\u00a0 '
RX_BYTES = re.compile(r'(\d{1,3}(?:[' + SEP + r']\d{3})+|\d{3,6})\s*B\b')
RX_URL   = re.compile(r'(https?://|www\.)[^\s`\)\|]+', re.I)
FAM = {"GPL-3.0": [r'(?<![A-Z])GPL[\s\-]?3\.0'], "AGPL-3.0": [r'AGPL[\s\-]?3\.0'],
       "LGPL-3.0": [r'LGPL[\s\-]?3\.0'], "GPL-2.0": [r'(?<![A-Z])GPL[\s\-]?2\.0'],
       "MIT": [r'\bMIT\b'], "Apache-2.0": [r'Apache[\s\-]?2\.0'],
       "BSD-3-Clause": [r'BSD[\s\-]?3'], "MPL-2.0": [r'MPL[\s\-]?2\.0'],
       "OSL-3.0": [r'OSL[\s\-]?3\.0'], "CC-BY": [r'CC[\s\-]?BY'], "ODbL": [r'ODbL'],
       "CC0": [r'CC0'], "EUPL": [r'EUPL'], "ISC": [r'\bISC\b'], "AFL-3.0": [r'AFL[\s\-]?3\.0']}
def familias_en(c):
    out = [f for f, pats in FAM.items() if any(re.search(p, c, re.I) for p in pats)]
    if "AGPL-3.0" in out and "GPL-3.0" in out and not re.search(r'(?<![A-Z])GPL[\s\-]?3\.0', c):
        out.remove("GPL-3.0")
    return out
def nb(s): return int(re.sub(r'[\.\u00a0 ]', '', s))

celdas, todas_con_bytes = [], []
for f in CONTENIDO:
    for ln, l in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
        if not l.strip().startswith("|"): continue
        for celda in [c.strip() for c in l.strip().strip("|").split("|")]:
            mb = RX_BYTES.search(celda)
            if not mb: continue
            reg = {"fichero": f, "linea": ln, "bytes": nb(mb.group(1)),
                   "familias_en_celda": familias_en(celda), "celda": celda[:200],
                   "linea_texto": l[:400]}
            todas_con_bytes.append(reg)
            if reg["familias_en_celda"]: celdas.append(reg)

print(f"=== DENOMINADOR re-derivado (obligacion 116)")
print(f"    celdas con bytes Y familia en la MISMA celda: {len(celdas)}   (sellado: 649)")
print(f"    celdas con bytes, con o sin familia:          {len(todas_con_bytes)}")
print(f"    🔴 La diferencia se DECLARA: el sello cito 649 de `107-P2a.denominador_celdas`,")
print(f"       cuya semantica es 'bytes Y familia'. Manda el valor re-derivado.")
den = len(celdas)

# ---- `108-P3` ----------------------------------------------------------------------
peq = [c for c in celdas if c["bytes"] < 500]
print(f"\n=== `108-P3a` celdas que registran < 500 B: {len(peq)}/{den} = {len(peq)/den:.4f}")
print(f"    bar sellado: [0,01 , 0,15] de {den} ({round(0.01*den)} a {round(0.15*den)})")
ok3a = 0.01 <= len(peq)/den <= 0.15
print(f"    => {'✅ ACIERTO' if ok3a else '🔴 REFUTADA'}"
      f"{'' if ok3a else (' por el lado ALTO' if len(peq)/den > 0.15 else ' por el lado BAJO')}")

con_url = [c for c in peq if RX_URL.search(c["linea_texto"])]
print(f"\n=== `108-P3b` de esas {len(peq)}, las que su FILA acompaña de una URL:")
if peq:
    print(f"    {len(con_url)}/{len(peq)} = {len(con_url)/len(peq):.4f}   bar: >= 0,20  =>"
          f" {'✅ ACIERTO' if len(con_url)/len(peq) >= 0.20 else '🔴 REFUTADA'}")
print(f"\n    🔴 Y LA PRECISION QUE IMPORTA: una URL en la FILA no es una URL en el FICHERO DE")
print(f"       CONCESION. `Patron 162` dice que la unidad que liga es el FICHERO, no la fila.")
print(f"       Se mide ADEMAS la URL dentro de la CELDA, que es lo mas cerca que llega cero red:")
url_celda = [c for c in peq if RX_URL.search(c["celda"])]
if peq: print(f"       URL en la CELDA: {len(url_celda)}/{len(peq)} = {len(url_celda)/len(peq):.4f}")
print(f"\n    Las {min(len(peq),22)} celdas pequeñas mas chicas:")
for c in sorted(peq, key=lambda x: x["bytes"])[:22]:
    u = "🔗" if RX_URL.search(c["celda"]) else ("·fila" if RX_URL.search(c["linea_texto"]) else "  ")
    print(f"      {u} {c['bytes']:>5} B  {c['fichero']}:{c['linea']}  fam={c['familias_en_celda']}")
    print(f"           :: {c['celda'][:118]}")

# ---- `108-P4` ----------------------------------------------------------------------
c32 = [c for c in celdas if c["bytes"] == 32607]
c35 = [c for c in celdas if c["bytes"] == 35149]
print(f"\n=== `108-P4a` celdas que citan 32.607 B: {len(c32)}   ·   que citan 35.149 B: {len(c35)}")
print(f"    bar sellado: fraccion de las 103 que citan 35.149, en [0,02 , 0,60] (2 a 62)")
print(f"    🔴 denominador RE-DERIVADO = {len(c35)}, no 103. Manda el re-derivado (obligacion 116).")
if len(c35):
    fr = len(c32)/len(c35)
    ok4a = 0.02 <= fr <= 0.60
    print(f"    MEDIDO: {len(c32)}/{len(c35)} = {fr:.4f} => {'✅ ACIERTO' if ok4a else '🔴 REFUTADA'}")
no_gpl3 = [c for c in c32 if "GPL-3.0" not in c["familias_en_celda"]]
print(f"\n=== `108-P4b` de las {len(c32)} celdas que citan 32.607 B, las que NO son GPL-3.0:")
if c32:
    print(f"    {len(no_gpl3)}/{len(c32)} = {len(no_gpl3)/len(c32):.4f}   bar: >= 0,50  =>"
          f" {'✅ ACIERTO' if len(no_gpl3)/len(c32) >= 0.50 else '🔴 REFUTADA'}")
    for c in c32[:14]:
        print(f"      {'🔴 NO-GPL3' if c in no_gpl3 else '  GPL-3.0 '} {c['fichero']}:{c['linea']}"
              f" fam={c['familias_en_celda']}")
        print(f"           :: {c['celda'][:118]}")
else:
    print("    🔴 DENOMINADOR CERO: ninguna celda cita 32.607 B. La premisa del sello era FALSA.")

json.dump({"denominador_bytes_y_familia": den, "denominador_solo_bytes": len(todas_con_bytes),
           "108-P3a": {"peq": len(peq), "tasa": len(peq)/den, "bar": [0.01, 0.15]},
           "108-P3b": {"url_en_fila": len(con_url), "url_en_celda": len(url_celda),
                       "denominador": len(peq)},
           "108-P4a": {"c32607": len(c32), "c35149": len(c35)},
           "108-P4b": {"no_gpl3": len(no_gpl3), "denominador": len(c32)},
           "celdas_pequenyas": sorted(peq, key=lambda x: x["bytes"])[:60],
           "celdas_32607": c32},
          open("compose/pasada108_locus7.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada108_locus7.json")
