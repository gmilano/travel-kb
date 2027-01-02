import re,sys,collections,os,subprocess
ROOT=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
pairs=collections.defaultdict(set)
rows=0
for f in FILES:
    for line in open(os.path.join(ROOT,f),encoding="utf-8",errors="replace"):
        if not line.startswith("|"): continue
        if "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git")
        rows+=1
        # family cell = first following cell that names a vocabulary family with word boundary
        for c in cells[1:3]:
            for v in VOCAB:
                if re.search(r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])",c):
                    pairs[slug].add(v); break
            else: continue
            break
assert rows>500, f"CONTROL POSITIVO FALLA: {rows} filas"
print("rows_with_slug_and_cells",rows)
print("slugs_with_family_cell",len(pairs))
print("slugs_with_MULTIPLE_recorded_families",sum(1 for s in pairs if len(pairs[s])>1))
c=collections.Counter(v for s in pairs for v in pairs[s])
print("family distribution:",c.most_common(14))
with open("pares191_base.tsv","w") as o:
    for s in sorted(pairs): o.write(s+"\t"+";".join(sorted(pairs[s]))+"\n")
