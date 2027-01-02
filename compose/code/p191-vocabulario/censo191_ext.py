# pasada 191 -- 191-P1. CERO RED. EDICION de censo149.py (187-D1: se EDITA el
# instrumento, no se reescribe el recorrido). Unico cambio: el VOCAB se extiende
# con las 29 familias que vocab190.py documenta FUERA de el, y se NORMALIZA A
# FAMILIA (OSL-3.0 y OSL son la misma familia, no dos) -- Patron 480: frontera
# de palabra en toda sonda por prosa.
import re,sys,collections,os,subprocess,json
ROOT=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# --- VOCAB BASE: los 30 terminos de censo149.py, normalizados a familia ---
BASE={
 "AGPL":["AGPL-3.0","AGPL"], "LGPL":["LGPL-3.0","LGPL-2.1","LGPL"], "GPL":["GPL-3.0","GPL-2.0","GPL"],
 "Apache":["Apache-2.0","Apache 2.0"], "MIT":["MIT"],
 "BSD":["BSD-3-Clause","BSD-2-Clause","BSD"], "MPL":["MPL-2.0","MPL"],
 "CC0":["CC0"], "CC-BY":["CC-BY-4.0","CC-BY-3.0","CC-BY"], "ODbL":["ODbL"],
 "EUPL":["EUPL"], "Unlicense":["Unlicense"], "ISC":["ISC"], "BSL":["BSL"],
 "Elastic":["Elastic"], "PolyForm":["PolyForm"], "SSPL":["SSPL"],
 "Proprietary":["Proprietary","Propietaria"],
}
# --- LAS 29 FAMILIAS FUERA DEL VOCAB, de vocab190.py, verbatim ---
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
# Clasificacion PERMISIVA / RECIPROCA / NO-LIBRE / INDETERMINADA, para la segunda
# pierna de la cota. Se declara aqui y no se infiere de la prosa.
PERMISIVA={"MIT","Apache","BSD","ISC","CC0","Unlicense","Zlib","Ms-PL","NCSA","Boost",
           "0BSD","BSD-4-Clause","UPL","PostgreSQL","Unicode","AFL","Artistic","WTFPL","OpenLDAP","Sleepycat"}
RECIPROCA={"AGPL","LGPL","GPL","MPL","EUPL","OSL","EPL","CDDL","CeCILL","APSL","QPL","OFL","CC-BY-SA"}
NOLIBRE={"Proprietary","SSPL","Elastic","PolyForm","BSL","BSL-1.1","Commons-Clause",
         "Enterprise-Module","Camunda","CC-BY-NC"}
def wb(v): return r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])"
def cosecha(TAB):
    pares=collections.defaultdict(set); filas=0
    for f in FILES:
        for line in open(os.path.join(ROOT,f),encoding="utf-8",errors="replace"):
            if not line.startswith("|"): continue
            if "github.com/" not in line: continue
            cells=[c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells)<2: continue
            m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
            if not m: continue
            slug=m.group(1).rstrip(".").removesuffix(".git"); filas+=1
            # MISMO recorrido que censo149.py: celdas 1..2, primera que nombre familia
            for c in cells[1:3]:
                hit=None
                for fam,grafias in TAB.items():
                    for g in grafias:
                        if re.search(wb(g),c): hit=fam; break
                    if hit: break
                if hit: pares[slug].add(hit); break
    return pares,filas
base,filas_b=cosecha(BASE)
EXT=dict(BASE); EXT.update(FUERA)
ext,filas_e=cosecha(EXT)
assert filas_b>500 and filas_b==filas_e, f"CONTROL POSITIVO FALLA: {filas_b} vs {filas_e}"
todos=sorted(set(base)|set(ext))
cambian=[s for s in todos if base.get(s,set())!=ext.get(s,set())]
# segunda pierna: de conjunto ENTERAMENTE PERMISIVO a uno que CONTIENE una RECIPROCA
giro=[]
for s in cambian:
    b,e=base.get(s,set()),ext.get(s,set())
    if b and b<=PERMISIVA and (e & RECIPROCA): giro.append((s,sorted(b),sorted(e)))
print(json.dumps({
 "commit":subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()[:12],
 "filas_recorridas":filas_b,
 "slugs_con_familia_BASE":len(base),
 "slugs_con_familia_EXT":len(ext),
 "slugs_que_CAMBIAN_de_conjunto":len(cambian),
 "slugs_PERMISIVO_a_RECIPROCO":len(giro),
},indent=1,ensure_ascii=False))
print("\n-- reparto de las familias NUEVAS que entran --")
nuevas=collections.Counter(f for s in ext for f in ext[s] if f in FUERA)
for k,v in nuevas.most_common(): print(f"  {k:<20} {v:>4} slugs")
print("\n-- los giros PERMISIVO -> RECIPROCO (segunda pierna de la cota) --")
for s,b,e in giro: print(f"  {s:<52} {','.join(b):<18} -> {','.join(e)}")
with open(os.path.join(ROOT,"compose/code/p191-vocabulario/cambian191.tsv"),"w") as o:
    o.write("slug\tbase\text\n")
    for s in cambian:
        o.write(f"{s}\t{','.join(sorted(base.get(s,set()))) or '-'}\t{','.join(sorted(ext.get(s,set()))) or '-'}\n")
