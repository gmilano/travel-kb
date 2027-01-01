# pasada 180 -- 180-P2. Saca las NO auditadas por la 179 del censo, estratificadas por region sujeto.
import json, csv, collections, os
base = os.path.join(os.path.dirname(__file__), '..', '..', '..')
cen = json.load(open(os.path.join(base, 'compose/code/p179-unica/censo179.json')))
hechas = set()
with open(os.path.join(base, 'compose/code/p179-unica/adjudicacion179.tsv')) as fh:
    for row in csv.reader(fh, delimiter='\t'):
        if len(row) > 1 and ':' in row[1]:
            hechas.add(row[1].strip())
pend = [r for r in cen if f"{r['fichero']}:{r['linea']}" not in hechas]
print(f"censo={len(cen)}  auditadas_179={len(hechas)}  PENDIENTES={len(pend)}")
print()
d = collections.Counter(r['sujeto'] for r in pend)
for k, v in d.most_common():
    print(f"  {k!r:28} {v}")
print()
print("origen_sujeto:", collections.Counter(r['origen_sujeto'] for r in pend).most_common())
json.dump(pend, open(os.path.join(os.path.dirname(__file__), 'pendientes180.json'), 'w'),
          ensure_ascii=False, indent=1)
