#!/usr/bin/env python3
"""pasada 179 -- 179-P2. Muestrear >=80 huecos T4_OTRO NO tocados por la 178 (semilla 179)
y proponer, para cada uno, la celda del corpus que podria suministrar lo que el hueco
declara ausente. NO adjudica: propone. Adjudicacion a mano (178-D3)."""
import re, os, json, random, collections
BASE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(BASE,'..','..','..'))
FICH=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
      "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus={f:open(os.path.join(R,f),encoding='utf-8',errors='replace').read().split('\n') for f in FICH}
crudos=[l.rstrip('\n') for l in open(os.path.join(R,'compose/code/p177-huecos/huecos_crudos.txt'),encoding='utf-8',errors='replace') if l.strip()]
ya=set()
for nom in ('muestra177_huecos60.txt','sin_alcance.txt','sobre_la_kb.txt'):
    p=os.path.join(R,'compose/code/p177-huecos',nom)
    if os.path.exists(p):
        for l in open(p,encoding='utf-8',errors='replace'):
            if l.strip(): ya.add(l.rstrip('\n'))
# los que la 178 YA tomo: reconstruidos con SU semilla y SU cuota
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
rep=list(nuevos); random.Random(178).shuffle(rep)
tomados178=set()
for t,k in {'T1_SOBRE_LA_KB':99,'T2_TITULAR':99,'T3_LA_UNICA_X':99,'T4_OTRO':70}.items():
    for x in [y for y in rep if y['tipo']==t][:k]: tomados178.add(x['hueco'])
t4=[x for x in nuevos if x['tipo']=='T4_OTRO' and x['hueco'] not in tomados178]
print(f'T4 nuevos totales        : {sum(1 for x in nuevos if x["tipo"]=="T4_OTRO")}')
print(f'T4 tomados por la 178    : {sum(1 for h in tomados178 if any(x["hueco"]==h and x["tipo"]=="T4_OTRO" for x in nuevos))}')
print(f'T4 DISPONIBLES para 179  : {len(t4)}')
random.Random(179).shuffle(t4)
sel=t4[:80]
NIEGA=re.compile(r'no hay|no existe|ning[úu]n|ninguna|\bcero\b|no se encontr|sin concesi',re.I)
AFIRMA=re.compile(r'en vigor|vigente|existe|publicad|aprobad|promulgad|✅|🥇|\d+\s*(?:%|★|B\b|bytes)',re.I)
STOP=set('''de la el los las un una y o en que con para por del al se es son no hay esta este como mas ya lo su sus ser
entre sobre todo toda cifra dato caso pasada anadido plano tabla fila celda hoy dos tres cuatro ningun ninguna nada
nadie nunca cero sin region regiones'''.split())
def claves(t):
    out=[];seen=set()
    for k in re.findall(r'`([^`]{3,40})`',t):
        if k.lower() not in seen: seen.add(k.lower()); out.append(k)
    for w in re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{3,}\b',t)+re.findall(r'\b[a-záéíóúñ]{7,}\b',t):
        if w.lower() not in STOP and w.lower() not in seen: seen.add(w.lower()); out.append(w)
    return out[:5]
for x in sel:
    cand=[]
    for k in claves(x['texto']):
        rx=re.compile(re.escape(k),re.I)
        for f in FICH:
            for i,l in enumerate(corpus[f],1):
                if f==x['fichero'] and abs(i-x['linea'])<6: continue
                if rx.search(l) and AFIRMA.search(l) and not NIEGA.search(l):
                    cand.append({'clave':k,'donde':f'{f}:{i}','linea':l.strip()[:170]}); break
            if len(cand)>=3: break
        if len(cand)>=3: break
    x['candidatos']=cand
json.dump(sel,open(os.path.join(BASE,'muestra_t4_179.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(f'--- MUESTRA 179 (T4, semilla 179): {len(sel)}  | con candidato: {sum(1 for x in sel if x["candidatos"])}')
