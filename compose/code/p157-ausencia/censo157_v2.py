# -*- coding: utf-8 -*-
# 157-P2 v2 -- CORRIGE v1 Y CORRIGE AL 156.
#
# HALLAZGO QUE OBLIGA A ESTA v2: la 156 arreglo la ceguera `https://` vs `` `github.com/` `` y
# declaro cerrada la clase. HAY UNA TERCERA GRAFIA y la fila 11297 -- la fila que la 156 mando
# borrar -- esta escrita en ella: slugs DESNUDOS entre comillas invertidas, `Maluuba/frames`,
# SIN `github.com/` delante. El censo arreglado seguia sin ver la fila que existe para arreglar.
#
# POR QUE NO SE PUEDE ANADIR LA TERCERA GRAFIA AL LADO DE LAS OTRAS DOS (89-D7, 154-D3, 152):
# `owner/repo` y `dir/fichero.md` TIENEN LA MISMA FORMA. Admitir por forma mete `packages/*/data/`,
# `plugins/birt/...`, `main/LICENSE`. La 155 ya cosecho la PLANTILLA `owner/repo` asi.
#
# LA REGLA: la grafia desnuda NO se admite por forma, se RESUELVE CONTRA UNA AUTORIDAD.
# Autoridad = el conjunto de slugs vistos CON prefijo `github.com/` en los ocho entregables.
# Un `o/r` desnudo solo cuenta como slug si YA esta en la autoridad. Asi la forma no decide nada.
import re

OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

CALIF = re.compile(r'(?:https://github\.com/|`github\.com/)([A-Za-z0-9][\w.-]*)/([\w.-]+)')
DESNUDO = re.compile(r'`([A-Za-z0-9][\w.-]*)/([\w.-]+)`')
AUSENCIA = re.compile(
    r'no aparecen? en (?:ning|nver)|NING[UÚ]N entregable|ning[uú]n entregable|'
    r'no est[aá]n? publicad|no figura|sin fila (?:en|propia)|no registrad[ao] en ninguna parte|'
    r'no lo publica|que ning[uú]n entregable publica|ausentes? de (?:los|el) (?:ocho|catalogo)', re.I)
NARRATIVA = re.compile(r'pasada 15[567]|156-D2|155-D2|157-|`152`|ceguera de formato|fantasma', re.I)

def norm(o, r): return (o + "/" + r.rstrip(".,;:)`")).lower()

AUTORIDAD = set()
for f in OCHO:
    for ln in open(f, encoding="utf-8"):
        for o, r in CALIF.findall(ln):
            AUTORIDAD.add(norm(o, r))

# control: cuantos `o/r` desnudos hay, y cuantos resuelven contra la autoridad
desnudos_tot, desnudos_ok = set(), set()
for f in OCHO:
    for ln in open(f, encoding="utf-8"):
        for o, r in DESNUDO.findall(ln):
            s = norm(o, r); desnudos_tot.add(s)
            if s in AUTORIDAD: desnudos_ok.add(s)

print("AUTORIDAD (slugs con prefijo github.com/)      : %d" % len(AUTORIDAD))
print("formas `o/r` DESNUDAS distintas en el corpus   : %d" % len(desnudos_tot))
print("   de ellas, RESUELVEN contra la autoridad     : %d (%.1f %%)"
      % (len(desnudos_ok), 100.0*len(desnudos_ok)/max(1,len(desnudos_tot))))
print("   NO resuelven (rutas, plantillas, paquetes)  : %d  <- las que admitir por FORMA habria metido"
      % (len(desnudos_tot)-len(desnudos_ok)))
print()

acus, excl = [], 0
for f in OCHO:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        if not AUSENCIA.search(ln): continue
        if NARRATIVA.search(ln): excl += 1; continue
        dichos = {norm(o,r) for o,r in CALIF.findall(ln)} | \
                 {norm(o,r) for o,r in DESNUDO.findall(ln)}
        desm = sorted(s for s in dichos if s in AUTORIDAD)
        if desm: acus.append((f, i, desm, ln.strip()[:150]))

print("=== FILAS QUE AFIRMAN UNA AUSENCIA QUE EL PROPIO CORPUS DESMIENTE: %d ===" % len(acus))
print("    (+%d lineas excluidas por ser narrativa de las pasadas 155/156/157)" % excl)
for f, i, desm, txt in acus:
    print("\n%s:%d  -- desmiente %d:" % (f, i, len(desm)))
    for s in desm: print("     * %s" % s)
    print("   > %s" % txt)
