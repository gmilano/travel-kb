import sys, csv
csv.field_size_limit(10**9)
def load(p):
    with open(p, newline='', encoding='utf-8') as fh:
        r = csv.reader(fh, delimiter='^')
        hdr = next(r)
        return hdr, [row for row in r if row]
for path in sys.argv[1:]:
    hdr, rows = load(path)
    print(f"--- {path}: {len(rows)} data rows, {len(hdr)} cols")
    def uniq(cols):
        ix=[hdr.index(c) for c in cols]
        ks=[tuple(r[i] for i in ix) for r in rows if len(r)>max(ix)]
        return len(ks), len(set(ks))
    if 'iata_code' in hdr:
        for combo in (['iata_code'],['iata_code','location_type'],['iata_code','geoname_id'],
                      ['iata_code','location_type','geoname_id'],['iata_code','envelope_id','geoname_id','location_type']):
            n,u = uniq(combo)
            print(f"   key={'+'.join(combo):55s} n={n} unique={u} {'OK-UNIQUE' if n==u else 'DUP'}")
    if 'pk' in hdr:
        for combo in (['pk'],['pk','env_id']):
            n,u = uniq(combo)
            print(f"   key={'+'.join(combo):55s} n={n} unique={u} {'OK-UNIQUE' if n==u else 'DUP'}")
    bad=[i for i,r in enumerate(rows) if len(r)!=len(hdr)]
    print(f"   rows with wrong column count: {len(bad)}")
