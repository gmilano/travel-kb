#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 186-P5 / 186-P6. Es un slug NUEVO para esta KB?

Universo de referencia, declarado en el sobre:
  (a) compose/code/p171-descubre/censo_total.txt  (2.157 slugs)
  (b) TODO slug citado en los 9 ficheros del corpus
Comparacion en MINUSCULAS (la KB ya midio en la 172 que el censo no es case-sensitive).
"""
import re, os, sys, json

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md","README.md"]
TOK = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*')
# 186-P2: la LIMPIA REPARADA conserva el guion bajo. Se usa la reparada para CENSAR,
# porque censar con la rota haria invisible todo slug con "_" (que es justo el defecto).
LIMPIA = re.compile(r'[`*]')

universo = set()
ct = os.path.join(RAIZ, 'compose/code/p171-descubre/censo_total.txt')
n_censo = 0
for l in open(ct, encoding='utf-8'):
    s = l.strip()
    if s:
        universo.add(s.lower()); n_censo += 1
n_solo_censo = len(universo)
for f in F:
    p = os.path.join(RAIZ, f)
    if not os.path.exists(p): continue
    for l in open(p, encoding='utf-8'):
        for m in TOK.findall(LIMPIA.sub('', l)):
            universo.add(m.lower())

CANAL_A = """yealexchen/flyai
Azure-Samples/azure-ai-travel-agents
nirbar1985/ai-travel-agent
bytewiz3/TravelGPT
tonykipkemboi/trip_planner_agent
All-Hands-AI/OpenHands
virajmishra1/wander-agent
bjornmelin/openai-agents-travel-graph
luillyfe/travel-agent
ezahpizza/travel-agent-backend
lohiyah/tripwhisperer
Shubhamsaboo/awesome-llm-apps
michaelpersonal/trip-optimizer
Danceiny/gotry
mater1996/travel-planning
JourniOne-ai/JourniOne-Planning-Skills
RajveerSingh-24/ai_travel_agent
zero-to-mastery/travel-guide
philipposk/Travel
pydevcasts/travelai
birajcoder/travel-guide-ai
busrarafa/ai-travel-planner
angelfire/traveling
apache/ofbiz
frappe/erpnext
imcody/ASP.NET-MVC-Customer-Billing-Management""".split()

CANAL_B = """unseen1980/awesome-travel
MobilityData/awesome-transit
derhuerst/awesome-gtfs
CUTR-at-USF/awesome-transit
hove-io/transit_model
kleag/otripy
Qloapps/QloApps
TelivityAI/haip
Kamra-PMS/kamra-pms
gs-ysingh/travel-mcp-server
prakashsanker/flights-mcp-server
soren-olympus/amadeus-mcp
fiqcodes/amadeus-mcp-server
gondola-ai/gondola-mcp
skarlekar/mcp_travelassistant
opspawn/Google-Flights-MCP-Server
smamidipaka6/flights-mcp-server
NeTEx-CEN/NeTEx
walker76-school/hotel-management-system
awesomelistsio/awesome-travel-blogging
kevit/awesome-flights""".split()

print(f'UNIVERSO: {n_censo} lineas de censo_total.txt -> {n_solo_censo} slugs distintos')
print(f'          + corpus de 9 ficheros = {len(universo)} slugs distintos en total')
print()
res = {}
for nombre, canal in (('A (mandadas, global)', CANAL_A), ('B (artefacto curado)', CANAL_B)):
    nuevos = [s for s in canal if s.lower() not in universo]
    yaest  = [s for s in canal if s.lower() in universo]
    res[nombre] = nuevos
    print(f'=== CANAL {nombre}: {len(canal)} candidatos ===')
    print(f'  YA EN CENSO : {len(yaest):3}  ({100*len(yaest)/len(canal):.1f} %)')
    print(f'  NUEVOS      : {len(nuevos):3}  ({100*len(nuevos)/len(canal):.1f} %)')
    for s in nuevos: print(f'      NUEVO  {s}')
    print()
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nuevos186.json'),'w'),
          indent=1, ensure_ascii=False)
