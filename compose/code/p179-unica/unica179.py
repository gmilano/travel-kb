#!/usr/bin/env python3
"""pasada 179 -- 179-P1. Censar TODA la familia «la única región X» (no solo «donde»,
que es el 48 % de ella) y proponer, para cada afirmacion, celdas del propio corpus que
la contradigan atribuyendo el MISMO predicado a OTRA region.
NO adjudica: propone. La adjudicacion es a mano (178-D3)."""
import re, os, json, random, unicodedata
BASE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(BASE, '..', '..', '..'))
FICH = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus = {f: open(os.path.join(R,f),encoding='utf-8',errors='replace').read().split('\n') for f in FICH}

REG = {'North America': re.compile(r'North America|Norteam[ée]rica|\bNA\b|EE\.?UU|Estados Unidos|Canad[áa]|\bUSA?\b',re.I),
       'EMEA': re.compile(r'\bEMEA\b|Europa|\bUE\b|\bEU\b|Golfo|Emiratos|Arabia|[ÁA]frica|Reino Unido',re.I),
       'APAC': re.compile(r'\bAPAC\b|Asia|Jap[óo]n|Corea|China|India|Singapur|Australia',re.I),
       'LATAM': re.compile(r'\bLATAM\b|Latinoam[ée]rica|Am[ée]rica Latina|Brasil|M[ée]xico|Chile|Per[úu]|Colombia|Argentina',re.I)}
FAM = re.compile(r'la única región ([a-zñáéíóú]+)', re.I)
STOP = set('''de la el los las un una y o en que con para por del al se es son no hay esta este como mas ya lo su sus
ser entre sobre todo toda donde cual cuyo cuya cuyas cuyos region regiones unica unico mundo sigue siendo ademas
primera segunda tercera cuarta pasada anadido plano tabla fila celda dato cifra caso hoy dos tres'''.split())

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c)!='Mn')

def kws(t):
    out=[]; seen=set()
    for k in re.findall(r'`([^`]{3,40})`', t): 
        if norm(k) not in seen: seen.add(norm(k)); out.append(k)
    for w in re.findall(r'\b[a-zA-ZñÑáéíóúÁÉÍÓÚ]{6,}\b', t):
        if norm(w) not in STOP and norm(w) not in seen: seen.add(norm(w)); out.append(w)
    return out[:8]

filas=[]
for f in FICH:
    for i,l in enumerate(corpus[f],1):
        for m in FAM.finditer(l):
            pred = l[m.end():][:220]
            antes = l[:m.start()]
            # region sujeto: la ultima nombrada ANTES del constructo en la linea; si no, cabecera previa
            sub=None; best=-1
            for rg,rx in REG.items():
                for mm in rx.finditer(antes):
                    if mm.start()>best: best=mm.start(); sub=rg
            origen='linea'
            if sub is None:
                for j in range(i-1, max(0,i-400), -1):
                    lj = corpus[f][j-1]
                    if lj.startswith('#'):
                        for rg,rx in REG.items():
                            if rx.search(lj): sub=rg; origen=f'cabecera:{j}'; break
                        if sub: break
            filas.append({'fichero':f,'linea':i,'prep':m.group(1).lower(),'sujeto':sub,
                          'origen_sujeto':origen,'predicado':pred.strip(),'texto':l.strip()[:300]})

# candidatos de contradiccion: misma clave, OTRA region, linea afirmativa
NIEGA = re.compile(r'no hay|no existe|ning[úu]n|ninguna|\bcero\b|no se encontr|sin concesi', re.I)
for x in filas:
    ks = kws(x['predicado'])
    x['claves']=ks; cand=[]
    for k in ks:
        rx = re.compile(re.escape(k), re.I)
        for f in FICH:
            for i,l in enumerate(corpus[f],1):
                if f==x['fichero'] and abs(i-x['linea'])<4: continue
                if not rx.search(l) or NIEGA.search(l): continue
                otras=[rg for rg,r2 in REG.items() if r2.search(l) and rg!=x['sujeto']]
                if otras and FAM.search(l) is None:
                    cand.append({'clave':k,'donde':f'{f}:{i}','regiones':otras,'linea':l.strip()[:220]})
                    break
            if len(cand)>=6: break
        if len(cand)>=6: break
    x['candidatos']=cand

json.dump(filas, open(os.path.join(BASE,'censo179.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'FAMILIA «la única región X» censada: {len(filas)} ocurrencias')
import collections
print('--- por preposicion ---')
for p,c in collections.Counter(x['prep'] for x in filas).most_common(): print(f'  {p:12s} {c:4d}')
print('--- por fichero ---')
for f,c in collections.Counter(x['fichero'] for x in filas).most_common(): print(f'  {f:26s} {c:4d}')
print('--- region sujeto ---')
for s,c in collections.Counter(str(x['sujeto']) for x in filas).most_common(): print(f'  {str(s):16s} {c:4d}')
print(f'--- con al menos un candidato: {sum(1 for x in filas if x["candidatos"])} de {len(filas)}')
# muestra para adjudicacion manual, semilla 179
pool=[x for x in filas]
random.Random(179).shuffle(pool)
sel=pool[:30]
json.dump(sel, open(os.path.join(BASE,'muestra179.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'--- MUESTRA 179 para adjudicacion a mano: {len(sel)} (semilla 179)')
