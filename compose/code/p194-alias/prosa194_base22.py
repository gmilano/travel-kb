#!/usr/bin/env python3
# pasada 193 -- 193-P4: menciones EN PROSA que citan un slug MUERTO del mapa de la 192.
# 192-D7 / 190-D1: frontera derecha obligatoria.  188-D5: pertenencia con -i.
# 192-D5: la fila cuyo SUJETO es el renombrado NO cuenta como defecto (es documentacion).
import re, csv, subprocess, os, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

FICHEROS = ['intel/market.md','intel/trends.md','agents/top.md','repos/foundations.md',
            'verticals/solutions.md','compose/patterns.md']
MARCAS = re.compile(r'RENOMBRAD|MISMO[- _]?HEAD|MISMO[- _]?REPO|alias|renombre|sucesor|predecesor|nombre can[oó]nico|fuera de .ndice|retir', re.I)

pares = []
with open('compose/code/p192-renombrados/correcciones192.tsv') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        pares.append((r['viejo_fuera_de_indice'].strip(), r['nuevo_indexado'].strip()))
print(f"pares en el mapa: {len(pares)}")

def patron(slug):                      # frontera derecha: flyai != flyai-skill
    return re.compile(re.escape(slug) + r'(?![A-Za-z0-9._-])', re.I)

total, docu, filas = 0, 0, 0
detalle = []
for fp in FICHEROS:
    for n, linea in enumerate(open(fp, encoding='utf-8'), 1):
        es_fila = linea.lstrip().startswith('|')
        for viejo, nuevo in pares:
            if not patron(viejo).search(linea):
                continue
            if es_fila:
                filas += 1
                continue                              # fuera de alcance: esto es tabla
            if MARCAS.search(linea) or patron(nuevo).search(linea):
                docu += 1                             # cita el muerto A PROPOSITO
                continue
            total += 1
            detalle.append({'fichero': fp, 'linea': n, 'viejo': viejo, 'nuevo': nuevo,
                            'texto': linea.strip()[:160]})

print(f"PROSA que cita un slug muerto, ADJUDICABLE: {total}")
print(f"  prosa que lo cita A PROPOSITO (mapa/renombre/cita al sucesor): {docu}")
print(f"  apariciones en FILA de tabla (fuera del alcance de 193-P4): {filas}")
json.dump(detalle, open('compose/code/p194-alias/prosa194_base22.json','w'), ensure_ascii=False, indent=1)
for d in detalle[:18]:
    print(f"  {d['fichero']}:{d['linea']}  {d['viejo']} -> {d['nuevo']}")
