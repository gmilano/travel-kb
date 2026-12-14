#!/usr/bin/env python3
"""pasada 67 - comparador emisor/consumidor por FILAS EMPAREJADAS POR CLAVE.
Normalizacion declarada en el sobre: clave POR=(iata_code,location_type,geoname_id), clave aerolinea=pk.
Obligacion 2 (simetria): solo_en_emisor y solo_en_consumidor son COLUMNAS SEPARADAS.
Obligacion 3 (una medida mide una cosa): filas-cambiadas y celdas-cambiadas se publican por separado.
Obligacion 5 (dos denominadores): clasificadas / NO CLASIFICABLES (clave colisionada)."""
import sys, csv, collections
csv.field_size_limit(10**9)

def load(path, keycols):
    with open(path, newline='', encoding='utf-8') as fh:
        r = csv.reader(fh, delimiter='^')
        hdr = next(r)
        rows = [x for x in r if x]
    ix = [hdr.index(c) for c in keycols]
    seen = collections.Counter(tuple(x[i] for i in ix) for x in rows)
    clas, noclas = {}, []
    for x in rows:
        k = tuple(x[i] for i in ix)
        (noclas.append((k, x)) if seen[k] > 1 else clas.__setitem__(k, x))
    return hdr, clas, noclas, len(rows)

def run(name, pe, pc, keycols):
    he, ce, ne, te = load(pe, keycols)
    hc, cc, nc, tc = load(pc, keycols)
    assert he == hc, "CABECERAS DISTINTAS - abortado"
    print(f"\n{'='*78}\n### {name}   clave = {'+'.join(keycols)}\n{'='*78}")
    print(f"DENOMINADORES   emisor: {te} filas = {len(ce)} clasificadas + {len(ne)} NO CLASIFICABLES")
    print(f"                consum: {tc} filas = {len(cc)} clasificadas + {len(nc)} NO CLASIFICABLES")
    for lbl, bad in (("emisor", ne), ("consumidor", nc)):
        for k, row in bad:
            print(f"  [NO CLASIFICABLE {lbl}] clave={k} primeros bytes: {('^'.join(row))[:110]!r}")
    ke, kc = set(ce), set(cc)
    only_e, only_c, both = ke - kc, kc - ke, ke & kc
    print(f"\nSIMETRIA (columnas separadas, obligacion 2)")
    print(f"  solo_en_emisor      = {len(only_e)}")
    print(f"  solo_en_consumidor  = {len(only_c)}")
    print(f"  en_ambos            = {len(both)}")
    changed_rows = 0
    cellcount = collections.Counter()
    for k in both:
        a, b = ce[k], cc[k]
        d = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
        if d:
            changed_rows += 1
            for i in d:
                cellcount[he[i]] += 1
    tot = sum(cellcount.values())
    print(f"\nMETRICAS SEPARADAS (obligacion 3)")
    print(f"  filas en ambos con >=1 celda distinta = {changed_rows}  ({changed_rows/len(both)*100:.1f}% de la interseccion)")
    print(f"  celdas distintas (total)              = {tot}")
    print(f"  filas ANADIDAS por el emisor          = {len(only_e)}")
    print(f"  >> churn_en_sitio > altas ?  {changed_rows} vs {len(only_e)}  => {'SI' if changed_rows > len(only_e) else 'NO'}")
    if tot:
        print(f"\nCONCENTRACION DEL CHURN  (51 col.) - top 12 columnas")
        acc = 0
        for i, (col, n) in enumerate(cellcount.most_common(12), 1):
            acc += n
            print(f"  {i:2d}. {col:22s} {n:8d}  ({n/tot*100:5.1f}%)  acumulado {acc/tot*100:5.1f}%")
        top5 = sum(n for _, n in cellcount.most_common(5))
        print(f"  >> top-5 columnas = {top5/tot*100:.1f}% de las celdas cambiadas  "
              f"=> {'SI' if top5/tot >= 0.5 else 'NO'} supera el 50%")
        print(f"  >> page_rank entre las top-5 ? "
              f"{'SI' if 'page_rank' in [c for c,_ in cellcount.most_common(5)] else 'NO'}")
        print(f"  >> columnas con algun cambio = {len(cellcount)} de {len(he)}")

run("POR  optd_por_public.csv", sys.argv[1], sys.argv[2], ['iata_code','location_type','geoname_id'])
run("AIRLINE  optd_airline_best_known_so_far.csv", sys.argv[3], sys.argv[4], ['pk'])
