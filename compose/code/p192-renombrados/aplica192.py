#!/usr/bin/env python3
# pasada 192 -- 192-P4: aplicar las 22 correcciones a las FILAS de los ficheros de CATALOGO.
# ALCANCE DECLARADO: agents/top.md, repos/foundations.md, verticals/solutions.md,
# compose/patterns.md. Los DOS trending.md NO se tocan: son registro fechado APPEND-ONLY
# y agents/trending.md de la 191 contiene la EVIDENCIA predecesor->sucesor; reescribirla
# destruiria la prueba. Las menciones en PROSA de intel/*.md tampoco son filas.
import subprocess, os, re
root=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
os.chdir(root)
SRC="compose/code/p192-renombrados/correcciones192.tsv"
assert os.path.exists(SRC)
ALCANCE=["agents/top.md","repos/foundations.md","verticals/solutions.md","compose/patterns.md"]
INTOCABLES=["agents/trending.md","repos/trending.md"]

pares=[]
for l in open(SRC,encoding="utf-8").read().splitlines()[1:]:
    c=l.split("\t")
    if len(c)>=3: pares.append((c[1],c[2]))
print(f"correcciones a aplicar: {len(pares)}")

def filas_con(slug, ficheros):
    n=0
    pat=re.compile(re.escape(slug), re.IGNORECASE)
    for f in ficheros:
        for ln in open(f,encoding="utf-8").read().splitlines():
            if ln.startswith("|") and pat.search(ln): n+=1
    return n

print("\n=== LINEA BASE, filas con el slug MUERTO ===")
antes_alc=sum(1 for v,_ in pares if filas_con(v,ALCANCE)>0)
antes_int=sum(1 for v,_ in pares if filas_con(v,INTOCABLES)>0)
print(f"  grupos con slug muerto en filas DEL ALCANCE:   {antes_alc} / {len(pares)}")
print(f"  grupos con slug muerto en filas de trending:   {antes_int} / {len(pares)}  (no se corrigen)")

cambios={}
for f in ALCANCE:
    t=open(f,encoding="utf-8").read(); orig=t; nf=0
    lineas=t.split("\n")
    for i,ln in enumerate(lineas):
        if not ln.startswith("|"): continue
        nueva=ln
        for viejo,nuevo in pares:
            # sustitucion EXACTA del slug, respetando mayusculas tal cual estan escritas
            nueva=re.sub(re.escape(viejo), nuevo, nueva, flags=re.IGNORECASE)
        if nueva!=ln:
            lineas[i]=nueva; nf+=1
    t="\n".join(lineas)
    if t!=orig:
        open(f,"w",encoding="utf-8").write(t)
    cambios[f]=nf
    print(f"  {f:<28} filas modificadas: {nf}")

print("\n=== RE-CORRIDA: grupos cuyo slug muerto SIGUE en filas del alcance ===")
despues=[v for v,_ in pares if filas_con(v,ALCANCE)>0]
print(f"  quedan: {len(despues)} -> {despues or 'ninguno'}")
print(f"\nTOTAL filas modificadas: {sum(cambios.values())}")
print("FIN")
