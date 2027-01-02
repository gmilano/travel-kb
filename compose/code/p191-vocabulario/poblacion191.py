# pasada 191 -- POBLACIONES medidas ANTES de sellar (Patron 443). CERO RED.
# Todo recuento sobre el propio repositorio se publica CON EL COMMIT (Patron 474).
import re,collections,json,subprocess,os
ROOT=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
commit=subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()[:12]
filas=0; slugs=collections.Counter(); celdas=0; lineas=0
for f in FILES:
    for line in open(os.path.join(ROOT,f),encoding="utf-8",errors="replace"):
        lineas+=1
        if not line.startswith("|"): continue
        filas+=1
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        celdas+=len(cells)
        for m in re.finditer(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",line):
            slugs[m.group(1).rstrip(".").removesuffix(".git")]+=1
# homonimos: mismo nombre de repo, distinto owner
porname=collections.defaultdict(set)
for s in slugs:
    porname[s.split("/",1)[1].lower()].add(s)
grupos={k:sorted(v) for k,v in porname.items() if len(v)>1}
assert lineas>50000, f"CONTROL POSITIVO FALLA: solo {lineas} lineas leidas"
print(json.dumps({
 "commit":commit,
 "lineas_totales":lineas,
 "filas_de_tabla":filas,
 "celdas":celdas,
 "slugs_distintos":len(slugs),
 "menciones_de_slug":sum(slugs.values()),
 "grupos_de_homonimos":len(grupos),
 "slugs_en_grupos_de_homonimos":sum(len(v) for v in grupos.values()),
},indent=1,ensure_ascii=False))
with open("pob191_slugs.tsv","w") as o:
    for s,n in slugs.most_common(): o.write(f"{s}\t{n}\n")
with open("pob191_homonimos.tsv","w") as o:
    for k,v in sorted(grupos.items()): o.write(f"{k}\t{';'.join(v)}\n")
