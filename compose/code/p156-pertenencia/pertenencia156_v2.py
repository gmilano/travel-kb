# 156-P1 v2 -- CERO RED. La regla sellada, con el ARREGLO que la medicion obligo:
# el slug se escribe en esta KB de DOS FORMAS y el censo heredado solo veia una.
#   (a) https://github.com/owner/repo      <- la unica que veian censo155.py y la v1
#   (b) `github.com/owner/repo`            <- SIN ESQUEMA, en celda de tabla, entre backticks
# Una fila con licencia, bytes, sha y ruta es una fila PUBLICADA, lleve esquema o no.
import re, json
from collections import Counter

DELIV = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# (?:https?://)? <- EL ARREGLO. \b evita casar "ghgithub.com".
pat_con = re.compile(r'https://github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
pat_tod = re.compile(r'(?:https?://)?\bgithub\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
BAD = {"apps","sponsors","features","topics","orgs","about","settings","marketplace"}
PLANTILLA = {"owner/repo","user/repo","org/repo","owner/name","usuario/repo",
             "x/y","X/Y","dueño/repo"}   # 156-D9: la plantilla la introdujo ESTA pasada
AUT = {}
for ln in open("compose/code/p155-caja-y-cabecera/caja155.tsv", encoding="utf-8"):
    c = ln.rstrip("\n").split("\t")
    if len(c) >= 2 and c[1].strip(): AUT[c[1].strip().lower()] = c[1].strip()

# La FILA META de la 155 que documenta el error: se identifica por su propio texto,
# no por su numero de linea (152: "un censo que lee como dato la fila que documenta el error").
META = re.compile(r'No aparecen en NING|slugs fantasma|no los publica ning', re.I)

def slugs_of(line, pat):
    out=set()
    for m in pat.finditer(line):
        o,r = m.group(1), m.group(2).rstrip(".,);:`")
        if o.lower() in BAD: continue
        if r.endswith(".git"): r=r[:-4]
        s=f"{o}/{r}"
        if s.lower() in PLANTILLA: continue
        out.add(AUT.get(s.lower(), s))
    return out

def censo(pat, solo_filas=False, fichero=None, saltar_meta=True):
    res, donde = set(), {}
    for f in ([fichero] if fichero else DELIV):
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if solo_filas and not line.startswith("|"): continue
            if saltar_meta and META.search(line): continue
            for s in slugs_of(line, pat):
                res.add(s); donde.setdefault(s, []).append((f,i))
    return res, donde

cat_viejo,_   = censo(pat_con)
cat_nuevo,dn  = censo(pat_tod)
fun_viejo,_   = censo(pat_con, True, "repos/foundations.md")
fun_nuevo,dfn = censo(pat_tod, True, "repos/foundations.md")

print("=== EL CENSO, CON Y SIN EL ARREGLO (fila META excluida por su TEXTO) ===")
print("  CATALOGO   solo-esquema: %4d  |  ambas formas: %4d  |  INVISIBLES: %4d (%.1f %%)"
      % (len(cat_viejo), len(cat_nuevo), len(cat_nuevo-cat_viejo), 100.0*len(cat_nuevo-cat_viejo)/len(cat_nuevo)))
print("  FUNDACIONAL solo-esquema: %4d  |  ambas formas: %4d  |  INVISIBLES: %4d (%.1f %%)"
      % (len(fun_viejo), len(fun_nuevo), len(fun_nuevo-fun_viejo), 100.0*len(fun_nuevo-fun_viejo)/len(fun_nuevo)))

# --- los 18 "fantasma": cada uno, con su fila NO-META ---
fant = [l.strip() for l in open("/tmp/claude-0/-home-user-globant-kb/4416f9d4-f0ed-55bf-bbb8-eda47f8aa447/scratchpad/fantasmas.txt") if l.strip()]
print("\n=== LOS 18 LLAMADOS FANTASMA, UNO A UNO (fila de CONTENIDO, no la meta) ===")
ok = 0
CLAS = {}
for s in fant:
    filas = dfn.get(s) or []
    for k,v in dfn.items():
        if not filas and k.lower()==s.lower(): filas=v; break
    if filas:
        ok += 1
        CLAS[s] = ["PUBLICADO_SIN_ESQUEMA", ["%s:%d"%(f,i) for f,i in filas[:2]]]
        print("  ✅ PUBLICADO  %-46s %s" % (s, ", ".join("%s:%d"%(f,i) for f,i in filas[:2])))
    else:
        CLAS[s] = ["NO_ENCONTRADO", []]
        print("  ❌ AUSENTE    %-46s nada" % s)
print("\n  PUBLICADOS de los 18: %d  |  realmente ausentes: %d" % (ok, len(fant)-ok))

json.dump({"catalogo_solo_esquema": len(cat_viejo), "catalogo_ambas": len(cat_nuevo),
           "fundacional_solo_esquema": len(fun_viejo), "fundacional_ambas": len(fun_nuevo),
           "invisibles_catalogo": sorted(cat_nuevo-cat_viejo),
           "invisibles_fundacional": sorted(fun_nuevo-fun_viejo),
           "los_18": CLAS},
          open("compose/code/p156-pertenencia/pertenencia156_v2.json","w"), indent=1, ensure_ascii=False)
with open("compose/code/p156-pertenencia/poblacion156.txt","w",encoding="utf-8") as fh:
    for s in sorted(fun_nuevo, key=str.lower): fh.write(s+"\n")
with open("compose/code/p156-pertenencia/catalogo156.txt","w",encoding="utf-8") as fh:
    for s in sorted(cat_nuevo, key=str.lower): fh.write(s+"\n")
