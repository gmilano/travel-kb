# pasada 191 -- denominador de 191-P4, CORREGIDO por 188-D5 (pertenencia con -i).
# Un "grupo de homonimos" con los mismos slugs salvo MAYUSCULAS no es un homonimo:
# es el MISMO repositorio escrito dos veces. Se separan las dos clases.
import collections,json
grupos=collections.defaultdict(set)
for l in open("pob191_slugs.tsv"):
    s=l.split("\t")[0]
    grupos[s.split("/",1)[1].lower()].add(s)
grupos={k:sorted(v) for k,v in grupos.items() if len(v)>1}
caso={}; homo={}
for k,v in grupos.items():
    if len({x.lower() for x in v})==1: caso[k]=v          # mismo slug, distinta caja
    else: homo[k]=v                                        # owners realmente distintos
# dentro de homo, puede haber ADEMAS variantes de caja: se normaliza a owners distintos
homo_norm={k:sorted({x.lower() for x in v}) for k,v in homo.items()}
print(json.dumps({
 "grupos_por_nombre_crudos":len(grupos),
 "grupos_que_son_SOLO_VARIANTE_DE_CAJA":len(caso),
 "grupos_de_OWNERS_DISTINTOS":len(homo),
 "slugs_en_grupos_de_owners_distintos":sum(len(v) for v in homo_norm.values()),
 "peticiones_ls_remote_si_se_barren_todos":sum(len(v) for v in homo_norm.values()),
},indent=1,ensure_ascii=False))
with open("homo191_caja.tsv","w") as o:
    for k,v in sorted(caso.items()): o.write(f"{k}\t{';'.join(v)}\n")
with open("homo191_owners.tsv","w") as o:
    for k,v in sorted(homo_norm.items()): o.write(f"{k}\t{';'.join(v)}\n")
