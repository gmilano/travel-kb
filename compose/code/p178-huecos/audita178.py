#!/usr/bin/env python3
"""pasada 178 -- 178-P2. Para cada hueco: extraer el OBJETO que se declara ausente y
buscar en el corpus una celda que lo SUMINISTRE. No decide: propone candidatos para
adjudicacion manual. La adjudicacion separa PLENA de PARCIAL (como la 177)."""
import json, re, os, collections
BASE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(BASE,'..','..','..'))
FICH=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
      "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus={f:open(os.path.join(R,f),encoding='utf-8',errors='replace').read().split('\n') for f in FICH}
sel=json.load(open(os.path.join(BASE,'muestra178.json'),encoding='utf-8'))
# afirmativo = la linea suministra algo (en vigor, existe, publicado, cifra con unidad)
AFIRMA=re.compile(r'en vigor|vigente|EXISTE|publicad|aprobad|promulgad|\bsí\b|✅|🥇|\d+\s*(?:%|★|B USD|M USD|bytes|B\b)',re.I)
NIEGA=re.compile(r'no hay|no existe|ning[úu]n|ninguna|cero|sin \w+|no se encontr',re.I)
STOP=set('de la el los las un una y o en que con para por del al se es son no hay esta este como más ya lo su sus ser entre sobre todo toda cifra dato caso'.split())
def claves(t):
    ks=[k.strip('`') for k in re.findall(r'`([^`]{3,40})`',t)]
    ks+= [w for w in re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{3,}\b',t)]
    ks+= [w for w in re.findall(r'\b[a-záéíóúñ]{6,}\b',t) if w not in STOP]
    vistos=set(); out=[]
    for k in ks:
        if k.lower() not in vistos: vistos.add(k.lower()); out.append(k)
    return out[:6]
res=[]
for x in sel:
    cand=[]
    for k in claves(x['texto']):
        pat=re.compile(re.escape(k),re.I)
        for f,ls in corpus.items():
            for i,l in enumerate(ls,1):
                if f==x['fichero'] and abs(i-x['linea'])<6: continue
                if pat.search(l) and AFIRMA.search(l) and not NIEGA.search(l):
                    cand.append({'clave':k,'donde':f'{f}:{i}','linea':l.strip()[:200]})
                    break
            if len(cand)>=5: break
        if len(cand)>=5: break
    res.append({**x,'candidatos':cand})
json.dump(res,open(os.path.join(BASE,'candidatos178.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
con=[r for r in res if r['candidatos']]
print(f'huecos auditados        : {len(res)}')
print(f'con candidato a contradiccion: {len(con)}')
print('--- por tipo: auditados / con candidato ---')
c=collections.Counter(r['tipo'] for r in res); d=collections.Counter(r['tipo'] for r in con)
for t in ('T1_SOBRE_LA_KB','T2_TITULAR','T3_LA_UNICA_X','T4_OTRO'):
    print(f'  {t:16s} {c[t]:4d} / {d[t]:4d}   tasa bruta {100*d[t]/c[t] if c[t] else 0:5.1f} %')
