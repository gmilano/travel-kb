#!/usr/bin/env python3
"""pasada 178 -- 178-P2 / 178-P6. Clasificar los 1.060 huecos por TIPO y marcar los
auditables internamente. El selector que produjo los «309 auditables» de la 177 NO se
commiteo (solo sus .txt), asi que este es OTRO instrumento y se declara como tal.
178-P6 compara la TASA DE CONTRADICCION entre tipos, asi que el tipo se asigna ANTES
de auditar nada."""
import re, random, os, json
BASE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(BASE, '..', '..', '..'))
crudos = [l.rstrip('\n') for l in open(os.path.join(R,'compose/code/p177-huecos/huecos_crudos.txt'),encoding='utf-8', errors='replace') if l.strip()]  # 178-D2: 9 filas cortadas a media letra
ya = set()
for nom in ('muestra177_huecos60.txt','sin_alcance.txt','sobre_la_kb.txt'):
    p = os.path.join(R,'compose/code/p177-huecos',nom)
    if os.path.exists(p):
        for l in open(p,encoding='utf-8',errors='replace'):
            if l.strip(): ya.add(l.rstrip('\n'))

# --- TIPOS (prioridad en este orden; un hueco cae en UNO solo) ---
T_KB   = re.compile(r'(de|en)\s+(toda\s+)?esta\s+KB|de\s+la\s+KB|ning[úu]n\s+repositorio\s+de\s+esta|esta\s+KB\s+no', re.I)
T_UNIC = re.compile(r'\bla\s+única\b|\bel\s+único\b|\blo\s+único\b|\blas\s+únicas\b|\blos\s+únicos\b', re.I)
T_TIT  = re.compile(r'^[^:]+:\d+:\s*#{2,5}\s|[Pp]asada\s+\d+\s*[—-]|🥇')
ABS    = re.compile(r'\bno\s+hay\b|\bno\s+existe\b|\bning[úu]n\b|\bninguna\b|\bcero\b|\bnada\b|\bnadie\b|\bnunca\b|\bsin\s+', re.I)
# objeto auditable internamente: nombra algo que la KB puede contradecir consigo misma
OBJ    = re.compile(r'`[^`]+`|\brepo\b|\brepositorio\b|\bfila\b|\bcifra\b|\btabla\b|\bnorma\b|\bley\b|\blicencia\b|\bagente\b|\bplataforma\b', re.I)

filas=[]
for h in crudos:
    m = re.match(r'^([^:]+):(\d+):(.*)$', h)
    if not m: continue
    f, n, txt = m.group(1), int(m.group(2)), m.group(3)
    if   T_KB.search(txt):   t='T1_SOBRE_LA_KB'
    elif T_UNIC.search(txt): t='T3_LA_UNICA_X'
    elif T_TIT.search(h):    t='T2_TITULAR'
    else:                    t='T4_OTRO'
    filas.append({'hueco':h,'fichero':f,'linea':n,'texto':txt,'tipo':t,
                  'absoluto':bool(ABS.search(txt)),'objeto':bool(OBJ.search(txt)),
                  'ya_177':h in ya})
aud = [x for x in filas if x['absoluto'] and x['objeto']]
nuevos = [x for x in aud if not x['ya_177']]
print(f'huecos crudos leidos : {len(filas)}')
print(f'con cuantificador absoluto: {sum(1 for x in filas if x["absoluto"])}  (la 177 dijo 1.036)')
print(f'AUDITABLES (absoluto Y objeto): {len(aud)}   (la 177 dijo 309 -- OTRO instrumento)')
print(f'  ya tocados por la 177      : {sum(1 for x in aud if x["ya_177"])}')
print(f'  NUEVOS disponibles         : {len(nuevos)}')
print('--- reparto por tipo (solo NUEVOS) ---')
for t in ('T1_SOBRE_LA_KB','T2_TITULAR','T3_LA_UNICA_X','T4_OTRO'):
    print(f'  {t:16s} {sum(1 for x in nuevos if x["tipo"]==t):5d}')
random.Random(178).shuffle(nuevos)
# 178-P6 necesita comparar T1 contra T2 => se toma cuota de cada uno
cuota={'T1_SOBRE_LA_KB':99,'T2_TITULAR':99,'T3_LA_UNICA_X':99,'T4_OTRO':70}  # 178-G1: los 3 tipos 'que rindieron' son 30 de 297; la cuota original (35+35) era IMPOSIBLE
sel=[]
for t,k in cuota.items():
    sel += [x for x in nuevos if x['tipo']==t][:k]
print(f'--- MUESTRA 178: {len(sel)} huecos (semilla 178, cuota por tipo) ---')
for t in cuota: print(f'  {t:16s} {sum(1 for x in sel if x["tipo"]==t):5d}')
json.dump(sel, open(os.path.join(BASE,'muestra178.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(BASE,'muestra178.txt'),'w',encoding='utf-8') as o:
    for x in sel: o.write(f'{x["tipo"]}\t{x["hueco"]}\n')
