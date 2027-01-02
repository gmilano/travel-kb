# pasada 190 -- 190-G1: cuanto DUPLICA el censo por homonimia (renombrados y forks).
# CERO RED. El censo es el artefacto fijo de la p171.
import collections,json
censo=[l.strip().lower() for l in open("compose/code/p171-descubre/censo_total.txt") if l.strip()]
por_nombre=collections.defaultdict(list)
for s in censo:
    if "/" in s:
        o,n=s.split("/",1); por_nombre[n].append(o)
grupos={n:o for n,o in por_nombre.items() if len(o)>1}
exceso=sum(len(o)-1 for o in grupos.values())
print(json.dumps({
 "slugs_en_censo":len(censo),
 "nombres_distintos":len(por_nombre),
 "nombres_con>=2_duenyos":len(grupos),
 "entradas_en_exceso_si_cada_grupo_fuera_1_repo":exceso,
 "pct_del_censo":round(100*exceso/len(censo),1),
},indent=1))
print("\n-- los 12 grupos mas grandes --")
for n,o in sorted(grupos.items(),key=lambda x:-len(x[1]))[:12]:
    print(f"  {n:<34} {len(o)} duenyos: {', '.join(sorted(o)[:6])}{' ...' if len(o)>6 else ''}")
