# pasada 191 -- adjudicacion A MANO del cambio de 191-P1 (190-P1: una cota que
# cuenta disparos se puntua sobre lo ADJUDICADO, no sobre el crudo).
# Pregunta: de los 66 slugs que cambian, cuantos ganan una LICENCIA DE VERDAD
# y cuantos solo ganan `NOASSERTION`, que NO es una licencia sino la API de
# GitHub diciendo "no he sabido determinarla".
import csv,collections,json
rows=list(csv.DictReader(open("cambian191.tsv"),delimiter="\t"))
def fams(x): return set() if x=="-" else set(x.split(","))
solo_noass=[]; real=[]; mixto=[]
for r in rows:
    b,e=fams(r["base"]),fams(r["ext"])
    entran=e-b
    if entran=={"NOASSERTION"}: solo_noass.append(r["slug"])
    elif "NOASSERTION" in entran: mixto.append((r["slug"],sorted(entran)))
    else: real.append((r["slug"],sorted(entran)))
print(json.dumps({
 "slugs_que_cambian":len(rows),
 "SOLO_entra_NOASSERTION":len(solo_noass),
 "entra_NOASSERTION_Y_algo_real":len(mixto),
 "entra_SOLO_familia_REAL":len(real),
 "=> ganan_licencia_de_verdad":len(real)+len(mixto),
 "=> no_ganan_nada_interpretable":len(solo_noass),
},indent=1,ensure_ascii=False))
print("\n-- los que ganan una familia REAL (sin NOASSERTION) --")
c=collections.Counter()
for s,f in real: print(f"  {s:<50} + {','.join(f)}"); c.update(f)
print("\n-- los MIXTOS --")
for s,f in mixto: print(f"  {s:<50} + {','.join(f)}")
print("\n-- familias reales ganadas, por recuento --")
for k,v in c.most_common(): print(f"  {k:<18} {v}")
