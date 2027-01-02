# pasada 190 -- 190-P2. CERO RED. Familias que esta KB PUBLICA en celda y que el
# VOCAB de 30 terminos de censo149.py NO PUEDE VER. Frontera de palabra (Patron 480).
# Se NORMALIZA a FAMILIA: OSL-3.0 y OSL son la misma familia, no dos.
import re,collections,json
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
# familia -> grafias que la nombran
FUERA={
 "OSL":["OSL-3.0","OSL"], "AFL":["AFL-3.0","AFL"], "EPL":["EPL-2.0","EPL-1.0","EPL"],
 "CDDL":["CDDL-1.0","CDDL"], "Zlib":["Zlib","zlib"], "Artistic":["Artistic-2.0","Artistic"],
 "WTFPL":["WTFPL"], "OpenLDAP":["OpenLDAP"], "Ms-PL":["Ms-PL","MS-PL"], "BSL-1.1":["BSL-1.1","BUSL-1.1","BUSL"],
 "CC-BY-SA":["CC-BY-SA","CC-BY-SA-4.0"], "CC-BY-NC":["CC-BY-NC"], "NOASSERTION":["NOASSERTION"],
 "OFL":["OFL-1.1","OFL"], "Boost":["BSL-1.0","Boost Software License"], "NCSA":["NCSA"],
 "CeCILL":["CeCILL"], "Sleepycat":["Sleepycat"], "Unicode":["Unicode-DFS-2016"], "UPL":["UPL-1.0","UPL"],
 "0BSD":["0BSD"], "BSD-4-Clause":["BSD-4-Clause"], "APSL":["APSL-2.0","APSL"], "QPL":["QPL-1.0"],
 "PostgreSQL":["PostgreSQL License"], "Camunda":["Camunda License 1.0"],
 "Enterprise-Module":["Enterprise Module License"], "Commons-Clause":["Commons Clause"],
}
def wb(v): return r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])"
fam=collections.Counter(); ejemplo={}; celdas_tot=0
for f in FILES:
    for ln,line in enumerate(open(f,encoding="utf-8",errors="replace"),1):
        if not line.startswith("|"): continue
        for c in [x.strip() for x in line.strip().strip("|").split("|")]:
            if not c: continue
            celdas_tot+=1
            for familia,grafias in FUERA.items():
                for g in grafias:
                    if re.search(wb(g),c):
                        fam[familia]+=1
                        ejemplo.setdefault(familia,(f,ln,c[:110]))
                        break
print(json.dumps({"celdas_inspeccionadas":celdas_tot,
                  "familias_FUERA_de_VOCAB_con>=1_celda":len(fam)},indent=1))
print("\n-- reparto por familia --")
for k,v in fam.most_common():
    f,ln,c=ejemplo[k]; print(f"  {k:<20} {v:>5} celdas   p.ej. {f}:{ln}  «{c}»")
