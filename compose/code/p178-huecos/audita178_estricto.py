#!/usr/bin/env python3
"""pasada 178 -- 178-D3. audita178.py dio 98 de 100 y NO mide nada: su extractor de
claves admitia cualquier palabra comun de 6+ letras, asi que bastaba co-ocurrencia con
un marcador afirmativo. Misma forma que la cota-con-clase-residual de retail p89.
Version estricta: SOLO objetos NOMBRADOS (identificador entre backticks con / . - _ o
mayusculas, o nombre propio de 5+ letras). Sigue siendo un PROPONEDOR, no un juez."""
import json, re, os, collections
BASE=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(BASE,'..','..','..'))
FICH=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
      "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus={f:open(os.path.join(R,f),encoding='utf-8',errors='replace').read().split('\n') for f in FICH}
sel=json.load(open(os.path.join(BASE,'muestra178.json'),encoding='utf-8'))
AFIRMA=re.compile(r'en vigor|vigente|EXISTE|publicad|aprobad|promulgad|✅|\d+\s*(?:%|★|B USD|M USD)',re.I)
NIEGA=re.compile(r'no hay|no existe|ning[úu]n|ninguna|cero|no se encontr|nunca',re.I)
# SOLO objetos nombrados
def claves(t):
    ks=[]
    for k in re.findall(r'`([^`]{3,44})`',t):
        if re.search(r'[/._-]',k) or re.search(r'[A-Z]{2,}',k) or re.match(r'^[A-Z]',k): ks.append(k)
    for k in re.findall(r'\b(?:[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{4,}(?:\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,})?)\b',t):
        if k.split()[0] not in ('Para','Pero','Esta','Este','Esto','Lo','La','El','Los','Las','Cota','Pasada','Serie','Solo','Sólo','Todos','Toda'): ks.append(k)
    v=set(); o=[]
    for k in ks:
        if k.lower() not in v: v.add(k.lower()); o.append(k)
    return o[:5]
res=[]
for x in sel:
    ks=claves(x['texto']); cand=[]
    for k in ks:
        pat=re.compile(r'(?<![\w/-])'+re.escape(k)+r'(?![\w-])',re.I)
        for f,ls in corpus.items():
            for i,l in enumerate(ls,1):
                if f==x['fichero'] and abs(i-x['linea'])<8: continue
                if pat.search(l) and AFIRMA.search(l) and not NIEGA.search(l):
                    cand.append({'clave':k,'donde':f'{f}:{i}','linea':l.strip()[:190]}); break
            if len(cand)>=3: break
        if len(cand)>=3: break
    res.append({**x,'claves':ks,'candidatos':cand})
json.dump(res,open(os.path.join(BASE,'candidatos178_estricto.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
con=[r for r in res if r['candidatos']]
sin_clave=[r for r in res if not r['claves']]
print(f'auditados: {len(res)}  | sin objeto NOMBRADO (no adjudicables): {len(sin_clave)}')
print(f'con candidato estricto: {len(con)}  (el laxo daba 98)')
c=collections.Counter(r['tipo'] for r in res); d=collections.Counter(r['tipo'] for r in con)
for t in ('T1_SOBRE_LA_KB','T2_TITULAR','T3_LA_UNICA_X','T4_OTRO'):
    print(f'  {t:16s} {c[t]:4d} auditados / {d[t]:4d} con candidato  => {100*d[t]/c[t] if c[t] else 0:5.1f} %')
