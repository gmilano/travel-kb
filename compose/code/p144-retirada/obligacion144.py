#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P4` -- nominacion 4: la OBLIGACION DE PRODUCTO al lado del repo. CERO RED.
Familias que obligan a algo QUE EL CLIENTE VE, no solo al codigo."""
import re, json, collections

FICH = ["agents/top.md","repos/foundations.md","verticals/solutions.md"]
OBLIG = {
 "CC-BY":   (r"CC[- ]?BY(?![- ]?(NC|SA|ND))(?:[- ]?[34]\.0)?",
             "Atribuir en la UI del producto: credito visible + enlace a la licencia"),
 "CC-BY-SA":(r"CC[- ]?BY[- ]?SA(?:[- ]?[34]\.0)?",
             "Atribuir EN LA UI y licenciar la obra derivada bajo la MISMA licencia"),
 "ODbL":    (r"ODbL(?:-?1\.0)?",
             "Compartir la BASE DE DATOS derivada bajo ODbL y atribuir la fuente"),
 "ODC-BY":  (r"ODC-?BY", "Atribuir la fuente de datos en el producto"),
 "AGPL-3.0":(r"AGPL-?3\.0(?:-or-later)?",
             "Entregar el codigo fuente AL USUARIO DE RED: afecta a todo SaaS"),
 "OSL-3.0": (r"OSL-?3\.0", "Copyleft que se dispara por uso en red (External Deployment)"),
 "EUPL-1.2":(r"EUPL-?1\.2", "Copyleft con compatibilidad y 23 versiones linguisticas vinculantes"),
 "MPL-2.0": (r"MPL-?2\.0", "Publicar la fuente de CADA FICHERO modificado"),
 "CC-BY-NC":(r"CC[- ]?BY[- ]?NC(?:[- ]?ND)?(?:[- ]?[34]\.0)?",
             "🔴 NO COMERCIAL: inutilizable en un entregable de cliente"),
}
# el enunciado de la obligacion, en la propia fila
DICE = re.compile(r"(atribu|share[- ]?alike|compartir igual|misma licencia|base derivada"
                  r"|usuario de red|c[oó]digo fuente al usuario|no comercial|fichero modificado"
                  r"|credito visible|obligaci[oó]n de producto)", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")

print("=== CONTROLES, ANTES DEL VEREDICTO (mismas regex) ===")
ctl=[("POS CC-BY",  "| x | github.com/a/b | **CC-BY-3.0** | 933 |", "CC-BY", True),
     ("NEG CC-BY",  "| x | github.com/a/b | **CC-BY-SA-4.0** | 1 |", "CC-BY", False),
     ("POS DICE",   "| x | **Sí** — incorporable con atribución |", None, True),
     ("NEG DICE",   "| x | **CC-BY-3.0** | 933 | La especificación |", None, False)]
for nom,l,fam,esp in ctl:
    got = bool(re.search(OBLIG[fam][0], l, re.I)) if fam else bool(DICE.search(l))
    print(f"   {nom:12s} -> {got!s:5s} esperado {esp!s:5s} {'OK' if got==esp else '🔴 FALLA'}")
print()

filas=[]; por_fam=collections.Counter(); por_fich=collections.Counter()
for f in FICH:
    for n,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("|") or "github.com/" not in l: continue
        fams=[k for k,(rx,_) in OBLIG.items() if re.search(rx,l,re.I)]
        if not fams: continue
        filas.append({"fichero":f,"linea":n,"familias":fams,"dice":bool(DICE.search(l))})
        for k in fams: por_fam[k]+=1
        por_fich[f]+=1

dicen=[r for r in filas if r["dice"]]
print("=== `144-P4` -- VEREDICTO. Cota sellada: 0 filas enuncian la obligacion ===")
print(f"   DENOMINADOR: filas entregables que citan un repo de familia con obligacion  {len(filas)}")
print(f"   de ellas, filas que ENUNCIAN la obligacion                                  {len(dicen)}")
print()
print("   por fichero:", dict(por_fich))
print("\n   por familia (una fila puede contar en varias):")
for k,v in por_fam.most_common(): print(f"      {k:12s} {v:5d}   {OBLIG[k][1]}")
print(f"\n   >>> {len(dicen)*100.0/max(len(filas),1):.1f} % de las filas con obligacion la dicen")
json.dump({"denominador":len(filas),"dicen":len(dicen),"por_familia":dict(por_fam),
           "por_fichero":dict(por_fich),
           "tabla_obligaciones":{k:v[1] for k,v in OBLIG.items()}},
          open("compose/code/p144-retirada/obligacion144.json","w"),indent=1,ensure_ascii=False)
