#!/usr/bin/env python3
"""pasada 180 -- 180-P3. Aislar los huecos T4_OTRO de la subfamilia NORMA/LEY y muestrear >=60.
🔴 La 179 publico la estratificacion (NORMA/LEY 2/25 = 8,0 %) pero NO publico QUE 25 huecos eran.
   `adjudicacion_t4_179.md` tiene 52 lineas y no lleva la asignacion por hueco ⇒ NO REPRODUCIBLE.
   Por eso esta pasada DEFINE el clasificador aqui y lo publica, para que la 181 pueda reproducirlo.
El generador propone; NO adjudica (178-D3). La adjudicacion es a mano."""
import re, os, json, random
BASE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(BASE,'..','..','..'))
FICH=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
      "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
crudos=[l.rstrip('\n') for l in open(os.path.join(R,'compose/code/p177-huecos/huecos_crudos.txt'),
        encoding='utf-8',errors='replace') if l.strip()]
ya=set()
for nom in ('muestra177_huecos60.txt','sin_alcance.txt','sobre_la_kb.txt'):
    p=os.path.join(R,'compose/code/p177-huecos',nom)
    if os.path.exists(p):
        for l in open(p,encoding='utf-8',errors='replace'):
            if l.strip(): ya.add(l.rstrip('\n'))
# --- misma taxonomia T1..T4 que t4_179.py, verbatim ---
T_KB=re.compile(r'(de|en)\s+(toda\s+)?esta\s+KB|de\s+la\s+KB|ning[úu]n\s+repositorio\s+de\s+esta|esta\s+KB\s+no',re.I)
T_UNIC=re.compile(r'\bla\s+única\b|\bel\s+único\b|\blo\s+único\b|\blas\s+únicas\b|\blos\s+únicos\b',re.I)
T_TIT=re.compile(r'^[^:]+:\d+:\s*#{2,5}\s|[Pp]asada\s+\d+\s*[—-]|🥇')
ABS=re.compile(r'\bno\s+hay\b|\bno\s+existe\b|\bning[úu]n\b|\bninguna\b|\bcero\b|\bnada\b|\bnadie\b|\bnunca\b|\bsin\s+',re.I)
OBJ=re.compile(r'`[^`]+`|\brepo\b|\brepositorio\b|\bfila\b|\bcifra\b|\btabla\b|\bnorma\b|\bley\b|\blicencia\b|\bagente\b|\bplataforma\b',re.I)
filas=[]
for h in crudos:
    m=re.match(r'^([^:]+):(\d+):(.*)$',h)
    if not m: continue
    f,n,txt=m.group(1),int(m.group(2)),m.group(3)
    if   T_KB.search(txt): t='T1_SOBRE_LA_KB'
    elif T_UNIC.search(txt): t='T3_LA_UNICA_X'
    elif T_TIT.search(h): t='T2_TITULAR'
    else: t='T4_OTRO'
    filas.append({'hueco':h,'fichero':f,'linea':n,'texto':txt,'tipo':t,
                  'absoluto':bool(ABS.search(txt)),'objeto':bool(OBJ.search(txt)),'ya_177':h in ya})
aud=[x for x in filas if x['absoluto'] and x['objeto']]
nuevos=[x for x in aud if not x['ya_177']]
# --- reconstruir lo que tomaron la 178 y la 179, con SUS semillas y SUS cuotas ---
rep=list(nuevos); random.Random(178).shuffle(rep)
tom178=set()
for t,k in {'T1_SOBRE_LA_KB':99,'T2_TITULAR':99,'T3_LA_UNICA_X':99,'T4_OTRO':70}.items():
    for x in [y for y in rep if y['tipo']==t][:k]: tom178.add(x['hueco'])
t4=[x for x in nuevos if x['tipo']=='T4_OTRO' and x['hueco'] not in tom178]
random.Random(179).shuffle(t4)
tom179={x['hueco'] for x in t4[:80]}
libres=[x for x in t4 if x['hueco'] not in tom179]
# --- CLASIFICADOR DE SUBFAMILIA, publicado (la 179 no lo publico) ---
NORMA=re.compile(r'\bley(es)?\b|\bnorma(s|tiv[ao])?\b|\breglamento\b|\bdecreto\b|\bdirectiva\b|'
                 r'\bregulaci[óo]n\b|\bregulador(es)?\b|\bobligaci[óo]n\b|\bobligad[oa]s?\b|\bobliga\b|'
                 r'\ben\s+vigor\b|\bvigente\b|\bsanci[óo]n\b|\bmulta(s)?\b|\bprohib\w+|\bexige\b|'
                 r'\bestatuto\b|\bAct\b|\bLaw\b|\bart[íi]culo\b|\bart\.\s*\d|\bjurisdicci[óo]n\b|'
                 r'\bderecho\b|\bdeber\b|\bcumplimiento\b|\bilegal\b|\bjur[íi]dic\w+',re.I)
REPO=re.compile(r'\brepo(sitorio)?s?\b|\bgithub\b|\bcommit\b|\bfork\b|\bstars?\b|★|\bMIT\b|\bApache\b|'
                r'\bBSD\b|\bGPL\b|\blicencia\b|\bconcesi[óo]n\b',re.I)
CIFRA=re.compile(r'\bcifra\b|\bmercado\b|\bencuesta\b|\bshare\b|\bingresos?\b|\badopci[óo]n\b|%',re.I)
INSTR=re.compile(r'\bentorno\b|\binstrumento\b|`grep|`curl|`awk|`jq|`git |\bHTTP\b|\b40[0-9]\b|\bproxy\b',re.I)
def sub(t):
    if NORMA.search(t): return 'NORMA/LEY'
    if INSTR.search(t): return 'INSTRUMENTO/ENTORNO'
    if REPO.search(t):  return 'REPO/CODIGO'
    if CIFRA.search(t): return 'CIFRA/MERCADO'
    return 'OTRO'
for x in libres: x['subfamilia']=sub(x['texto'])
import collections
print('T4 libres (no tocados por 177/178/179):', len(libres))
for k,v in collections.Counter(x['subfamilia'] for x in libres).most_common(): print(f'  {k:22} {v}')
norma=[x for x in libres if x['subfamilia']=='NORMA/LEY']
random.Random(180).shuffle(norma)
sel=norma[:64]
json.dump(sel,open(os.path.join(BASE,'muestra_t4norma180.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(f'\nNORMA/LEY disponibles = {len(norma)} ; MUESTRA (semilla 180) = {len(sel)}')
