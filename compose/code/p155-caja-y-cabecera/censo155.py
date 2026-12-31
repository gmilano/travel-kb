# 155-P1 -- CERO RED. Censo de poblacion por FICHERO y por CATALOGO, con el PLEGADO POR CAJA
# como paso explicito y separado, para poder contar ANTES y DESPUES en la misma corrida.
import re, sys, json
DELIV = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
pat = re.compile(r'https://github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
BAD = {"apps","sponsors","features","topics","orgs","about","settings","marketplace"}
# 154-D3: OWNER/REPO y owner/repo como PLANTILLA no son slugs.
PLANTILLA = {"owner/repo", "user/repo", "org/repo", "owner/name", "usuario/repo"}
def slugs_of(line):
    out=set()
    for m in pat.finditer(line):
        o,r=m.group(1),m.group(2).rstrip(".,);:")
        if o.lower() in BAD: continue
        if r.endswith(".git"): r=r[:-4]
        s=f"{o}/{r}"
        if s.lower() in PLANTILLA: continue
        out.add(s)
    return out
def censo(fichero):
    s=set()
    for line in open(fichero,encoding="utf-8"):
        s |= slugs_of(line)
    return s
por_fichero = {f: censo(f) for f in DELIV}
catalogo = set().union(*por_fichero.values())
fund = por_fichero["repos/foundations.md"]
print("CENSO SIN PLEGAR (tal cual esta publicado)")
print("  repos/foundations.md : %d slugs" % len(fund))
print("  catalogo (8 ficheros): %d slugs" % len(catalogo))
# --- el plegado por CAJA ---
def plegado(conj):
    g={}
    for s in conj: g.setdefault(s.lower(), set()).add(s)
    return g
gf, gc = plegado(fund), plegado(catalogo)
dupf = {k:v for k,v in gf.items() if len(v)>1}
dupc = {k:v for k,v in gc.items() if len(v)>1}
print("\nPAREJAS DE CAJA (tolower | uniq -d)")
print("  en repos/foundations.md: %d" % len(dupf))
for k,v in sorted(dupf.items()): print("     %s  ->  %s" % (k, " / ".join(sorted(v))))
print("  en el catalogo entero  : %d" % len(dupc))
for k,v in sorted(dupc.items()): print("     %s  ->  %s" % (k, " / ".join(sorted(v))))
print("\nCENSO PLEGADO POR CAJA")
print("  repos/foundations.md : %d slugs  (baja %d)" % (len(gf), len(fund)-len(gf)))
print("  catalogo (8 ficheros): %d slugs  (baja %d)" % (len(gc), len(catalogo)-len(gc)))
json.dump({"dup_fund": {k:sorted(v) for k,v in dupf.items()},
           "dup_cat":  {k:sorted(v) for k,v in dupc.items()}},
          open(sys.argv[1] if len(sys.argv)>1 else "/dev/null","w"), indent=1, ensure_ascii=False)
