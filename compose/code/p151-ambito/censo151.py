# -*- coding: utf-8 -*-
"""151-P3: el censo clasifica el PAPEL de la celda ANTES de contarla (Patron 334, 150-P3).
Tres papeles, porque los tres viven en TABLAS IDENTICAS y por eso el censo los sumaba:
  DATO       -- la KB afirma una licencia.
  CORRECCION -- la KB se corrige a si misma ("celda vieja | celda nueva", "era X, es Y").
  ACUSACION  -- la KB acusa a un TERCERO de equivocarse (tipicamente el campo `license` de
                la API de GitHub: "GitHub reporta NOASSERTION pero el fichero dice MIT").
Solo DATO cuenta. CERO RED. Toda cifra cita el commit (nominacion 6 de la 150, 150-G1)."""
import re, collections, subprocess, sys
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]

# ACUSACION: la KB nombra a un tercero que se equivoco. El tercero casi siempre es la API.
ACUSA = re.compile(r"NOASSERTION|GitHub reporta|la API (?:dice|reporta|afirma)|badge|"
                   r"campo `?license`?|tercero|API de GitHub|reporta `", re.I)
# CORRECCION: la KB se corrige a SI MISMA. Incluye las tablas «celda vieja | celda nueva».
CORRIGE = re.compile(r"celda (?:vieja|nueva)|\(v2\)|\(v3\)|\bera\b|\bantes\b|corrig|corregid|"
                     r"rectific|retira|mal publicad|mi lector|mi detector|se equivoc|"
                     r"\bno es\b|en realidad|❌|⚠️|version vieja|v2 cosech", re.I)
# AMBITO: la fila declara DOS concesiones con AMBITOS distintos. No es contradiccion: es
# un repositorio multi-licencia, y desde 151-P2 el lector sabe decirlo.
AMBITO = re.compile(r"dos licencias|core \+|el core|modulos? son|c[oó]digo only|code only|"
                    r"\(code only\)|ambito|scope|s[oó]lo el|solo el", re.I)

def papel(linea):
    if ACUSA.search(linea):   return "ACUSACION"
    if CORRIGE.search(linea): return "CORRECCION"
    if AMBITO.search(linea):  return "AMBITO"
    return "DATO"

pairs=collections.defaultdict(set); papeles=collections.Counter()
lineas=collections.defaultdict(list); rows=0
for f in FILES:
    for n,line in enumerate(open(f,encoding="utf-8",errors="replace"),1):
        if not line.startswith("|") or "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git"); rows+=1
        fam=None
        for c in cells[1:3]:
            for v in VOCAB:
                if re.search(r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])",c):
                    fam=v; break
            if fam: break
        if not fam: continue
        p=papel(line); papeles[p]+=1
        lineas[slug].append((f,n,p,fam))
        if p=="DATO": pairs[slug].add(fam)

commit=subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()
multi=sorted(s for s in pairs if len(pairs[s])>1)
print("COMMIT DE MEDICION: %s" % commit)
print("filas con slug y celda de familia: %d" % sum(papeles.values()))
print("papeles: %s" % dict(papeles))
print("slugs con celda DATO: %d" % len(pairs))
print("slugs MULTI-FAMILIA contando SOLO DATO: %d" % len(multi))
print()
if multi:
    print("SUPERVIVIENTES (hay que mirarlos a mano => REFUTADA):")
    for s in multi:
        print("  🔴 %-44s %s" % (s, "/".join(sorted(pairs[s]))))
        for f,n,p,fam in lineas[s]:
            if p=="DATO": print("        %s:%d  %s" % (f,n,fam))
