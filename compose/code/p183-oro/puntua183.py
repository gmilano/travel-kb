import sys
# Metrica: IGUALDAD EXACTA de cadena entre oro y etiqueta del brazo.
# Se usa la MISMA metrica que la 182 publico sobre las 46, para que las dos cifras sean comparables.
a46 = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
a42 = [l.rstrip('\n').split('\t') for l in open(sys.argv[2])][1:]
res = {}
for nm, idx in (("A",3),("B",4),("C",5)):
    ok46 = sum(1 for r in a46 if r[1] == r[idx])
    res[nm] = [ok46]
for nm, idx in (("A",2),("B",3),("C",4)):
    ok42 = sum(1 for r in a42 if r[1] == r[idx])
    res[nm].append(ok42)
print(f"{'brazo':6} {'46 disputa':>12} {'42 acuerdo':>12} {'88 total':>12}")
for nm in ("A","B","C"):
    o46, o42 = res[nm]
    print(f"{nm:6} {o46:3}/46 {100*o46/46:5.1f}% {o42:3}/42 {100*o42/42:5.1f}% {o46+o42:3}/88 {100*(o46+o42)/88:5.1f}%")
# oro publicado (lo que la KB tenia escrito) sobre las 46
oro_pub = sum(1 for r in a46 if r[1] == r[2])
print(f"\nPUBLICADO (oro_181) sobre las 46: {oro_pub}/46 = {100*oro_pub/46:.1f}%")
