# -*- coding: utf-8 -*-
"""151-P3 (segunda version): el PAPEL es una propiedad de la TABLA, no de la FILA.
Por que: el censo contaba como DATO las filas de las TABLAS DE AUDITORIA que esta misma KB
publica (`| slug | celda A | celda B | lo que de verdad pasa |`, `| slug | familias en celda |`).
Esas celdas NO afirman una licencia: ENUMERAN las que la KB tiene registradas en otro sitio.
Una fila de esas es indistinguible de un dato MIRANDOLA SOLA -- y por eso un clasificador
por fila no puede acertar. Se clasifica la CABECERA y la fila HEREDA el papel. CERO RED."""
import re, collections, subprocess
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]

# Cabeceras que declaran una tabla de AUDITORIA / INVENTARIO sobre las propias celdas de la KB.
CAB_AUDIT = re.compile(r"celda\s*[AB]\b|celda vieja|celda nueva|familias? (?:en celda|registradas?)|"
                       r"qu[eé] dec[ií]a|qu[eé] dice hoy|lo que de verdad pasa|evidencia|"
                       r"estado 2026|registrado como|licencia (?:le[ií]da|vieja)|"
                       r"\(v2\)|\(v3\)|qui[eé]n lo arregl|antes\b.*despu[eé]s|"
                       r"celda\b.*\bcelda\b", re.I)
CAB_DATO  = re.compile(r"licencia|license|repo\b|agente|plataforma|por qu[eé] (?:importa|entra)|"
                       r"stars?|★|[uú]ltimo push|stack|caso de uso|base para ai", re.I)
ACUSA  = re.compile(r"NOASSERTION|GitHub reporta|la API (?:dice|reporta|afirma)|badge|"
                    r"campo `?license`?|API de GitHub", re.I)
CORRIGE= re.compile(r"\bera\b|\bantes\b|corrig|corregid|rectific|retira|mal publicad|mi lector|"
                    r"mi detector|se equivoc|\bno es\b|en realidad|❌|⚠️|v2 cosech", re.I)
AMBITO = re.compile(r"dos licencias|core \+|el core|m[oó]dulos? son|code only|\(code only\)|"
                    r"[aá]mbito|s[oó]lo el c[oó]digo", re.I)

pairs=collections.defaultdict(set); papeles=collections.Counter()
lineas=collections.defaultdict(list)
for f in FILES:
    cab=""; papel_tabla="DATO"
    prev=""
    for n,line in enumerate(open(f,encoding="utf-8",errors="replace"),1):
        if re.match(r"^\|[\s:|-]+\|\s*$", line):          # separador => prev era la CABECERA
            cab=prev
            papel_tabla = "AUDITORIA" if CAB_AUDIT.search(cab) else "DATO"
            prev=line; continue
        if not line.startswith("|"):
            if line.strip(): papel_tabla="DATO"; cab=""     # fuera de tabla
            prev=line; continue
        prev=line
        if "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git").lower()   # 151-D5: slug SIN distinguir caja
        fam=None
        for c in cells[1:3]:
            for v in VOCAB:
                if re.search(r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])",c):
                    fam=v; break
            if fam: break
        if not fam: continue
        if papel_tabla=="AUDITORIA":        p="AUDITORIA"
        elif ACUSA.search(line):            p="ACUSACION"
        elif CORRIGE.search(line):          p="CORRECCION"
        elif AMBITO.search(line):           p="AMBITO"
        else:                               p="DATO"
        papeles[p]+=1
        lineas[slug].append((f,n,p,fam))
        if p=="DATO": pairs[slug].add(fam)

commit=subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()
multi=sorted(s for s in pairs if len(pairs[s])>1)
print("COMMIT DE MEDICION: %s" % commit)
print("papeles: %s" % dict(papeles))
print("slugs con celda DATO: %d" % len(pairs))
print("slugs MULTI-FAMILIA contando SOLO DATO: %d" % len(multi))
print()
for s in multi:
    print("  🔴 %-44s %s" % (s, "/".join(sorted(pairs[s]))))
    for f,n,p,fam in lineas[s]:
        if p=="DATO": print("        %s:%d  %s" % (f,n,fam))
