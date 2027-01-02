# pasada 190 -- AUDITORIA A MANO de los 17 (182-D2 oro a mano, 184-D3 auditar el extremo).
# Imprime la CELDA ENTERA y el CONTEXTO EXACTO de 40 chars que disparo la negacion.
import re,sys
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
NEG=re.compile(r"(?:\bno\b|\bni\b|\bnot\b|\bsin\b|\btampoco\b|\bninguna?\b|\bnunca\b|≠|\bdistinta?\s+de\b|"
               r"\ben\s+vez\s+de\b|\ben\s+lugar\s+de\b|\bfrente\s+a\b|\bcontra\b|\bpero\s+no\b)",re.I)
def wb(v): return r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])"
want=set(open("compose/code/p190-negacion/negadas190.tsv").read().split("\n")[1:])
slugs=set(l.split("\t")[0] for l in want if l.strip())
for f in FILES:
    for ln,line in enumerate(open(f,encoding="utf-8",errors="replace"),1):
        if not line.startswith("|") or "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git")
        if slug not in slugs: continue
        for c in cells[1:3]:
            hit=None
            for v in VOCAB:
                if re.search(wb(v),c): hit=v; break
            if not hit: continue
            occ=list(re.finditer(wb(hit),c))
            allneg=all(NEG.search(c[max(0,o.start()-40):o.start()]) for o in occ)
            if allneg:
                print(f"\n=== {slug}  [{f}:{ln}]  cosechada={hit} ===")
                print("  CELDA:",c[:300].replace("\n"," "))
                for o in occ:
                    pre=c[max(0,o.start()-40):o.start()]
                    g=NEG.search(pre)
                    print(f"   disparo: ...{pre}<<{hit}>>  | negador='{g.group(0) if g else None}'")
            break
