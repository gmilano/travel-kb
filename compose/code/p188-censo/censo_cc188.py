#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 188 -- 188-P3. EDICION de censo_cc187.py (187-D1: se edita, no se reescribe).
UNICA variable cambiada: RAIZ se toma de argv, para poder correr EL MISMO patron
sobre un arbol CONGELADO (git archive de un commit) y sobre HEAD, y restar.
El recorrido `celdas()` y los tres patrones quedan BYTE A BYTE como estaban.

Original: El patron del censo CC, LIMPIO.

Admite `CC BY` con espacio (que es lo que la 184 no casaba) Y rechaza prosa
(que es lo que la 186 se trago: `186-D6`).

La clave: la 186 permitia `(?:[-_ ][A-Za-z0-9.]+)*`, o sea CUALQUIER token
alfanumerico tras la familia, y por eso se tragaba frases enteras. Aqui los
tokens posteriores se restringen al VOCABULARIO REAL de Creative Commons:
elementos {NC, SA, ND}, una version, y una jurisdiccion nombrada.

CONTROL DE SUPERCONJUNTO (`186-D6` manda publicar el conjunto de prueba):
se comprueba que NO se pierde ni una de las 172 celdas del patron de la 184,
para que 190 no salga por COMPENSACION de errores.
"""
import os, re
import sys
RAIZ = sys.argv[1] if len(sys.argv) > 1 else '/home/user/travel-kb'

CC_184 = re.compile(r'^CC-?(?:BY|0)(?:[-_][A-Za-z0-9.]+)*$', re.I)
CC_186 = re.compile(r'^CC[-_ ]?(?:BY|0)(?:[-_ ][A-Za-z0-9.]+)*$', re.I)
# 187: vocabulario CERRADO tras la familia
CC_187 = re.compile(r'^CC[-_ ]?(?:BY|0)'          # familia
                    r'(?:[-_ ](?:NC|SA|ND))*'      # elementos
                    r'(?:[-_ ]\d\.\d)?'            # version
                    r'(?:[-_ ](?:IGO|Unported|Universal))?$', re.I)

def celdas():
    for dp, dn, fn in os.walk(RAIZ):
        if '.git' in dp.split(os.sep): continue
        for f in fn:
            if not f.endswith('.md'): continue
            ruta = os.path.join(dp, f); rel = os.path.relpath(ruta, RAIZ)
            for i, l in enumerate(open(ruta, encoding='utf-8', errors='replace')):
                s = l.strip()
                if not (s.startswith('|') and s.count('|') >= 2): continue
                for c in s.strip('|').split('|'):
                    v = re.sub(r'\*\*|__|`|<br>', '', c).strip().strip('.,;:').strip()
                    if v: yield rel, i+1, v

c184, c186, c187 = [], [], []
for rel, ln, v in celdas():
    if CC_184.match(v): c184.append((rel, ln, v))
    if CC_186.match(v): c186.append((rel, ln, v))
    if CC_187.match(v): c187.append((rel, ln, v))

print("=== 187-P4 -- EL PATRON LIMPIO DEL CENSO CC ===")
print("  patron 184 (sin espacio)        :", len(c184))
print("  patron 186 (espacio, se traga prosa):", len(c186))
print("  patron 187 (vocabulario cerrado):", len(c187))
print()
print("  COTA SELLADA: exactamente 190 celdas")
print("  VEREDICTO:", "ACIERTO" if len(c187) == 190 else f"REFUTADA ({len(c187)})")
print()

k184, k186, k187 = set(c184), set(c186), set(c187)
perdidas = k184 - k187
print("  --- CONTROL DE SUPERCONJUNTO: celdas de la 184 que la 187 PIERDE ---")
print("     perdidas:", len(perdidas), "(debe ser 0 para que 190 no sea compensacion)")
for x in sorted(perdidas): print("       PERDIDA:", x)
print()
rechazadas = k186 - k187
print("  --- LAS QUE LA 187 RECHAZA RESPECTO DE LA 186 (la prosa) ---")
print("     rechazadas:", len(rechazadas))
for rel, ln, v in sorted(rechazadas): print("       %-44s:%-6s %s" % (rel, ln, v))
print()
# conjunto de prueba: las 8 adjudicadas PROSA a mano
PROSA_A_MANO = {
 'CC0-1.0 en sushi-config.yaml', 'CC0 1.0 en 7 bytes', 'CC0 y CC-BY',
 'CC0 1.0 Universal', 'CC0-1.0 7.048 B a2010f343487',
 'CC-BY-4.0 18.655 B fe7b4ce83b83',
 'CC BY-NC-SA 4.0 con el EMISOR en una cabecera POR ENCIMA de la familia',
 'CC BY-NC-SA 3.0 IGO para el contenido'}
vals_rech = {v for _, _, v in rechazadas}
print("  --- CONJUNTO DE PRUEBA: las 8 adjudicadas PROSA a mano ---")
print("     adjudicadas a mano :", len(PROSA_A_MANO))
print("     rechazadas por el patron y adjudicadas prosa:", len(PROSA_A_MANO & vals_rech))
print("     adjudicadas prosa que el patron ACEPTA (fallo):", sorted(PROSA_A_MANO - vals_rech))
print("     rechazadas que NO son prosa (fallo opuesto)  :", sorted(vals_rech - PROSA_A_MANO))
print()
print("  VEREDICTO DEL CONJUNTO DE PRUEBA:",
      "las 8 son exactamente las rechazadas" if vals_rech == PROSA_A_MANO else "NO coinciden")

# --- 188-P3: volcado del conjunto de celdas, para restar arbol contra arbol ---
import os as _os
_dest = _os.environ.get('VUELCA')
if _dest:
    with open(_dest, 'w', encoding='utf-8') as _fh:
        _fh.write('fichero\tlinea\tvalor\n')
        for _r, _l, _v in sorted(c187):
            _fh.write('%s\t%s\t%s\n' % (_r, _l, _v))
    print('  volcado:', _dest, len(c187), 'celdas')
