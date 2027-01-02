#!/usr/bin/env python3
# pasada 196 -- la CAUSA de los 722 loci que no contienen su entidad.
# Hipotesis: los dos trending.md PREPENDEN, asi que un numero de linea guardado
# antes del prepend apunta N lineas mas arriba de donde quedo el texto.
import subprocess, os, re, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
filas=[l.split('\t') for l in open('compose/code/p195-indice/entidades195.tsv',encoding='utf-8').read().splitlines()[1:]]
cache={}
def L(f):
    if f not in cache: cache[f]=open(f,encoding='utf-8').read().splitlines()
    return cache[f]
def norm(s):
    return re.sub(r'\s+',' ',re.sub(r'[*`_~\[\]]','',s)).lower()
porfich=collections.Counter(); desfases=collections.defaultdict(list)
for clase,ent,ap,primero,ultimo in filas:
    f,n=primero.rsplit(':',1); n=int(n); ls=L(f)
    if 1<=n<=len(ls) and norm(ent) in norm(ls[n-1]): continue
    porfich[f]+=1
    e=norm(ent)
    hits=[i+1 for i,ln in enumerate(ls) if e in norm(ln)]
    if hits:
        d=min(hits,key=lambda h:abs(h-n))-n
        desfases[f].append(d)
print("loci MALOS por fichero:")
for f,c in porfich.most_common(): print(f"  {c:5d}  {f}")
print("\ndesfase (linea real - linea citada), por fichero:")
for f,ds in desfases.items():
    c=collections.Counter(ds)
    print(f"  {f}: n={len(ds)}  moda={c.most_common(3)}  min={min(ds)} max={max(ds)}")
print("\n=== lineas que la pasada 195 PREPUSO a cada trending ===")
for f in ('agents/trending.md','repos/trending.md'):
    d=subprocess.run(['git','diff','--numstat','64644a3','94ef431','--',f],capture_output=True,text=True).stdout.strip()
    print(f"  git diff --numstat 64644a3 94ef431 -- {f}  ->  {d or '(sin cambio)'}")
print("FIN")
