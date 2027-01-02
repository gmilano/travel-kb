#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 196 -- 196-P4. PROCEDENCIA de los 651 miembros del corpus de cuerpos. CERO RED.
Regla SELLADA: un miembro es NO_REPOSITORIO si y solo si NO se puede aplicar a un par
owner/repo por la convencion del corpus (no contiene separador que produzca dos
componentes no vacios), O el par que produce esta declarado INEXISTENTE por esta KB.
`repo()` es COPIA LITERAL de dedup651_195.py:12 (192-D6, 193-D5).
89-D7: la AMBIGUEDAD de forma no se decide por forma -> se PUBLICA PARA AUDITORIA y
no entra en el numerador (191-P1, 192-D2: un no-dato no entra en un vocabulario de valores).
"""
import re, os, subprocess, collections, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):                                     # <-- LITERAL de dedup651_195.py:12, sin tocar
    n = re.sub(r'__(main|master)__.*$', '', n)
    n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)
    return n

nombres = [l.split('\t')[0] for l in open('compose/code/p196-procedencia/poblacion196.tsv')]
assert len(nombres) == 651, f"DENOMINADOR ROTO: {len(nombres)} != 651"
print(f"denominador: {len(nombres)} miembros del corpus")

# ---- conjunto de pares que esta KB declara INEXISTENTES (candidatos; se adjudican a mano)
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
MARCA = re.compile(r'NO EXISTE|no existe|inventad|alucinad|nunca existi|jam[aá]s existi', re.I)
# 196-D2: la CO-OCURRENCIA de linea NO es una declaracion de inexistencia. El control POSITIVO
# (0chu0_...) la delato: 18 pares del corpus salian marcados y solo 1 lo estaba de verdad
# (precision 1/18 = 5,6 %). El canal queda como GENERADOR DE CANDIDATOS y la decision es A MANO.
INEXISTENTES_A_MANO = {'yealexchen/flyai'}   # adjudicado uno a uno sobre los 18 candidatos
SLUGRE = re.compile(r'([A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*)')
inexistentes = collections.Counter()
for f in CONT:
    for ln in open(f, encoding='utf-8'):
        if MARCA.search(ln):
            for s in SLUGRE.findall(ln):
                inexistentes[s.lower().rstrip('.')] += 1
print(f"pares citados en una linea con marca de inexistencia: {len(inexistentes)} (CANDIDATOS)")
print(f"de ellos, adjudicados A MANO como realmente inexistentes: {len(INEXISTENTES_A_MANO)}")

# ---- CONTROLES EN LA MISMA CORRIDA (189-D1), casos escritos A MANO (194-D1)
#      Patron 488: los positivos se VERIFICAN en la poblacion antes de usarse
CTL = [("0chu0_Triply-travel-planner__master__pyproject.toml", "REPOSITORIO"),
       ("Esri_public-transit-tools",                           "REPOSITORIO"),
       ("t2",                                                  "NO_REPOSITORIO"),
       ("tmp",                                                  "NO_REPOSITORIO")]
for e,_ in CTL:
    assert e in nombres, f"CONTROL NO VERIFICADO (Patron 488): {e} no esta en la poblacion"

def clasifica(n):
    base = repo(n)
    if '__' in base:
        p = [x for x in base.split('__') if x]
        return ('REPOSITORIO', 'par_por_doble_guion', '/'.join(p[:2])) if len(p) >= 2 \
               else ('NO_REPOSITORIO', 'sin_separador', '')
    gu = base.count('_')
    if gu == 0:
        return ('NO_REPOSITORIO', 'sin_separador', '')
    if gu >= 2:
        return ('AMBIGUO', 'varios_guiones_bajos', base)      # 89-D7: NO se decide por forma
    o, r = base.split('_', 1)
    if not o or not r:
        return ('NO_REPOSITORIO', 'sin_separador', '')
    return ('REPOSITORIO', 'par_por_guion_bajo', f"{o}/{r}")

res = []
for n in nombres:
    clase, causa, par = clasifica(n)
    marcado = bool(par) and par.lower() in INEXISTENTES_A_MANO   # 190-P1: a mano, no por co-ocurrencia
    if marcado and clase == 'REPOSITORIO':
        clase, causa = 'NO_REPOSITORIO', 'par_declarado_inexistente'
    res.append(dict(nombre=n, clase=clase, causa=causa, par=par))

for e, esp in CTL:
    got = next(r['clase'] for r in res if r['nombre'] == e)
    assert got == esp, f"CONTROL ROTO: {e} -> {got}, esperaba {esp}"
print(f"controles OK (2 positivos + 2 negativos, misma corrida, casos a mano)")

t = collections.Counter(r['clase'] for r in res)
c = collections.Counter(r['causa'] for r in res if r['clase'] == 'NO_REPOSITORIO')
num = t['NO_REPOSITORIO']
print(f"\n=== 196-P4 ===")
print(f"REPOSITORIO     : {t['REPOSITORIO']}")
print(f"AMBIGUO (fuera) : {t['AMBIGUO']}")
print(f"NO_REPOSITORIO  : {num}   <-- NUMERADOR QUE PUNTUA")
for k, v in c.most_common():
    print(f"   causa {k:30s} {v}  ({v/num*100:.1f} % del numerador)")
print(f"\n--- los NO_REPOSITORIO, uno a uno ---")
for r in res:
    if r['clase'] == 'NO_REPOSITORIO': print(f"   {r['nombre'][:58]:58s} {r['causa']}  par=«{r['par']}»")
print(f"\n--- AMBIGUOS publicados para auditoria (89-D7), primeros 12 de {t['AMBIGUO']} ---")
for r in [r for r in res if r['clase'] == 'AMBIGUO'][:12]: print(f"   {r['nombre'][:70]}")
json.dump(res, open('compose/code/p196-procedencia/procedencia196.json','w'), ensure_ascii=False, indent=1)
print(f"\nFIN n={len(res)}")
