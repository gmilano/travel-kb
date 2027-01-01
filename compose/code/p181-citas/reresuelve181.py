#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""181-P5 — Re-resolver POR TEXTO las 204 citas de censo179.json contra el estado de HOY.

Cota sellada: las 5 citas a los ficheros que ANTEPONEN deben salir PODRIDAS y las 199
a los que APILAN AL FINAL deben salir INTACTAS >= 95 %.  Si los que apilan bajan del
95 %, la regla de `180-D5` («para los otros seis la cita es estable») es FALSA.

Veredictos por cita:
  INTACTA         el texto del censo esta en la linea citada
  DESPLAZADA      el texto NO esta en la linea citada pero SI existe en el fichero (y donde)
  DESAPARECIDA    el texto no esta en ninguna linea del fichero
"""
import json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ANTEPONEN = {'agents/trending.md', 'repos/trending.md'}

def norm(s):
    # el censo guarda el texto ya recortado; se compara sin bordes
    return s.strip()

def main():
    censo = json.load(open(os.path.join(RAIZ, 'compose/code/p179-unica/censo179.json')))
    cache = {}
    filas = []
    for r in censo:
        f, ln, txt = r['fichero'], r['linea'], norm(r['texto'])
        if f not in cache:
            with open(os.path.join(RAIZ, f), encoding='utf-8') as fh:
                cache[f] = [l.rstrip('\n') for l in fh]
        lineas = cache[f]
        # 1-indexado
        actual = norm(lineas[ln - 1]) if 1 <= ln <= len(lineas) else ''
        if txt and txt in actual:
            ver, donde = 'INTACTA', ln
        else:
            donde = next((i + 1 for i, l in enumerate(lineas) if txt and txt in norm(l)), None)
            ver = 'DESPLAZADA' if donde else 'DESAPARECIDA'
        filas.append({
            'fichero': f, 'linea_censo': ln, 'veredicto': ver,
            'linea_hoy': donde, 'desplazamiento': (donde - ln) if donde else None,
            'grupo': 'ANTEPONE' if f in ANTEPONEN else 'APILA',
            'texto': txt[:120],
        })

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'citas181.json'), 'w', encoding='utf-8') as fh:
        json.dump(filas, fh, ensure_ascii=False, indent=1)

    for grupo in ('ANTEPONE', 'APILA'):
        g = [x for x in filas if x['grupo'] == grupo]
        if not g:
            continue
        intactas = sum(1 for x in g if x['veredicto'] == 'INTACTA')
        desp = sum(1 for x in g if x['veredicto'] == 'DESPLAZADA')
        desap = sum(1 for x in g if x['veredicto'] == 'DESAPARECIDA')
        print('== %s ==  n=%d  INTACTA=%d (%.1f %%)  DESPLAZADA=%d  DESAPARECIDA=%d'
              % (grupo, len(g), intactas, 100.0 * intactas / len(g), desp, desap))
        if grupo == 'ANTEPONE':
            for x in g:
                print('   %-22s censo:%-6d hoy:%-8s desp:%-7s %s'
                      % (x['fichero'], x['linea_censo'], x['linea_hoy'], x['desplazamiento'], x['veredicto']))
    # por fichero, para el grupo que APILA
    print('\n-- APILA, por fichero --')
    for f in sorted({x['fichero'] for x in filas if x['grupo'] == 'APILA'}):
        g = [x for x in filas if x['fichero'] == f]
        intactas = sum(1 for x in g if x['veredicto'] == 'INTACTA')
        print('   %-22s n=%-4d INTACTA=%-4d (%.1f %%)' % (f, len(g), intactas, 100.0 * intactas / len(g)))
    print('\nTOTAL n=%d  INTACTA=%d' % (len(filas), sum(1 for x in filas if x['veredicto'] == 'INTACTA')))

if __name__ == '__main__':
    main()
