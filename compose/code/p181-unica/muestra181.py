# pasada 181 -- 181-P3. Muestra ESTRATIFICADA 11 por region sujeto, semilla 181. Reproducible.
import json, random, os, collections
d = os.path.dirname(os.path.abspath(__file__))
pend = json.load(open(os.path.join(d, 'pendientes181.json')))
por = collections.defaultdict(list)
for r in pend:
    por[r['sujeto']].append(r)
sel = []
for reg in ['North America', 'EMEA', 'APAC', 'LATAM']:
    grupo = sorted(por[reg], key=lambda r: (r['fichero'], r['linea']))
    random.Random(181).shuffle(grupo)
    sel += grupo[:11]
json.dump(sel, open(os.path.join(d, 'muestra181.json'), 'w'), ensure_ascii=False, indent=1)
print(f"seleccionadas = {len(sel)}")
print(collections.Counter(r['sujeto'] for r in sel).most_common())
