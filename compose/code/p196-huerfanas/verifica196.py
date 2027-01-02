#!/usr/bin/env python3
# pasada 192 -- 192-P4, medida FINAL. Metrica declarada: un slug muerto que EN LA MISMA FILA
# cita a su sucesor es DOCUMENTACION (fila de mapa), no un defecto. El defecto es la fila de
# CATALOGO que recomienda un nombre muerto SIN decir cual es el vivo.
import subprocess,os,re
root=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip(); os.chdir(root)
ALC=["agents/top.md","repos/foundations.md","verticals/solutions.md","compose/patterns.md"]
def P(s): return re.compile(re.escape(s)+r'(?![A-Za-z0-9._-])',re.IGNORECASE)
pares=[(l.split("\t")[1],l.split("\t")[2]) for l in open("compose/code/p192-renombrados/correcciones192.tsv",encoding="utf-8").read().splitlines()[1:] if len(l.split("\t"))>2]

huerfanas=[]; pareadas=0
for v,n in pares:
    pv,pn=P(v),P(n)
    for f in ALC:
        for i,ln in enumerate(open(f,encoding="utf-8").read().splitlines(),1):
            if ln.startswith("|") and pv.search(ln):
                if pn.search(ln): pareadas+=1
                else: huerfanas.append((f,i,v,ln[:150]))
print(f"filas de MAPA (muerto + sucesor en la misma fila): {pareadas}")
print(f"filas HUERFANAS (muerto SIN sucesor):               {len(huerfanas)}")
for f,i,v,ln in huerfanas: print(f"  🔴 {f}:{i} ({v}) {ln}")
g=len({v for _,_,v,_ in huerfanas})
print(f"\n=== 192-P4: grupos con fila huerfana = {g}  (cota: <= 2) -> {'ACIERTO' if g<=2 else 'REFUTADA'}")

# control de corrupcion: ninguna fila debe decir 'X -> X' con el mismo slug a ambos lados
corr=0
for f in ALC:
    for i,ln in enumerate(open(f,encoding="utf-8").read().splitlines(),1):
        if not ln.startswith("|"): continue
        for _,n in pares:
            if len(P(n).findall(re.sub(r'\(https://github\.com/[^)]*\)','',ln)))>=2:
                corr+=1; print(f"  ⚠️ posible X->X {f}:{i}: {ln[:130]}"); break
print(f"filas con el MISMO slug a ambos lados (corrupcion tipo 192-D5): {corr}")
print("FIN")
