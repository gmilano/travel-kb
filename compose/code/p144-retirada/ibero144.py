#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P6` -- nominacion 8 (CUARTA pasada pidiendola): añadir ES y PT al vocabulario
de familias y medir QUE CELDAS cambian de veredicto. CERO RED."""
import re, json, collections
FICH = ["agents/top.md","repos/foundations.md","verticals/solutions.md"]
FAM_ANCHO = re.compile(r"\b(MIT|Apache-?2\.0|BSD-?[234]-Clause|AGPL-?3\.0|GPL-?3\.0(?:-or-later)?"
                 r"|GPL-?2\.0|LGPL-?3\.0|LGPL-?2\.1|MPL-?2\.0|OSL-?3\.0|AFL-?3\.0|EPL-?2\.0|ISC"
                 r"|Unlicense|Zlib|CC0(?:-1\.0)?|CC[- ]?BY(?:-NC)?(?:-SA)?(?:-ND)?(?:[- ]?[34]\.0)?"
                 r"|EUPL-?1\.2|UPL-?1\.0|ODbL(?:-1\.0)?|ODC-?BY|PDDL|Artistic-?2\.0|WTFPL"
                 r"|Sustainable Use License|BSL)\b", re.I)
# lo que la nominacion 8 pide añadir, cuatro pasadas seguidas
IBERO = re.compile(r"(PROPIETARI[OA]\b|TODOS\s+LOS\s+DERECHOS\s+RESERVADOS"
                   r"|TODOS\s+OS\s+DIREITOS\s+RESERVADOS"
                   r"|Licencia\s+P[uú]blica\s+General|Licen[cç]a\s+P[uú]blica\s+Geral"
                   r"|Dom[ií]nio\s+P[uú]blico|Dominio\s+P[uú]blico"
                   r"|Licencia\s+MIT|Licen[cç]a\s+MIT)", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
# marcadores de region iberoamericana usados por esta KB
IBERO_REGION = re.compile(r"(LATAM|Brasil|Brazil|M[eé]xico|Chile|Argentina|Colombia|Per[uú]"
                          r"|Espa[nñ]a|Spain|Portugal|brasile[ñn]|chilen|mexican|argentin)", re.I)

print("=== CONTROLES, ANTES DEL VEREDICTO (mismas regex) ===")
for nom,l,ef,ei in [("POS ibero","| x | github.com/a/b | **PROPIETARIO** | 0 |",False,True),
                    ("POS ibero2","| x | github.com/a/b | Licença Pública Geral |",False,True),
                    ("NEG ya-fam","| x | github.com/a/b | **MIT** | 10 |",True,False),
                    ("NEG nada","| x | github.com/a/b | 404 en 15 grafías |",False,False)]:
    gf,gi=bool(FAM_ANCHO.search(l)),bool(IBERO.search(l))
    print(f"   {nom:11s} fam={gf!s:5s} ibero={gi!s:5s}  {'OK' if (gf==ef and gi==ei) else '🔴 FALLA'}")
print()

cambian=[]; apariciones=collections.Counter()
for f in FICH:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|") or "github.com/" not in l: continue
        tiene_fam = bool(FAM_ANCHO.search(l))
        m = IBERO.search(l)
        if m: apariciones[m.group(0).upper()] += 1
        if m and not tiene_fam:
            cambian.append({"fichero":f,"linea":n,"token":m.group(0),
                            "ibero_region":bool(IBERO_REGION.search(l)),
                            "texto":re.sub(r"\s+"," ",l.strip())[:150]})

print("=== `144-P6` -- VEREDICTO. Cota sellada: 12. ACIERTO [3,40] ===")
print(f"   celdas que pasan de «no nombra familia» a «nombra familia»: {len(cambian)}\n")
for c in cambian:
    print(f"   {c['fichero']}:{c['linea']:<6} [{c['token']}] ibero={c['ibero_region']}")
    print(f"        {c['texto'][:130]}")
print(f"\n   apariciones totales del vocabulario ibero en celda: {sum(apariciones.values())}")
for k,v in apariciones.most_common(): print(f"      {k:36s} {v}")
ib=[c for c in cambian if c["ibero_region"]]
print(f"\n=== OBLIGACION SELLADA: ¿el sesgo iberoamericano existe? ===")
print(f"   de las {len(cambian)} que cambian, de repo/contexto IBEROAMERICANO: {len(ib)}")
json.dump({"cambian":len(cambian),"ibero":len(ib),"apariciones":dict(apariciones),
           "lista":cambian}, open("compose/code/p144-retirada/ibero144.json","w"),
          indent=1,ensure_ascii=False)
