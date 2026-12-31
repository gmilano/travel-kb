# -*- coding: utf-8 -*-
"""152-P3: de las celdas que el censo cuenta como contradictorias, cuantas traen FECHA DE
LECTURA en la propia linea. Sin fecha en AMBOS lados no se puede distinguir contradiccion
de relicenciamiento (Patron 341). CERO RED."""
import re, subprocess, collections, sys
sal = subprocess.run([sys.executable,"-I","compose/code/p152-fecha/censo152.py"],
                     capture_output=True, text=True).stdout
FECHA = re.compile(r"20\d\d-\d\d-\d\d")
cur=None; filas=collections.defaultdict(list)
for ln in sal.split("\n"):
    m=re.match(r"\s*🔴 (\S+)\s+(\S+)", ln)
    if m: cur=m.group(1); continue
    m2=re.match(r"\s+(\S+?):(\d+)\s+(\S+)", ln)
    if m2 and cur: filas[cur].append((m2.group(1), int(m2.group(2)), m2.group(3)))
con=sin=0; tot=0
for slug, celdas in sorted(filas.items()):
    fams=collections.defaultdict(list)
    for f,n,fam in celdas:
        linea=open(f,encoding="utf-8",errors="replace").read().split("\n")[n-1]
        tiene=bool(FECHA.search(linea)); tot+=1
        con+=tiene; sin+= (not tiene)
        fams[fam].append((f,n,tiene))
    lados_con_fecha=sum(1 for fam,v in fams.items() if any(t for _,_,t in v))
    print("%-42s familias=%d  lados_con_fecha=%d/%d  %s" %
          (slug, len(fams), lados_con_fecha, len(fams),
           "✅ FECHABLE EN AMBOS LADOS" if lados_con_fecha==len(fams) and len(fams)>1 else ""))
print()
print("celdas contradictorias totales: %d | CON fecha en la linea: %d | SIN fecha: %d (%.1f %%)"
      % (tot, con, sin, 100.0*sin/tot if tot else 0))
