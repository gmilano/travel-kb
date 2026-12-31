# -*- coding: utf-8 -*-
"""150-P3: los 31 slugs con MAS DE UNA familia registrada, ¿son contradicciones de la KB
o son LAS CORRECCIONES DE LA KB cosechadas como si fueran sus errores? (149-D2). CERO RED."""
import re, collections, sys
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
pairs=collections.defaultdict(set); lineas=collections.defaultdict(list)
for f in FILES:
    for n,line in enumerate(open(f,encoding="utf-8",errors="replace"),1):
        if not line.startswith("|") or "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git")
        for c in cells[1:3]:
            for v in VOCAB:
                if re.search(r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])",c):
                    pairs[slug].add(v); lineas[slug].append((f,line.rstrip())); break
            else: continue
            break
multi=sorted(s for s in pairs if len(pairs[s])>1)
print("slugs con familia:",len(pairs)," con MAS DE UNA:",len(multi))
print()
# Marcas de correccion que la propia KB escribe
# 150-D5: CUARTO defecto de MODO DE COINCIDENCIA de esta pasada, y en el CUARTO instrumento.
# La KB se autocorrige en castellano con frases que este vocabulario no tenia:
# «mi lector dijo», «mi detector dijo», «se equivoco», «NO AGPL», «UNA:», «dos licencias».
# Tambien marca las filas de AUDITORIA (tablas de dos columnas: bytes vs GitHub), que no son
# contradicciones sino el metodo de esta KB para ensenar que el campo de la API se equivoca.
MARCA=re.compile(r"❌|✅|⚠️|corrig|corregid|\bera\b|\bantes\b|rectific|retira|NOASSERTION|"
                 r"no es\b|en realidad|mal publicad|mi lector|mi detector|se equivoc|"
                 r"\bno AGPL\b|\bno GPL\b|dos licencias|«Proprietary»|SIN CONCESI", re.I)
clas=collections.Counter(); detalle=[]
for s in multi:
    ls=lineas[s]
    con_marca=[l for l in ls if MARCA.search(l[1])]
    if con_marca:
        k="PAR CORRECCION-CORREGIDO"
        ev=con_marca[0][0]+" :: "+ (MARCA.search(con_marca[0][1]).group(0))
    else:
        k="SIN MARCA (contradiccion candidata)"; ev="-"
    clas[k]+=1
    detalle.append((s,"/".join(sorted(pairs[s])),k,ev,len(ls)))
print("%-46s %-26s %-34s %s"%("SLUG","familias registradas","clase","marca citada"))
for d in sorted(detalle,key=lambda x:x[2]):
    print("%-46s %-26s %-34s %s"%(d[0],d[1][:26],d[2],d[3][:48]))
print()
for k,v in clas.most_common(): print("%-36s %d"%(k,v))
