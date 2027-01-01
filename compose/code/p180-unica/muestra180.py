# pasada 180 -- 180-P2. Muestra ESTRATIFICADA 12 por region sujeto, semilla 180. Reproducible.
import json, random, os, collections
d = os.path.dirname(__file__)
pend = json.load(open(os.path.join(d, 'pendientes180.json')))
por = collections.defaultdict(list)
for r in pend:
    por[r['sujeto']].append(r)
sel = []
for reg in ['North America', 'EMEA', 'APAC', 'LATAM']:
    grupo = sorted(por[reg], key=lambda r: (r['fichero'], r['linea']))
    random.Random(180).shuffle(grupo)
    sel += grupo[:12]
json.dump(sel, open(os.path.join(d, 'muestra180.json'), 'w'), ensure_ascii=False, indent=1)
print(f"seleccionadas = {len(sel)}")
print(collections.Counter(r['sujeto'] for r in sel).most_common())
