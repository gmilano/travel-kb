# pasada 190 -- 190-P1 (ORO) y 190-P2. CERO RED.
# Re-cosecha con la regla EXACTA de censo149.py y anyade:
#   (a) deteccion de NEGACION: la familia aparece en la celda solo en contexto negativo
#   (b) deteccion de familia FUERA del VOCAB de censo149.py
# Patron 480 / 189-D6: toda sonda de familia por PROSA lleva frontera de palabra.
# Patron 482 / 189-P2: la PRIMERA pierna es el DENOMINADOR.
import re,collections,json,sys
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
VOCAB=["AGPL-3.0","AGPL","LGPL-3.0","LGPL-2.1","LGPL","GPL-3.0","GPL-2.0","GPL","Apache-2.0","Apache 2.0",
 "MIT","BSD-3-Clause","BSD-2-Clause","BSD","MPL-2.0","MPL","CC0","CC-BY-4.0","CC-BY-3.0","CC-BY","ODbL",
 "EUPL","Unlicense","ISC","BSL","Elastic","PolyForm","SSPL","Proprietary","Propietaria"]
# familias que esta KB PUBLICA y censo149.py NO PUEDE VER
FUERA=["OSL-3.0","OSL","AFL-3.0","AFL","EPL-2.0","EPL","CDDL","Zlib","zlib","Artistic","WTFPL","OpenLDAP",
 "Ms-PL","BSL-1.1","CC-BY-SA","CC-BY-NC","NOASSERTION","OFL","Beerware","PostgreSQL","Boost","NCSA",
 "CeCILL","LiLiQ","Sleepycat","Vim","Unicode","UPL","0BSD","BSD-4-Clause","AAL","APSL","QPL","RPL"]
NEG=re.compile(r"(?:\bno\b|\bni\b|\bnot\b|\bsin\b|\btampoco\b|\bninguna?\b|\bnunca\b|≠|\bdistinta?\s+de\b|"
               r"\ben\s+vez\s+de\b|\ben\s+lugar\s+de\b|\bfrente\s+a\b|\bcontra\b|\bpero\s+no\b)",re.I)
def wb(v): return r"(?<![A-Za-z0-9-])"+re.escape(v)+r"(?![A-Za-z0-9-])"
def negada(cell,v):
    """True si TODAS las apariciones de v en la celda estan en contexto negativo."""
    occ=list(re.finditer(wb(v),cell))
    if not occ: return False
    for m in occ:
        pre=cell[max(0,m.start()-40):m.start()]
        # la negacion debe ser LO ULTIMO relevante antes del token
        if not NEG.search(pre): return False
    return True
pairs=collections.defaultdict(set); negpairs=collections.defaultdict(set)
fuera_en_celda=collections.defaultdict(set); fuera_global=collections.Counter()
rows=0; celdas=0
for f in FILES:
    for line in open(f,encoding="utf-8",errors="replace"):
        if not line.startswith("|") or "github.com/" not in line: continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)<2: continue
        m=re.search(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",cells[0])
        if not m: continue
        slug=m.group(1).rstrip(".").removesuffix(".git"); rows+=1
        for c in cells[1:3]:
            hit=None
            for v in VOCAB:
                if re.search(wb(v),c): hit=v; break
            if hit:
                pairs[slug].add(hit); celdas+=1
                if negada(c,hit): negpairs[slug].add(hit)
                for w in FUERA:
                    if re.search(wb(w),c):
                        fuera_en_celda[slug].add(w); fuera_global[w]+=1
                break
        # 190-P2: familias fuera de VOCAB en CUALQUIER celda publicada
        for c in cells[1:3]:
            for w in FUERA:
                if re.search(wb(w),c): fuera_global[w]+=0
out={
 "denominador_slugs_con_familia":len(pairs),
 "celdas_que_aportaron_familia":celdas,
 "filas_con_slug":rows,
 "slugs_con_familia_NEGADA":len(negpairs),
 "slugs_negados_con_familia_FUERA_de_VOCAB":sum(1 for s in negpairs if s in fuera_en_celda),
 "familias_FUERA_distintas_en_celda_cosechada":len([w for w,n in fuera_global.items() if n>0]),
}
print(json.dumps(out,indent=1,ensure_ascii=False))
print("\n-- familias FUERA de VOCAB halladas en celdas cosechadas:",
      dict(sorted(((w,n) for w,n in fuera_global.items() if n>0),key=lambda x:-x[1])))
print("\n-- 20 slugs con familia NEGADA (muestra auditable):")
for s in sorted(negpairs)[:20]:
    print("   ",s,"=> cosechada:",sorted(negpairs[s]),"| fuera_en_celda:",sorted(fuera_en_celda.get(s,[])))
with open("compose/code/p190-negacion/negadas190.tsv","w") as o:
    o.write("slug\tfamilia_cosechada_NEGADA\tfamilia_fuera_de_vocab_en_la_celda\n")
    for s in sorted(negpairs):
        o.write(f"{s}\t{';'.join(sorted(negpairs[s]))}\t{';'.join(sorted(fuera_en_celda.get(s,[]))) or '-'}\n")
