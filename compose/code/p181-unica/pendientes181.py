# pasada 181 -- 181-P3. Residuo tras DOS muestreos (179 y 180), estratificado por region sujeto.
import json, csv, collections, os
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
cen = json.load(open(os.path.join(base, 'compose/code/p179-unica/censo179.json')))
hechas = set()
for tsv in ('compose/code/p179-unica/adjudicacion179.tsv',
            'compose/code/p180-unica/adjudicacion180.tsv'):
    with open(os.path.join(base, tsv)) as fh:
        for row in csv.reader(fh, delimiter='\t'):
            if len(row) > 1 and ':' in row[1]:
                hechas.add(row[1].strip())
pend = [r for r in cen if f"{r['fichero']}:{r['linea']}" not in hechas]
print(f"censo={len(cen)}  ya_auditadas={len(hechas)}  PENDIENTES={len(pend)}")
print(collections.Counter(r['sujeto'] for r in pend).most_common())
print("origen_sujeto:", collections.Counter(r['origen_sujeto'] for r in pend).most_common())
json.dump(pend, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pendientes181.json'), 'w'),
          ensure_ascii=False, indent=1)
