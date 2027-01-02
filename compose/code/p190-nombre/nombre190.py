# pasada 190 -- 190-P3 (nominacion 2 de la 189). CERO RED.
# Re-puntua 187/188/189 descontando todo "nuevo" cuyo NOMBRE de repositorio coincide
# con el de un miembro del censo DE OTRO DUENYO (Patron 481: fork divergente).
# 185-D1: la columna 2 NO significa lo mismo en 188 y 189 -- se lee distinto por pasada.
# El censo usado es el MISMO artefacto fijo (p171) para las tres, declarado.
import json,collections
CENSO="compose/code/p171-descubre/censo_total.txt"
censo=[l.strip() for l in open(CENSO) if l.strip()]
por_nombre=collections.defaultdict(set)
for s in censo:
    if "/" in s:
        o,n=s.split("/",1); por_nombre[n.lower()].add(o.lower())
def nuevos_187():
    return [l.strip() for l in open("compose/code/p187-canales/nuevos_B187.txt") if l.strip()]
def nuevos_188():
    out=[]
    for l in open("compose/code/p188-canales/censo_B188.tsv"):
        p=l.rstrip("\n").split("\t")
        if len(p)>=2 and p[1]=="NUEVO": out.append(p[0])
    return out
def nuevos_189():
    out=[]
    for l in open("compose/code/p189-canales/censo_B189.tsv"):
        p=l.rstrip("\n").split("\t")
        if len(p)>=2 and p[0]!="slug" and p[1].isdigit() and int(p[1])==0: out.append(p[0])
    return out
DEN={"187":41,"188":44,"189":57}
NUM={"187":nuevos_187,"188":nuevos_188,"189":nuevos_189}
print(f"{'pasada':<8}{'den':>5}{'num':>6}{'rend%':>8}   {'descontados_por_NOMBRE':>22}{'num2':>6}{'rend2%':>8}{'caida_pp':>10}")
res={}
for p in ("187","188","189"):
    nue=NUM[p](); den=DEN[p]; desc=[]
    for s in nue:
        if "/" not in s: continue
        o,n=s.split("/",1)
        duenyos=por_nombre.get(n.lower(),set())
        if duenyos and o.lower() not in duenyos: desc.append((s,sorted(duenyos)))
    num1=len(nue); num2=num1-len(desc)
    r1=100*num1/den; r2=100*num2/den
    res[p]={"den":den,"num":num1,"rend":round(r1,1),"desc":len(desc),"num2":num2,
            "rend2":round(r2,1),"caida_pp":round(r1-r2,1),"descontados":desc}
    print(f"{p:<8}{den:>5}{num1:>6}{r1:>7.1f}%   {len(desc):>22}{num2:>6}{r2:>7.1f}%{r1-r2:>9.1f}")
print()
baja5=[p for p in res if res[p]["caida_pp"]>=5.0]
print("pasadas que BAJAN >= 5 puntos:",sorted(baja5),"=>",len(baja5),"de 3")
print("VEREDICTO 190-P3:", "ACIERTO" if len(baja5)>=2 else "REFUTADA")
print("\n-- descontados, con el duenyo del homonimo en censo (auditable a mano) --")
for p in ("187","188","189"):
    for s,d in res[p]["descontados"]: print(f"   p{p}  {s:<44} homonimo de censo en duenyos: {d}")
json.dump(res,open("compose/code/p190-nombre/nombre190.json","w"),indent=1,ensure_ascii=False)
