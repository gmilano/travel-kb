#!/usr/bin/env python3
# Paso 4: anadir una segunda palabra del dominio y repetir la medida con el MISMO homonimo.
import json,re
PARES = {
 'public transit':     ('transit',     r'\b(transitions?|animations?|animated|tween)\b'),
 'transit feed':       ('transit',     r'\b(transitions?|animations?|animated|tween)\b'),
 'airline booking':    ('airline',     r'\b(vim|colorscheme|color scheme|statusline|status ?line|powerline|tmux|game|simulator|tycoon|gameplay)\b'),
 'airline reservation':('airline',     r'\b(vim|colorscheme|color scheme|statusline|status ?line|powerline|tmux|game|simulator|tycoon|gameplay)\b'),
 'travel itinerary':   ('travel',      r'\b(time[- ]?travel\w*|debugg?\w*|timetravel)\b'),
 'travel planner':     ('travel',      r'\b(time[- ]?travel\w*|debugg?\w*|timetravel)\b'),
}
BASE = {'transit':73.0,'airline':39.0,'travel':21.0}
print(f"{'par de dos palabras':<22}{'n':>4}{'cont.':>7}{'tasa':>8}   {'una palabra':>12}   veredicto")
for par,(uno,pat) in PARES.items():
    d=json.load(open('res_'+par.replace(' ','_')+'.json')); items=d['items']
    hits=sum(1 for r in items if re.search(pat, f"{r['full_name']} {r.get('description') or ''}".lower()))
    tasa=100.0*hits/len(items)
    ver='LIMPIO' if tasa<20 else 'SIGUE SUCIO'
    print(f"{par:<22}{len(items):>4}{hits:>7}{tasa:>7.1f}%   {uno+' '+str(BASE[uno])+'%':>12}   {ver}")
