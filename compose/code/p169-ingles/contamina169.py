#!/usr/bin/env python3
# Paso 3: contaminacion = cuota de REPOS que contienen el homonimo DECLARADO.
# Paso 5: el termino consultado NO entra en el vocabulario de dominio (v1 circular)
#         ni se retira a los resultados (v2 sobreestricta) -- 168-D2.
import json,re
# Paso 2: homonimos LEIDOS en la lista de co-terminos y DECLARADOS aqui.
HOM = {
 'airline':      (r'\b(vim|colorscheme|color scheme|statusline|status ?line|powerline|tmux)\b', 'plugin de statusline de Vim'),
 'airline_juego':(r'\b(game|simulator|tycoon|gameplay)\b',                                      'videojuego de gestion'),
 'travel':       (r'\b(time[- ]?travel\w*|debugg?\w*|timetravel)\b',                            'time-travel debugging'),
 'trip':         (r'\b(triplet|triple|loss|pytorch|embedding|metric learning)\b',               'triplet loss (ML)'),
 'transit':      (r'\b(transitions?|animations?|animated|tween)\b',                             'transicion de UI'),
 'booking':      (r'\b(appointment|salon|barber|doctor|clinic|dentist|meeting ?room|coworking|class)\b','agenda de citas (no viaje)'),
 'hospitality':  (None,                                                                          'ninguno declarable'),
}
ORDEN=['airline','travel','booking','trip','transit','hospitality']
print(f"{'termino':<14}{'n':>4}{'contaminados':>14}{'tasa':>9}   homonimo declarado")
for t in ORDEN:
    d=json.load(open(f'res_{t}.json')); items=d['items']
    claves=[t]+([t+'_juego'] if t=='airline' else [])
    pats=[(HOM[k][0],HOM[k][1]) for k in claves if HOM[k][0]]
    if not pats:
        print(f"{t:<14}{len(items):>4}{'n/d':>14}{'n/d':>9}   {HOM[t][1]}")
        continue
    hits=0; ejemplos=[]
    for r in items:
        txt=f"{r['full_name']} {r.get('description') or ''}".lower()
        if any(re.search(p,txt) for p,_ in pats):
            hits+=1
            if len(ejemplos)<2: ejemplos.append(f"{r['full_name']} ({r['stargazers_count']}*)")
    tasa=100.0*hits/len(items)
    marca='>=20%' if tasa>=20 else ''
    print(f"{t:<14}{len(items):>4}{hits:>14}{tasa:>8.1f}% {marca:<6} {' / '.join(d[1] for d in pats)}")
    print(f"{'':<14}ej: {'; '.join(ejemplos)}")
