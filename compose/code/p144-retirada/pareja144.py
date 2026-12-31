#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P5` -- nominacion 5: ¿`SIN CONCESION` y `PROPIETARIO` son sinonimos u opuestos?
`travel` 143 los lee como la misma respuesta; `retail` 89 escribio que son opuestas.
CERO RED."""
import re, json, collections
FICH8 = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
NO_AUS = r"(?!\s*(comercial|de\s+uso|de\s+patente|previa|expresa|escrita))"
AUS  = re.compile(r"(sin\s+(archivo\s+de\s+)?licencia\b"+NO_AUS+
                  r"|sin\s+concesi[oó]n\b"+NO_AUS+
                  r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)\b"
                  r"|no\s+(tiene|hay)\s+licencia\b"+NO_AUS+")", re.I)
PROP = re.compile(r"(PROPIETARI[OA]|PROPRIETARY|All\s+rights\s+reserved"
                  r"|Todos\s+los\s+derechos\s+reservados|Todos\s+os\s+direitos\s+reservados)", re.I)

print("=== CONTROLES, ANTES DEL VEREDICTO ===")
for nom,l,ra,rp in [("POS ambas","| x | SIN CONCESIÓN | PROPIETARIO |",True,True),
                    ("NEG solo aus","| x | SIN CONCESIÓN | MIT |",True,False),
                    ("NEG solo prop","| x | PROPIETARIO | 0 |",False,True),
                    ("NEG de patente","| x | sin concesión de patente |",False,False)]:
    ga,gp=bool(AUS.search(l)),bool(PROP.search(l))
    ok = (ga==ra and gp==rp)
    print(f"   {nom:16s} aus={ga!s:5s} prop={gp!s:5s}  {'OK' if ok else '🔴 FALLA'}")
print()

hits=[]
for f in FICH8:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|"): continue
        if AUS.search(l) and PROP.search(l):
            hits.append((f,n,re.sub(r"\s+"," ",l.strip())))
print(f"=== `144-P5` -- VEREDICTO. Cota sellada: 4. ACIERTO [1,12] ===")
print(f"   celdas donde los DOS veredictos aparecen juntos: {len(hits)}\n")
for f,n,t in hits: print(f"   {f}:{n:<6} {t[:170]}")
print(f"\n   por fichero: {dict(collections.Counter(f for f,_,_ in hits))}")
json.dump([{"fichero":f,"linea":n} for f,n,_ in hits],
          open("compose/code/p144-retirada/pareja144.json","w"),indent=1,ensure_ascii=False)
