# 156-P1 -- CERO RED. La REGLA DE PERTENENCIA escrita en el sobre 4d1eb5c, aplicada.
#
# CATALOGO        : slug en CUALQUIER linea de los OCHO entregables.
# POBLACION FUND. : ademas, en una FILA DE TABLA (linea que empieza por '|') de repos/foundations.md.
#                   La PROSA NO cuenta para la fundacional.
# Descuentos: owners reservados de GitHub, sufijo .git, PLANTILLAS.
# Plegado por CAJA con AUTORIDAD (155-D4): la grafia canonica se toma de caja155.tsv (columna 2),
# NUNCA adivinando TitleCase -- 2 de las 5 canonicas son MINUSCULA.
import re, json, os, sys

DELIV = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
pat = re.compile(r'https://github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
BAD = {"apps","sponsors","features","topics","orgs","about","settings","marketplace"}
PLANTILLA = {"owner/repo","user/repo","org/repo","owner/name","usuario/repo"}

# --- AUTORIDAD de grafia, leida del fichero, no adivinada ---
AUT = {}
caja = "compose/code/p155-caja-y-cabecera/caja155.tsv"
if os.path.exists(caja):
    for ln in open(caja, encoding="utf-8"):
        c = ln.rstrip("\n").split("\t")
        if len(c) >= 2 and c[1].strip():
            AUT[c[1].strip().lower()] = c[1].strip()   # col2 = grafia CANONICA verificada

def slugs_of(line):
    out = set()
    for m in pat.finditer(line):
        o, r = m.group(1), m.group(2).rstrip(".,);:")
        if o.lower() in BAD: continue
        if r.endswith(".git"): r = r[:-4]
        s = f"{o}/{r}"
        if s.lower() in PLANTILLA: continue
        out.add(s)
    return out

def canon(s):
    """Pliega por caja USANDO LA AUTORIDAD; si no hay autoridad, conserva la grafia tal cual."""
    return AUT.get(s.lower(), s)

# --- enumeracion ---
por_fichero, filas_de = {}, {}
for f in DELIV:
    vistos = set()
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        for s in slugs_of(line):
            cs = canon(s)
            vistos.add(cs)
            filas_de.setdefault(cs, []).append((f, i, line.startswith("|")))
    por_fichero[f] = vistos

catalogo = set().union(*por_fichero.values())

# FUNDACIONAL: solo filas de tabla de repos/foundations.md
fund = set()
for i, line in enumerate(open("repos/foundations.md", encoding="utf-8"), 1):
    if not line.startswith("|"): continue
    for s in slugs_of(line):
        fund.add(canon(s))

print("=== CENSO 156, enumerado del fichero con la regla sellada ===")
print("  CATALOGO (8 entregables, cualquier linea) : %d" % len(catalogo))
print("  FUNDACIONAL (filas de tabla de foundations): %d" % len(fund))
print("  autoridades de caja aplicadas              : %d" % len(AUT))

# --- la pregunta de 155-G1: poblacion154 \ poblacion155 ---
p154 = [l.strip() for l in open("compose/code/p154-dos-canales/poblacion154.txt",encoding="utf-8") if l.strip()]
p155 = [l.strip() for l in open("compose/code/p155-caja-y-cabecera/poblacion155.txt",encoding="utf-8") if l.strip()]
s154, s155 = set(p154), set(p155)
dif = sorted(s154 - s155)
print("\n=== poblacion154 (%d) \\ poblacion155 (%d) = %d slugs sin explicar ===" % (len(s154), len(s155), len(dif)))

CLASES = {}
for s in dif:
    enocho = filas_de.get(s) or filas_de.get(canon(s)) or []
    # busqueda insensible a la caja por si la 154 guardo otra grafia
    if not enocho:
        for k, v in filas_de.items():
            if k.lower() == s.lower():
                enocho = v; break
    if s.lower() in PLANTILLA:
        CLASES[s] = ("PLANTILLA", "la regla la descuenta por definicion")
    elif enocho:
        ff = sorted({f"{f}:{i}" for f, i, _ in enocho})
        tabla = any(t for _, _, t in enocho)
        clase = "VIVE_EN_OTRO_FICHERO" if not any(f == "repos/foundations.md" and t for f, _, t in enocho) else "SIGUE_EN_FUNDACIONAL"
        CLASES[s] = (clase, ("fila de tabla" if tabla else "solo prosa") + " en " + ", ".join(ff[:3]))
    else:
        CLASES[s] = ("FANTASMA", "no aparece en NINGUNA linea de los ocho entregables")

from collections import Counter
cnt = Counter(c for c, _ in CLASES.values())
print("\n--- clasificacion ---")
for s in dif:
    c, ev = CLASES[s]
    print("  %-22s %-42s %s" % (c, s, ev))
print("\n--- recuento ---")
for c, n in cnt.most_common(): print("  %-22s %d" % (c, n))

json.dump({"catalogo": len(catalogo), "fundacional": len(fund),
           "clases": {k: list(v) for k, v in CLASES.items()}, "recuento": dict(cnt)},
          open("compose/code/p156-pertenencia/pertenencia156.json","w"), indent=1, ensure_ascii=False)
with open("compose/code/p156-pertenencia/poblacion156.txt","w",encoding="utf-8") as fh:
    for s in sorted(fund, key=str.lower): fh.write(s+"\n")
with open("compose/code/p156-pertenencia/catalogo156.txt","w",encoding="utf-8") as fh:
    for s in sorted(catalogo, key=str.lower): fh.write(s+"\n")
