#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""199-P5: el canal mandado, DECIMA pasada.  Denominador PRIMERO (`Patron 482`).
Separa el rendimiento de las consultas GLOBALES del de las REGIONALES, que es la comparativa sellada.
CERO RED aqui: solo cruza contra el indice de la KB.  La verificacion de las NUEVAS va aparte."""
import os,re,subprocess,json,collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
GLOBAL=[  # consultas 1-4, año CALCULADO
 ('q1','yealexchen/flyai'),('q1','nirbar1985/ai-travel-agent'),('q1','bytewiz3/TravelGPT'),
 ('q1','Azure-Samples/azure-ai-travel-agents'),('q1','tonykipkemboi/trip_planner_agent'),
 ('q1','sugeerth/agentic_data'),('q1','pakagronglb/ai-travel-agent'),
 ('q1','ezahpizza/travel-agent-backend'),('q1','jongalloway/travel-booking-agents'),
 ('q1','Shubhamsaboo/awesome-llm-apps'),('q1','anyopensource/awesome-llm-apps'),
 ('q2','michaelpersonal/trip-optimizer'),('q2','RajveerSingh-24/ai_travel_agent'),
 ('q2','zero-to-mastery/travel-guide'),('q2','JourniOne-ai/JourniOne-Planning-Skills'),
 ('q2','philipposk/Travel'),('q2','busrarafa/ai-travel-planner'),('q2','birajcoder/travel-guide-ai'),
 ('q2','pydevcasts/travelai'),('q2','angelfire/traveling'),
 ('q3','apache/ofbiz'),('q3','frappe/erpnext'),('q3','phptravels/phptravels'),
]
REGIONAL=[]   # consultas 5-8: NI UN SOLO repositorio devuelto.  Se escribe, no se calla.
CONT=['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
      'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
blob='\n'.join(open(f,encoding='utf-8',errors='replace').read() for f in CONT).lower()
def en_kb(s):
    o,r=s.lower().split('/',1)
    return (s.lower() in blob) or (r in blob and o in blob)
print("== DENOMINADOR PRIMERO (Patron 482) ==")
print(f"  consultas mandadas corridas      : 8 de 8  (4 globales + 4 regionales), año CALCULADO = {subprocess.run(['date','-u','+%Y'],capture_output=True,text=True).stdout.strip()}")
print(f"  repositorios devueltos GLOBAL    : {len(GLOBAL)}")
print(f"  repositorios devueltos REGIONAL  : {len(REGIONAL)}")
print()
ng=[s for _,s in GLOBAL if not en_kb(s)]; nr=[s for _,s in REGIONAL if not en_kb(s)]
print("== YA EN EL INDICE vs NUEVOS ==")
print(f"  GLOBAL   : {len(GLOBAL)-len(ng)} de {len(GLOBAL)} ya en el indice  ->  {len(ng)} NUEVOS")
for s in ng: print(f"      NUEVO  {s}")
print(f"  REGIONAL : {len(REGIONAL)-len(nr)} de {len(REGIONAL)} ya en el indice  ->  {len(nr)} NUEVOS")
print()
print(f"COTA 199-P5: |nuevos_global - nuevos_regional| = |{len(ng)} - {len(nr)}| = {abs(len(ng)-len(nr))}   (sellado: >= 2)")
json.dump({'global':[list(x) for x in GLOBAL],'regional':REGIONAL,'nuevos_global':ng,'nuevos_regional':nr},
          open('compose/code/p199-canal/canal199.json','w'),indent=1,ensure_ascii=False)
print("\nFIN")
