#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 89-D2 / 184-D3 APLICADOS. El detector dio 0,0 % PROPOSITIVO.
Un cero SOLO es un cero si algo POSITIVO pasa al lado. Dos controles:
  + hiborn4/travel-bot  -> DEBE salir PROPOSITIVO ('Suggested `LICENSE`: MIT')
  - gondola-ai/gondola-mcp -> DEBE salir DECLARATIVO ('MIT -- see [LICENSE](LICENSE).')
Si el positivo NO pasa, el 0,0 % del barrido es un DEFECTO DEL INSTRUMENTO, no un hallazgo.
"""
import os, sys, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m186', os.path.join(D, 'modo186.py'))
# no se importa (el modulo corre al importar); se re-declaran los regex leyendolos del fichero
src = open(os.path.join(D,'modo186.py'),encoding='utf-8').read()
import re, collections
ns = {'__file__': os.path.join(D,'modo186.py')}
exec(compile(src.split('filas = []')[0], 'modo186-regex', 'exec'), ns)
MENCION, PRO, DEC, INSIGNIA = ns['MENCION'], ns['PRO'], ns['DEC'], ns['INSIGNIA']

def clasifica(txt):
    pro, dec, menc = [], [], 0
    for i, l in enumerate(txt.split('\n'), 1):
        if not MENCION.search(l): continue
        menc += 1
        for rx, n in PRO:
            if rx.search(l): pro.append((i,n,l.strip()[:160])); break
        for rx, n in DEC:
            if rx.search(l): dec.append((i,n,l.strip()[:160])); break
    if menc == 0: c='SIN_MENCION'
    elif pro and not dec: c='PROPOSITIVO'
    elif pro and dec: c='AMBOS'
    elif dec: c='DECLARATIVO'
    else: c='INDETERMINADO'
    return c, menc, pro, dec

ESPERADO = {'hiborn4_travel-bot': ('PROPOSITIVO','AMBOS'),
            'gondola-ai_gondola-mcp': ('DECLARATIVO',)}
ok = True
print('=== CONTROLES DEL DETECTOR DE MODO (186-P3) ===')
for fn, esp in ESPERADO.items():
    p = os.path.join(D,'control',fn)
    if not os.path.exists(p):
        print(f'  🔴 {fn}: FICHERO AUSENTE -- el control no leyo nada (89-D2)'); ok=False; continue
    n = os.path.getsize(p)
    c, menc, pro, dec = clasifica(open(p,encoding='utf-8',errors='replace').read())
    v = 'PASA' if c in esp else '🔴 FALLA'
    if c not in esp: ok=False
    print(f'  {v}  {fn}  ({n} B)  -> {c}  (esperado {"/".join(esp)}; menciones={menc})')
    for i,nn,t in pro: print(f'        PRO  L{i} <{nn}>  {t}')
    for i,nn,t in dec[:2]: print(f'        DEC  L{i} <{nn}>  {t}')
print()
print('VEREDICTO DEL CONTROL:', 'el instrumento FUNCIONA; el 0,0 % es un hallazgo' if ok
      else 'el instrumento NO funciona; el 0,0 % es un DEFECTO y no se titula')
sys.exit(0 if ok else 1)
