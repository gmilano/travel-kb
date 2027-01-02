#!/usr/bin/env python3
# 193-D7: NO se re-ejecuta parte192.sh sobre su propio OUT: sobrescribe la evidencia de la 192.
# Estas entradas son COPIAS re-ejecutadas hoy, guardadas bajo p193-.  La 192 queda intacta.
# 193-P2, SEGUNDA medida. 193-D6: la primera uso un clasificador MAS ANCHO que la linea base
# (buscaba el patron en CUALQUIER parte de la fila). 192-D6 exige el MISMO clasificador:
# el patron va en la CELDA INMEDIATAMENTE POSTERIOR a la del enlace, como en parte192.sh.
import re, subprocess, os, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
OUT='compose/code/p193-concesion'
L=lambda p:[x.strip() for x in open(p) if x.strip()]
fich=set(L('compose/code/p193-concesion/fichero_reejecutado193.txt'))
decl=set(L('compose/code/p193-concesion/declaracion_reejecutada193.txt'))
union=fich|decl; solo_f=fich-decl
concede={l.split('\t')[1].strip() for l in open(f'{OUT}/grafias193.tsv') if l.startswith('CONCEDE')}

DECLARA=re.compile(r'propietari|propriet|todos los derechos reservados|all rights reserved|no concede|sin concesi', re.I)
FICHEROS='agents/top.md repos/foundations.md verticals/solutions.md repos/trending.md agents/trending.md'.split()

declara_por_celda={}
for fp in FICHEROS:
    for l in open(fp,encoding='utf-8'):
        if not l.lstrip().startswith('|'): continue
        celdas=l.split('|')
        for i,c in enumerate(celdas):
            m=re.search(r'github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)', c)
            if not m: continue
            s=m.group(1)
            if s not in union: continue
            # MISMA semantica que parte192.sh: la celda SIGUIENTE a la del enlace
            siguiente = celdas[i+1] if i+1 < len(celdas) else ''
            if DECLARA.search(siguiente):
                declara_por_celda[s]=siguiente.strip()[:90]

no_concede=[s for s in sorted(union) if s not in concede and s in declara_por_celda]
sin_dato  =[s for s in sorted(union) if s not in concede and s not in declara_por_celda]
mal=[s for s in no_concede if s in solo_f]
print(f"union={len(union)}")
print(f"CONCEDE    (R4)                      : {len(concede & union)}")
print(f"NO CONCEDE (declaracion EN SU CELDA) : {len(no_concede)}   <== NUMERO QUE PUNTUA")
print(f"SIN DATO   (R2/R3)                   : {len(sin_dato)}")
print(f"\nSupervivientes SOLO por ausencia de FICHERO: {len(mal)} {mal[:6]}")
json.dump({'no_concede':no_concede,'sin_dato':sin_dato,'declara':declara_por_celda},
          open(f'{OUT}/clasificacion193b.json','w'),ensure_ascii=False,indent=1)
