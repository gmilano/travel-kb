#!/usr/bin/env python3
# pasada 193 -- 193-P2: aplicar la REGLA a la union de la 192 y contar supervivientes.
# 192-D6: el clasificador es el MISMO en la linea base y en la medida final.
import re, subprocess, os, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
OUT='compose/code/p193-concesion'
L=lambda p:[x.strip() for x in open(p) if x.strip()]
fich=set(L(f'compose/code/p192-concesion/fichero_ausente192.txt'))
decl=set(L(f'compose/code/p192-concesion/declaracion_ausente192.txt'))
union=fich|decl
print(f"union={len(union)}  solo_fichero={len(fich-decl)}  declaracion={len(decl)}  interseccion={len(fich&decl)}")

# R4: el barrido ancho de grafias de esta pasada
concede=set()
for l in open(f'{OUT}/grafias193.tsv'):
    c=l.split('\t')
    if c[0]=='CONCEDE': concede.add(c[1].strip())

# C-a/C-b/C-c: la celda del catalogo debe DECLARAR, no solo callar.
DECLARA=re.compile(r'propietari|propriet|todos los derechos reservados|all rights reserved|no concede|sin concesi', re.I)
SOLO_AUSENCIA=re.compile(r'sin fichero|sin archivo|404|no existe el fichero|sin LICENSE|sin LICENCE|sin COPYING|NOASSERTION|UNKNOWN', re.I)
FICHEROS='agents/top.md repos/foundations.md verticals/solutions.md repos/trending.md agents/trending.md'.split()

ev={}
for fp in FICHEROS:
    for l in open(fp,encoding='utf-8'):
        if not l.lstrip().startswith('|'): continue
        m=re.search(r'github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)', l)
        if not m: continue
        s=m.group(1)
        if s in union: ev.setdefault(s,[]).append(l.strip())

no_concede, sin_dato, concede_f, det = [], [], [], {}
for s in sorted(union):
    filas=ev.get(s,[])
    if s in concede:
        concede_f.append(s); det[s]='R4: fichero hallado bajo otra grafia'; continue
    declara = any(DECLARA.search(f) and not re.fullmatch(r'\s*', f) for f in filas)
    if declara:
        no_concede.append(s); det[s]='C-a/C-c: la celda DECLARA que no concede'
    else:
        sin_dato.append(s); det[s]='R2/R3: solo ausencia o no-dato'
print(f"\nCONCEDE   (R4, fichero bajo otra grafia): {len(concede_f)}")
print(f"NO CONCEDE (declaracion localizable)     : {len(no_concede)}   <== NUMERO QUE PUNTUA")
print(f"SIN DATO  (R2/R3, ausencia o no-dato)    : {len(sin_dato)}")
# la clausula 2 de la cota: ningun superviviente por AUSENCIA de fichero
solo_f=fich-decl
mal=[s for s in no_concede if s in solo_f]
print(f"\nSupervivientes que estan SOLO por ausencia de FICHERO: {len(mal)}  {mal[:5]}")
json.dump({'no_concede':no_concede,'sin_dato':sin_dato,'concede':concede_f,'motivo':det},
          open(f'{OUT}/clasificacion193.json','w'),ensure_ascii=False,indent=1)
