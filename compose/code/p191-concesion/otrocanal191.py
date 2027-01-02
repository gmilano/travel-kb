# pasada 191 -- 191-P2. CERO RED. De los 226 slugs publicados como SIN CONCESION,
# cuantos tienen una DECLARACION nombrada en OTRO canal (README, package.json,
# insignia/badge, o la API) YA REGISTRADA en sus propias celdas publicadas.
# Patron 480: frontera de palabra. 185-D1: se comprueba que la celda signifique
# lo mismo -- aqui la celda es la FILA ENTERA del slug, no una columna fija.
import re,os,subprocess,collections,json
ROOT=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
FILES=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
       "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
pob=[l.strip() for l in open(os.path.join(ROOT,"compose/code/p191-concesion/poblacion191.txt")) if l.strip()]
# Canales de declaracion, nombrados EXPLICITAMENTE en la prosa de la celda.
CANALES={
 "README":     [r"README"],
 "package.json":[r"package\.json", r"\bpackage-lock", r"\bpyproject\.toml", r"\bsetup\.py", r"\bcomposer\.json", r"\bCargo\.toml", r"\bpom\.xml", r"\bgo\.mod"],
 "insignia":   [r"insignia", r"\bbadge\b", r"shields\.io"],
 "API":        [r"spdx_id", r"NOASSERTION", r"\bla API\b", r"search/repositories"],
}
# Texto que indica que SI hay una declaracion en ese canal (no solo que se menciono)
DECLARA=[r"\bMIT\b",r"Apache",r"\bGPL",r"\bAGPL",r"\bLGPL",r"\bBSD\b",r"\bISC\b",r"\bMPL",
         r"Propietari",r"Proprietary",r"\bCC0\b",r"CC-BY",r"Unlicense",r"\bOSL",r"\bAFL",
         r"\bEPL",r"\bUPL",r"\bBSL",r"PolyForm",r"\bSSPL\b",r"Elastic",r"NOASSERTION"]
filas=collections.defaultdict(list)
for f in FILES:
    for ln,line in enumerate(open(os.path.join(ROOT,f),encoding="utf-8",errors="replace"),1):
        if not line.startswith("|") or "github.com/" not in line: continue
        for m in re.finditer(r"github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)",line):
            filas[m.group(1).rstrip(".").removesuffix(".git").lower()].append((f,ln,line.rstrip()))
assert len(filas)>1000, f"CONTROL POSITIVO FALLA: {len(filas)} slugs indexados"
hit={}; porcanal=collections.Counter()
for s in pob:
    for f,ln,line in filas.get(s.lower(),[]):
        for canal,pats in CANALES.items():
            if any(re.search(p,line,re.I) for p in pats) and any(re.search(d,line) for d in DECLARA):
                hit.setdefault(s,(canal,f,ln,line[:150])); porcanal[canal]+=1; break
        if s in hit: break
print(json.dumps({
 "poblacion_SIN_CONCESION":len(pob),
 "slugs_indexados_por_fila":len(filas),
 "con_DECLARACION_en_otro_canal":len(hit),
 "porcentaje":round(100*len(hit)/len(pob),1),
},indent=1,ensure_ascii=False))
print("\n-- por canal --")
for k,v in porcanal.most_common(): print(f"  {k:<14} {v}")
print("\n-- muestra de 12 --")
for s,(c,f,ln,t) in list(hit.items())[:12]: print(f"  [{c}] {s}\n      {f}:{ln}  {t[:120]}")
with open(os.path.join(ROOT,"compose/code/p191-concesion/otrocanal191.tsv"),"w") as o:
    o.write("slug\tcanal\tfichero\tlinea\n")
    for s,(c,f,ln,t) in hit.items(): o.write(f"{s}\t{c}\t{f}\t{ln}\n")
