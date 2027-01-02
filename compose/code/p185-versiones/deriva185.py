#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 185 -- 185-P1. ¿La DERIVA POR ANTEPOSICION generaliza a los otros
instrumentos que citan `fichero:linea`?

Firma buscada: fallo de localizacion concentrado en referencias a los DOS ficheros
que esta KB ANTEPONE (agents/trending.md, repos/trending.md) y CERO fallo en los
ficheros que se APILAN al final.

NO se usa localizador "por ocurrencia mas cercana": ese artefacto ya costo los
deltas falsos 38/39/64/63/-11 de la medicion previa (auditado por 184-D3). Aqui se
pregunta solo: ¿el SUJETO registrado aparece en la linea registrada?
"""
import os, re, csv, collections
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
ANTEPONEN = {'agents/trending.md', 'repos/trending.md'}

INSTR = [
 ('p178-flechas/flechas_crudas178.tsv',      'fichero', 'linea', ('izq','der')),
 ('p178-flechas/flechas_crudas178_defA.tsv', 'fichero', 'linea', ('izq','der')),
 ('p184-celdas/cambios184.tsv',              'fichero', 'linea', ('slug','publicado_ident')),
 ('p179-unica/adjudicacion179.tsv',          'fichero:linea', None, ('sujeto',)),
 ('p180-unica/adjudicacion180.tsv',          'fichero:linea', None, ('sujeto',)),
 ('p181-unica/adjudicacion181.tsv',          'fichero:linea', None, ('sujeto',)),
]
cache = {}
def lineas(f):
    if f not in cache:
        p = os.path.join(R, f)
        try: cache[f] = open(p, encoding='utf-8', errors='replace').read().split('\n')
        except Exception: cache[f] = None
    return cache[f]

def limpia(s):
    s = re.sub(r'\*\*|__|`|<br>', '', s or '').strip()
    return s

print('=== 185-P1 -- ¿LA DERIVA POR ANTEPOSICION GENERALIZA? ===\n')
resumen = []
for rel, cf, cl, sujcols in INSTR:
    ruta = os.path.join(R, 'compose', 'code', rel)
    if not os.path.exists(ruta):
        print(f'  {rel}: NO EXISTE (comprobado con os.path.exists, 184-D1)'); continue
    filas = list(csv.DictReader(open(ruta, encoding='utf-8'), delimiter='\t'))
    st = collections.Counter()
    for fila in filas:
        if cl is None:
            ref = (fila.get(cf) or '').strip()
            if ':' not in ref: continue
            f, _, n = ref.rpartition(':')
            f = f.strip().strip('`')
        else:
            f = (fila.get(cf) or '').strip(); n = (fila.get(cl) or '').strip()
        if not f or not n.isdigit(): continue
        ls = lineas(f)
        if ls is None: st[('?','ilegible')] += 1; continue
        i = int(n)
        txt = ls[i-1] if 0 < i <= len(ls) else ''
        suj = next((limpia(fila.get(c)) for c in sujcols if limpia(fila.get(c))), '')
        if not suj: continue
        clase = 'ANTEPONE' if f in ANTEPONEN else 'APILA'
        st[(clase, 'ok' if suj in txt else 'FALLA')] += 1
    tot_a_ok, tot_a_bad = st[('ANTEPONE','ok')], st[('ANTEPONE','FALLA')]
    tot_p_ok, tot_p_bad = st[('APILA','ok')], st[('APILA','FALLA')]
    firma = (tot_a_bad > 0 and tot_a_ok == 0 and tot_p_bad == 0 and tot_p_ok > 0)
    resumen.append((rel, tot_a_ok, tot_a_bad, tot_p_ok, tot_p_bad, firma))
    print(f'  {rel}')
    print(f'      referencias a los 2 que ANTEPONEN : ok={tot_a_ok:4d}  FALLA={tot_a_bad:4d}')
    print(f'      referencias a los que APILAN      : ok={tot_p_ok:4d}  FALLA={tot_p_bad:4d}')
    print(f'      ¿MISMA FIRMA? {"SI 🔴" if firma else "no"}\n')

n_firma = sum(1 for r in resumen if r[5])
print(f'  => {n_firma} de {len(resumen)} instrumentos reproducen la firma')
print(f'  => COTA 185-P1 (>= 2 de 6): {"ACIERTO" if n_firma >= 2 else "REFUTADA"}')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deriva185.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('instrumento\tantepone_ok\tantepone_falla\tapila_ok\tapila_falla\tmisma_firma\n')
    for r in resumen: fh.write('\t'.join(str(x) for x in r) + '\n')
