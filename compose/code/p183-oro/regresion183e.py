import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clasifica182 as C, clasifica183 as D, clasifica183e as E
cdir = sys.argv[1]
oro = {}
for fn in sys.argv[2:]:
    for i, l in enumerate(open(fn)):
        if i == 0: continue
        f = l.rstrip('\n').split('\t'); oro[f[0]] = f[1]
def cuerpo(s):
    pre = s.replace('/', '_') + '__'
    for f in os.listdir(cdir):
        if f.startswith(pre): return open(os.path.join(cdir,f),encoding='utf-8',errors='replace').read()
n=ok={'C':0,'D':0,'E':0}; n=0; chg=[]
for s,g in sorted(oro.items()):
    t=cuerpo(s)
    if t is None: continue
    n+=1
    for nm,mod in (('C',C),('D',D),('E',E)):
        v,_=mod.clasifica(t)
        if v==g: ok[nm]+=1
    d,_=D.clasifica(t); e,_=E.clasifica(t)
    if d!=e: chg.append((s,g,d,e,'MEJORA' if (e==g and d!=g) else ('REGRESION' if (d==g and e!=g) else 'NEUTRO')))
for nm in 'CDE': print(f"brazo {nm}: {ok[nm]}/{n} = {100*ok[nm]/n:.1f}%")
print(f"\ncambios D->E: {len(chg)}")
for s,g,d,e,k in chg: print(f"  [{k:9}] {s}\n              oro={g}  D={d}  E={e}")
print("\nrecuento:", {k:sum(1 for x in chg if x[4]==k) for k in ('MEJORA','REGRESION','NEUTRO')})

# --- segunda metrica: REFINAMIENTO cuenta como acierto -------------------------------
def refina(v, g):
    """v refina a g si v es g mas precisa: mismo prefijo de elementos + version anadida."""
    return v != g and v.startswith(g + '-') and g.startswith('CC-')
n2 = 0; okr = {'C':0,'D':0,'E':0}
for s, g in sorted(oro.items()):
    t = cuerpo(s)
    if t is None: continue
    n2 += 1
    for nm, mod in (('C',C),('D',D),('E',E)):
        v,_ = mod.clasifica(t)
        if v == g or refina(v, g): okr[nm] += 1
print("\n--- metrica 2: un REFINAMIENTO de la etiqueta de oro cuenta como acierto ---")
for nm in 'CDE': print(f"brazo {nm}: {okr[nm]}/{n2} = {100*okr[nm]/n2:.1f}%")
