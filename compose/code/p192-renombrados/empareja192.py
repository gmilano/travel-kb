#!/usr/bin/env python3
# pasada 192 -- 192-P4: de los 24 grupos MISMO-HEAD, construir el par
# (slug FUERA-DE-INDICE publicado) -> (slug INDEXADO) y ver cuales estan EN FILAS.
# CERO RED en este paso. Patron 475: HEAD igual NO distingue alias de fork sin divergir.
import subprocess, os, re, collections
root=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
os.chdir(root)
G="compose/code/p192-renombrados/entrada_24grupos.tsv"
F="compose/code/p191-homonimos/firma_homo191.tsv"
for p in (G,F): assert os.path.exists(p), p          # 184-D1

lado={}
for l in open(F,encoding="utf-8").read().splitlines()[1:]:
    c=l.split("\t")
    if len(c)>=5: lado[c[1]]=(c[2],c[3],c[4])        # slug -> (raw, search, veredicto)

FICH=["agents/top.md","repos/foundations.md","verticals/solutions.md",
      "agents/trending.md","repos/trending.md","intel/market.md","intel/trends.md",
      "compose/patterns.md"]
texto={f:open(f,encoding="utf-8").read() for f in FICH}

def en_filas(slug):
    """188-D5: pertenencia al censo SIEMPRE con -i (insensible a mayusculas)."""
    out={}
    pat=re.compile(re.escape(slug), re.IGNORECASE)
    for f,t in texto.items():
        n=len([1 for ln in t.splitlines() if ln.startswith("|") and pat.search(ln)])
        if n: out[f]=n
    return out

pares=[]
for l in open(G,encoding="utf-8").read().splitlines():
    if not l.strip(): continue
    grupo, slugs = l.split("\t")
    arr=slugs.split(";")
    idx=[s for s in arr if lado.get(s,("","",""))[2]=="INDEXADO"]
    fue=[s for s in arr if lado.get(s,("","",""))[2]=="FUERA-DE-INDICE"]
    pares.append((grupo, idx, fue))

print(f"grupos MISMO-HEAD leidos: {len(pares)}")
accionables=[]; sin_lado=[]
for grupo, idx, fue in pares:
    if len(idx)==1 and len(fue)==1:
        viejo, nuevo = fue[0], idx[0]
        filas=en_filas(viejo)
        if filas: accionables.append((grupo,viejo,nuevo,filas))
        else:     sin_lado.append((grupo,viejo,nuevo,"NO aparece en filas"))
    else:
        sin_lado.append((grupo, ";".join(idx) or "-", ";".join(fue) or "-", f"idx={len(idx)} fuera={len(fue)}"))

print(f"\n=== ACCIONABLES (fuera-de-indice PUBLICADO en filas) : {len(accionables)} ===")
for g,v,n,f in accionables:
    print(f"  {g:<26} {v:<44} -> {n:<44} {f}")
print(f"\n=== NO ACCIONABLES : {len(sin_lado)} ===")
for g,a,b,why in sin_lado:
    print(f"  {g:<26} idx={a:<40} fuera={b:<40} {why}")

with open("compose/code/p192-renombrados/correcciones192.tsv","w",encoding="utf-8") as fh:
    fh.write("grupo\tviejo_fuera_de_indice\tnuevo_indexado\tficheros_con_filas\n")
    for g,v,n,f in accionables:
        fh.write(f"{g}\t{v}\t{n}\t{','.join(f'{k}:{x}' for k,x in f.items())}\n")
print("\nFIN")
