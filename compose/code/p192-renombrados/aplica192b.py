#!/usr/bin/env python3
# pasada 192 -- 192-P4, SEGUNDA version. La primera (aplica192.py) corrompio 10 filas de
# MAPA DE RENOMBRES: su SUJETO es el par predecesor->sucesor, y sustituir el predecesor
# por el sucesor borra la evidencia y deja "X -> X". Defecto 192-D5.
# GUARDA: no se toca una fila que (a) lleve marca de mapa/identidad, (b) ya contenga el
# slug NUEVO, o (c) contenga ambos. Ademas se exige FRONTERA DERECHA en el slug, porque
# 'yealexchen/flyai' es PREFIJO de 'yealexchen/flyai-skill' (190-D1, misma familia).
import subprocess, os, re
root=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
os.chdir(root)
SRC="compose/code/p192-renombrados/correcciones192.tsv"
assert os.path.exists(SRC)
ALCANCE=["agents/top.md","repos/foundations.md","verticals/solutions.md","compose/patterns.md"]

MARCAS=re.compile(r'RENOMBRAD|MISMO[- _]?HEAD|MISMO[- _]?REPO|✅ *MISMO|alias|renombre|'
                  r'UN repo|tres slugs|dos slugs|marca de archivado|marca de muerto|'
                  r'nombre can[oó]nico|mapa de renombres|sucesor|predecesor|'
                  r'FUERA-DE-INDICE|no est[aá] en el [ií]ndice', re.IGNORECASE)

pares=[]
for l in open(SRC,encoding="utf-8").read().splitlines()[1:]:
    c=l.split("\t")
    if len(c)>=3: pares.append((c[1],c[2]))

# FRONTERA DERECHA: el slug no puede ir seguido de [A-Za-z0-9._-] (evita flyai -> flyai-skill)
def patron(slug): return re.compile(re.escape(slug)+r'(?![A-Za-z0-9._-])', re.IGNORECASE)
PAT={v:patron(v) for v,_ in pares}

tot_mod=0; tot_guard=0; detalle=[]
for f in ALCANCE:
    lineas=open(f,encoding="utf-8").read().split("\n")
    nf=0; ng=0
    for i,ln in enumerate(lineas):
        if not ln.startswith("|"): continue
        if MARCAS.search(ln):
            if any(PAT[v].search(ln) for v,_ in pares): ng+=1
            continue                                   # GUARDA (a)
        nueva=ln; toco=False
        for viejo,nuevo in pares:
            if not PAT[viejo].search(ln): continue
            if patron(nuevo).search(ln):               # GUARDA (b)/(c): ya cita el nuevo
                ng+=1; continue
            nueva=PAT[viejo].sub(nuevo,nueva); toco=True
        if toco and nueva!=ln:
            lineas[i]=nueva; nf+=1
    open(f,"w",encoding="utf-8").write("\n".join(lineas))
    detalle.append((f,nf,ng)); tot_mod+=nf; tot_guard+=ng
    print(f"  {f:<28} filas corregidas: {nf:<4} filas PROTEGIDAS por la guarda: {ng}")

def grupos_con_muerto():
    r=[]
    for v,_ in pares:
        p=PAT[v]
        hit=False
        for f in ALCANCE:
            for ln in open(f,encoding="utf-8").read().splitlines():
                if ln.startswith("|") and p.search(ln) and not MARCAS.search(ln):
                    hit=True; break
            if hit: break
        if hit: r.append(v)
    return r

q=grupos_con_muerto()
print(f"\nTOTAL filas corregidas: {tot_mod} | filas protegidas: {tot_guard}")
print(f"RE-CORRIDA 192-P4: grupos con slug muerto aun en fila NO-mapa del alcance: {len(q)} -> {q or 'ninguno'}")
print("FIN")
