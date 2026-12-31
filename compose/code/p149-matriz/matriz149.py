import re,collections
RANK={ "CC0":0,"Unlicense":0,
 "MIT":1,"ISC":1,"BSD":1,"BSD-3-Clause":1,"BSD-2-Clause":1,"Apache":1,"Apache-2.0":1,"Apache 2.0":1,
 "MPL":2,"MPL-2.0":2,"EUPL":2,"CC-BY":2,"CC-BY-4.0":2,"CC-BY-3.0":2,
 "LGPL":3,"LGPL-3.0":3,"LGPL-2.1":3,
 "GPL":4,"GPL-3.0":4,"GPL-2.0":4,
 "AGPL":5,"AGPL-3.0":5,"SSPL":5,
 "PolyForm":6,"BSL":6,"Elastic":6,
 "Proprietary":7,"Propietaria":7}
def rank_read(s):
    s=s.replace(" (abrev)","").strip()
    m={"MIT License":"MIT","Apache License":"Apache","The Unlicense":"Unlicense","ISC License":"ISC",
       "Mozilla Public License":"MPL","Creative Commons":"CC-BY","Open Database License":"ODbL",
       "European Union Public Licence":"EUPL","Business Source License":"BSL","Elastic License":"Elastic",
       "PolyForm Noncommercial":"PolyForm","PolyForm":"PolyForm","Server Side Public License":"SSPL",
       "Sustainable Use License":"BSL","BSD 3-Clause":"BSD-3-Clause","BSD 2-Clause":"BSD-2-Clause",
       "Open Software License":"MPL","Academic Free License":"MIT"}
    s=m.get(s,s)
    if s in ("SIN-CONCESION (reservados)",): return 7,"SIN-CONCESION"
    if s in ("NINGUNA","SIN_FAMILIA"): return None,s
    base=re.split(r"-",s)[0] if s not in RANK else s
    return RANK.get(s,RANK.get(base)),s
rec={}
for l in open("pares149.tsv"):
    s,f=l.rstrip("\n").split("\t"); rec[s]=f.split(";")
perm=[];restr=[];agree=[];resid=[];unrank=[]
for l in open("familias149.tsv"):
    slug,br,sp,size,read=l.rstrip("\n").split("\t")
    rr,norm=rank_read(read)
    if rr is None: resid.append((slug,read,sp,size)); continue
    rs=[RANK[f] for f in rec.get(slug,[]) if f in RANK]
    if not rs: unrank.append((slug,rec.get(slug))); continue
    best=min(rs,key=lambda x:abs(x-rr))
    if best==rr: agree.append(slug)
    elif best<rr: perm.append((slug,rec[slug],norm,rr,best,sp,size))
    else: restr.append((slug,rec[slug],norm,rr,best,sp,size))
print("=== MATRIZ 149-P1 (N=271) ===")
print("concuerdan           :",len(agree))
print("MAS PERMISIVO que bytes:",len(perm))
print("MAS RESTRICTIVO       :",len(restr))
print("residuo (sin familia legible):",len(resid))
print("sin rango registrado  :",len(unrank))
print()
print("--- columna PERMISIVA (la peligrosa) ---")
for r in sorted(perm,key=lambda x:-(x[3]-x[4])): print(f"  {r[0]:52s} KB={'/'.join(r[1]):14s} bytes={r[2]:22s} rango {r[4]}->{r[3]}  ({r[5]}, {r[6]} B)")
print()
print("--- columna RESTRICTIVA ---")
for r in sorted(restr,key=lambda x:-(x[4]-x[3])): print(f"  {r[0]:52s} KB={'/'.join(r[1]):14s} bytes={r[2]:22s} rango {r[4]}->{r[3]}  ({r[5]}, {r[6]} B)")
print()
print("--- residuo por clase ---")
c=collections.Counter(r[1] for r in resid); print(dict(c))
for r in resid:
    if r[1]=="SIN-CONCESION (reservados)": print("   RESERVADOS:",r[0])
with open("residuo149.tsv","w") as o:
    for r in resid: o.write("\t".join(map(str,r))+"\n")
