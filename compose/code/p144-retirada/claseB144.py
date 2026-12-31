#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P2` / `144-P3` -- nominacion 2: las celdas de ausencia de los 9 slugs de CLASE B,
enumeradas en los ficheros DE HOY y clasificadas por si son AFIRMACION o CITA. CERO RED."""
import re, json, collections

B9 = ["Badfishdivers/dchq-core", "MobilityData/gbfs", "alibaba-flyai/flyai-skill",
      "bgyuds72/haji-umroh", "iUltimateLP/ArduinoIBIS", "jvde-github/AIS-catcher",
      "mgoberfield/GIFTs", "pedrordgs/RailML-Utilities", "wmo-im/BUFR4"]
FICHEROS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
AUS = re.compile(r"(sin\s+(archivo\s+de\s+)?licencia|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
                 r"|sin\s+concesi[oó]n|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
                 r"|no\s+(tiene|hay)\s+licencia|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.I)
CITA = re.compile(r"\b(agents|repos|verticals|intel|compose)/[a-z_]+\.md:\d+")
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs","topics","search","features","apps","settings","about","pricing",
           "collections","sponsors","login","marketplace"}

def campos(l):
    p = l.rstrip("\n").split("|")
    if p and p[0].strip()=="": p=p[1:]
    if p and p[-1].strip()=="": p=p[:-1]
    return p
def slugs_de(t):
    out=[]
    for o,r in SLUG.findall(t):
        if o.lower() in NO_REPO: continue
        r=r[:-4] if r.endswith(".git") else r
        s=f"{o}/{r}"
        if s not in out: out.append(s)
    return out
def sujeto(l):
    for c in campos(l):
        s=slugs_de(c)
        if s: return s[0]
    return None

filas=[]
for f in FICHEROS:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|") or not AUS.search(l): continue
        for s in slugs_de(l):
            if s in B9:
                filas.append({"slug":s,"fichero":f,"linea":n,"campos":len(campos(l)),
                              "cita":bool(CITA.search(l)),"sujeto":sujeto(l),"texto":l})

print("=== `144-P2` -- LAS CELDAS DE AUSENCIA DE LOS 9 SLUGS DE CLASE B, EN LOS FICHEROS DE HOY ===")
print(f"   cota sellada: 19 (sumando los `refs_ausencia` de `clase143.json`)")
print(f"   medido hoy en los 3 ficheros:  {len(filas)}")
print()
print(f"{'slug':40s} {'fichero:linea':34s} {'campos':>6s}  {'tipo':12s} sujeto")
for c in sorted(filas,key=lambda x:(x['slug'],x['fichero'],x['linea'])):
    tipo = "CITA" if c["cita"] else ("NO-SUJETO" if c["sujeto"]!=c["slug"] else "AFIRMACION")
    print(f"{c['slug']:40s} {c['fichero']+':'+str(c['linea']):34s} {c['campos']:>6d}  {tipo:12s} {c['sujeto']}")
print()
cnt=collections.Counter("CITA" if c["cita"] else ("NO-SUJETO" if c["sujeto"]!=c["slug"] else "AFIRMACION") for c in filas)
print("   reparto:", dict(cnt))
retirables=[c for c in filas if not c["cita"] and c["sujeto"]==c["slug"]]
print(f"\n   >>> RETIRABLES (afirmacion de su propio sujeto): {len(retirables)}")
por=collections.Counter(c["slug"] for c in retirables)
for s in B9: print(f"      {s:42s} {por.get(s,0)}")
json.dump({"total":len(filas),"reparto":dict(cnt),
           "retirables":[{k:v for k,v in c.items() if k!="texto"} for c in retirables]},
          open("compose/code/p144-retirada/claseB144.json","w"),indent=1,ensure_ascii=False)
