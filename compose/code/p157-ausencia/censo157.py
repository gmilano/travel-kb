# -*- coding: utf-8 -*-
# 157-P2 -- afirmaciones de AUSENCIA que el propio corpus desmiente. CERO RED.
#
# ARREGLO HEREDADO (156-D2): el censo admite las DOS grafias con que esta KB escribe un repo:
#   https://github.com/<dueno>/<repo>     (convencion nueva)
#   `github.com/<dueno>/<repo>`           (convencion de los estratos de datos, pasadas 58/103/104)
# Exigir solo la primera dejo 46 slugs del catalogo invisibles y publico 18 "fantasmas".
#
# TRAMPA DECLARADA EN EL SOBRE: el texto que DOCUMENTA el error contiene los slugs, asi que el
# instrumento se cuenta a si mismo (es `152` y la correccion d2b826a de la 156). Se excluyen las
# lineas de narrativa de las pasadas 155/156/157 y SE DICE CUANTAS.
import re, collections

OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

SLUG = re.compile(r'(?:https://github\.com/|`github\.com/)([A-Za-z0-9][\w.-]*)/([\w.-]+)')
AUSENCIA = re.compile(
    r'no aparecen? en (?:ning|nver)|NING[UÚ]N entregable|ning[uú]n entregable|'
    r'no est[aá]n? publicad|no figura|sin fila (?:en|propia)|no registrad[ao] en ninguna parte|'
    r'no lo publica|que ning[uú]n entregable publica|ausentes? de (?:los|el) (?:ocho|catalogo)',
    re.I)
# Lineas de narrativa de las pasadas que DOCUMENTAN el error (se excluyen y se cuentan)
NARRATIVA = re.compile(r'pasada 15[567]|156-D2|155-D2|157-|`152`|ceguera de formato|fantasma', re.I)

publicados = set()
for f in OCHO:
    for ln in open(f, encoding="utf-8"):
        for o, r in SLUG.findall(ln):
            publicados.add((o + "/" + r.rstrip(".,;:)`")).lower())

print("slugs publicados en los ocho (ambas grafias): %d" % len(publicados))

acusaciones, excluidas = [], 0
for f in OCHO:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        if not AUSENCIA.search(ln):
            continue
        if NARRATIVA.search(ln):
            excluidas += 1
            continue
        dichos = [(o + "/" + r.rstrip(".,;:)`")).lower() for o, r in SLUG.findall(ln)]
        desmentidos = [s for s in dichos if s in publicados]
        acusaciones.append((f, i, len(dichos), desmentidos, ln.strip()[:190]))

print("lineas con lenguaje de ausencia: %d  (+%d excluidas por narrativa)"
      % (len(acusaciones), excluidas))
print()
contradictorias = [a for a in acusaciones if a[3]]
print("=== FILAS QUE AFIRMAN UNA AUSENCIA QUE EL PROPIO CORPUS DESMIENTE: %d ===" % len(contradictorias))
for f, i, nd, des, txt in contradictorias:
    print("\n%s:%d\n   desmentidos (%d): %s\n   > %s" % (f, i, len(des), ", ".join(des[:6]), txt))
print()
print("=== lineas de ausencia SIN slug desmentido (no son defecto): %d ==="
      % (len(acusaciones) - len(contradictorias)))
