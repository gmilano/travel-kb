# pasada 190 -- POBLACION (se mide ANTES de sellar, Patron 443). NO clasifica: solo cuenta.
import re,collections
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
pairs=collections.defaultdict(set); rows=0; cells_con_familia=0
for f in FILES:
    for line in open(f,encoding="utf-8",errors="replace"):
        if not line.startswith("|") or "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git"); rows+=1
        for c in cells[1:3]:
            for v in VOCAB:
                if re.search(r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])",c):
                    pairs[slug].add(v); cells_con_familia+=1; break
            else: continue
            break
print("POBLACION pasada 190 (misma regla que censo149.py, ficheros de HOY)")
print("  filas_con_slug_y_celdas      ",rows)
print("  slugs_con_celda_de_familia   ",len(pairs))
print("  celdas_que_aportaron_familia ",cells_con_familia)
print("  slugs_con_MULTIPLES_familias ",sum(1 for s in pairs if len(pairs[s])>1))
