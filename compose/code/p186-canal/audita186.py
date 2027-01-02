#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 184-D3 APLICADO: el canal A dio 100,0 %. Antes de titular, se audita.

Tres preguntas, ninguna de forma:
  1. Cada candidato de A, DONDE aparece? (fichero:linea de la primera cita)
  2. La cita esta en el CENSO, en el CORPUS, o en los DOS?
  3. 89-D7 / 87-D1: el token que casa, es un REPO o una RUTA DE FICHERO?
     Se imprime la linea entera para que se pueda juzgar a ojo.
"""
import re, os
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md","README.md"]
LIMPIA = re.compile(r'[`*]')
CANAL_A = """yealexchen/flyai Azure-Samples/azure-ai-travel-agents nirbar1985/ai-travel-agent
bytewiz3/TravelGPT tonykipkemboi/trip_planner_agent All-Hands-AI/OpenHands
virajmishra1/wander-agent bjornmelin/openai-agents-travel-graph luillyfe/travel-agent
ezahpizza/travel-agent-backend lohiyah/tripwhisperer Shubhamsaboo/awesome-llm-apps
michaelpersonal/trip-optimizer Danceiny/gotry mater1996/travel-planning
JourniOne-ai/JourniOne-Planning-Skills RajveerSingh-24/ai_travel_agent
zero-to-mastery/travel-guide philipposk/Travel pydevcasts/travelai birajcoder/travel-guide-ai
busrarafa/ai-travel-planner angelfire/traveling apache/ofbiz frappe/erpnext
imcody/ASP.NET-MVC-Customer-Billing-Management""".split()

censo = {l.strip().lower() for l in open(os.path.join(RAIZ,'compose/code/p171-descubre/censo_total.txt'),encoding='utf-8') if l.strip()}
corpus = {}   # slug.lower() -> (fichero, linea, texto)
for f in F:
    p = os.path.join(RAIZ, f)
    if not os.path.exists(p): continue
    for i,l in enumerate(open(p,encoding='utf-8'),1):
        for m in re.findall(r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*', LIMPIA.sub('',l)):
            k=m.lower()
            if k not in corpus: corpus[k]=(f,i,l.rstrip()[:150])

solo_censo=[]; solo_corpus=[]; ambos=[]; ninguno=[]
for s in CANAL_A:
    k=s.lower(); c = k in censo; r = k in corpus
    (ambos if (c and r) else solo_censo if c else solo_corpus if r else ninguno).append(s)

print('=== 184-D3 -- AUDITORIA DEL 100,0 % DEL CANAL A ===')
print(f'  en censo Y corpus : {len(ambos)}')
print(f'  SOLO en censo     : {len(solo_censo)}')
print(f'  SOLO en corpus    : {len(solo_corpus)}')
print(f'  en NINGUNO        : {len(ninguno)}')
print()
print('  --- los que estan SOLO en el censo (no citados en texto) ---')
for s in solo_censo: print(f'      {s}')
print()
print('  --- 89-D7: la cita en el corpus, es repo o RUTA? linea entera ---')
for s in ambos+solo_corpus:
    f,i,t = corpus[s.lower()]
    print(f'    {s}')
    print(f'       {f}:{i}  {t}')
