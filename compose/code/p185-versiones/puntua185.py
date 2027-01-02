#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 185 -- 185-P2. Re-puntaje del brazo F contra el brazo E.

EXPERIMENTO DE UNA SOLA VARIABLE: el aparato de medida (oro, metrica, selector de
columna, normaliza) es el de `celdas184c.py` SIN TOCAR. Lo unico que cambia es el
clasificador: E -> F.

CONTROL DE FIDELIDAD (183-D1): antes de puntuar nada, el brazo E tiene que reproducir
las cifras que la 184 publico -- 71 aciertos exactos sobre el oro de 88 y 24 E_MAS_BASTO
de 32 celdas que cambian. Si no las reproduce, la comparacion no mide el arreglo: mide
una reconstruccion distinta, y se aborta.
"""
import os, re, sys, collections
P184 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'p184-celdas'))
sys.path.insert(0, P184)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brazos184 as B, metrica184 as M
import clasifica185f as F

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TABLAS = ['agents/top.md', 'repos/foundations.md', 'verticals/solutions.md']
ENC_LIC = re.compile(r'licenc?ia|license', re.I)
ENC_NO = re.compile(r'antes|de la API|fichero de licen|badge|insignia|nota de licen|qu[eé] es|url', re.I)
ENC_SI = re.compile(r'le[ií]da|le[ií]do|verificada|archivo', re.I)
IDENT = re.compile(r'\b(CC0(?:[- ]1\.0)?|CC[- ]?BY(?:[- ](?:NC|SA|ND))*(?:[- ]\d\.\d(?:-IGO)?)?'
                   r'|Apache(?:[- ]License)?[- ,]*2\.0|MIT-0|MIT|BSD-\d-Clause|BSD'
                   r'|AGPL-\d\.\d(?:-or-later|-only)?|LGPL-\d\.\d(?:-or-later|-only)?|LGPL'
                   r'|GPL-\d\.\d(?:-or-later|-only)?|MPL-\d\.\d|EUPL-\d\.\d|EUPL'
                   r'|ISC|Unlicense|OFL|PolyForm[- ]Noncommercial(?:[- ]\d\.\d\.\d)?)\b', re.I)

def limpia(c):
    c = re.sub(r'\*\*|__|`|<br>|\[\^[^\]]*\]', '', c.strip())
    c = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c)
    return c.strip().strip('.,;:').strip()

def normaliza(v):
    if not v: return None
    v = v.strip().replace(' ', '-')
    v = re.sub(r'(?i)^apache-?(license-?)?,?-?2\.0$', 'Apache-2.0', v)
    v = re.sub(r'(?i)^cc-?by', 'CC-BY', v)
    v = re.sub(r'(?i)^cc0(-1\.0)?$', lambda m: 'CC0-1.0' if m.group(1) else 'CC0', v)
    v = re.sub(r'(?i)-(or-later|only)$', '', v)
    v = re.sub(r'(?i)^bsd-\d-clause$', 'BSD', v)
    v = re.sub(r'(?i)^polyform-noncommercial.*$', 'PolyForm-NC', v)
    return v

def elige_col(campos):
    cands = [(k, limpia(c)) for k, c in enumerate(campos) if ENC_LIC.search(limpia(c))]
    cands = [(k, h) for k, h in cands if not ENC_NO.search(h)]
    if not cands: return None
    pref = [k for k, h in cands if ENC_SI.search(h)]
    return pref[-1] if pref else cands[0][0]
SLUG_RE = re.compile(r'github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)')

oro = B.carga_oro(os.path.join(P184, '..', 'p182-entrada', 'adjudica182.tsv'),
                  os.path.join(P184, '..', 'p183-oro', 'oro183.tsv'))
for i, l in enumerate(open(os.path.join(P184, 'oro184.tsv'), encoding='utf-8')):
    if i:
        f = l.rstrip('\n').split('\t'); oro[f[0]] = f[1]
cuerpos = {s: B.cuerpo(s) for s in oro}
vivos = {s: t for s, t in cuerpos.items() if t is not None}

# ---------- CONTROL DE FIDELIDAD ----------
ex_E = sum(1 for s, t in vivos.items() if B.brazo_E(t) == oro[s])
print('=== CONTROL DE FIDELIDAD (183-D1) ===')
print(f'  cuerpos del oro legibles            : {len(vivos)} (la 184 publico 88)')
print(f'  brazo E, aciertos EXACTOS sobre oro : {ex_E} (la 184 publico 71)')

def corre(fn):
    res = []
    ver = {s: fn(t)[0] if isinstance(fn(t), tuple) else fn(t) for s, t in vivos.items()}
    for rel in TABLAS:
        ls = open(os.path.join(RAIZ, rel), encoding='utf-8').read().split('\n')
        col = None
        for i, l in enumerate(ls):
            s = l.strip()
            if not (s.startswith('|') and s.count('|') >= 3):
                col = None; continue
            campos = s.strip('|').split('|')
            nxt = ls[i+1].strip() if i+1 < len(ls) else ''
            if re.match(r'^\|[\s:|-]+\|$', nxt):
                col = elige_col(campos); continue
            m = SLUG_RE.search(s)
            if not m: continue
            slug = m.group(1).rstrip('.)')
            if slug not in ver or col is None or col >= len(campos): continue
            celda = limpia(campos[col])
            mi = IDENT.search(celda)
            if not mi: continue
            pub = normaliza(mi.group(1)); nue = normaliza(ver[slug])
            if pub == nue: clase = 'IGUAL'
            elif M.refina(nue, pub): clase = 'E_MAS_PRECISO'
            elif M.refina(pub, nue): clase = 'E_MAS_BASTO'
            else:
                fp, ep, _ = M.parse(pub); fn_, en, _ = M.parse(nue)
                clase = 'FAMILIA_DISTINTA' if fp != fn_ else 'E_MAS_BASTO'
            res.append((rel, i+1, slug, pub, nue, clase, celda[:70]))
    return res

resE = corre(lambda t: B.brazo_E(t))
cE = collections.Counter(r[5] for r in resE)
# 185-D2: este control comparaba contra 138, una cifra que la 184 NUNCA publico -- la
# escribi de memoria. Corriendo `celdas184c.py` SIN TOCAR hoy devuelve 100 (+34 sin
# identificador = 134 filas con slug). La cifra verdadera de la 184 es `32 celdas que
# cambian` sobre `100 comparables`. Un control que asevera un numero recordado en vez de
# uno LEIDO es `184-D1` en otra grafia, y casi imprime un desvio de fidelidad inexistente.
print(f'  celdas comparables                  : {len(resE)} (celdas184c.py corrido hoy: 100)')
print(f'  E_MAS_BASTO con el brazo E          : {cE["E_MAS_BASTO"]} (la 184 publico 24)')
fiel = (ex_E == 71 and cE['E_MAS_BASTO'] == 24)
print(f'  => FIDELIDAD: {"OK, la reconstruccion es la de la 184" if fiel else "🔴 NO REPRODUCE -- se publica el desvio"}')
print()

ex_F = sum(1 for s, t in vivos.items() if F.clasifica(t)[0] == oro[s])
resF = corre(lambda t: F.clasifica(t))
cF = collections.Counter(r[5] for r in resF)
print('=== 185-P2 -- BRAZO F (E + version de GNU / EUPL / BSD) ===')
print(f'  {"clase":18s} {"brazo E":>9s} {"brazo F":>9s}   delta')
for k in ('IGUAL', 'E_MAS_PRECISO', 'E_MAS_BASTO', 'FAMILIA_DISTINTA'):
    d = cF[k] - cE[k]
    print(f'  {k:18s} {cE[k]:9d} {cF[k]:9d}   {d:+d}')
print(f'  {"aciertos EXACTOS":18s} {ex_E:9d} {ex_F:9d}   {ex_F-ex_E:+d}')
print()
print('  --- COTA 185-P2: degradaciones 24 -> <= 5 SIN romper ninguno de los 71 exactos ---')
ok1 = cF['E_MAS_BASTO'] <= 5
ok2 = ex_F >= ex_E
print(f'    degradaciones {cE["E_MAS_BASTO"]} -> {cF["E_MAS_BASTO"]}   (<= 5 ?) {"SI" if ok1 else "NO"}')
print(f'    aciertos exactos {ex_E} -> {ex_F}       (sin romper ?) {"SI" if ok2 else "NO"}')
print(f'    VEREDICTO: {"ACIERTO" if (ok1 and ok2 and fiel) else "REFUTADA"}')
print()
rotos = [s for s, t in vivos.items() if B.brazo_E(t) == oro[s] and F.clasifica(t)[0] != oro[s]]
print(f'  --- aciertos exactos ROTOS por el arreglo: {len(rotos)} ---')
for s in rotos[:10]:
    print(f'    {s}: oro={oro[s]}  E={B.brazo_E(vivos[s])}  F={F.clasifica(vivos[s])[0]}')
print()
resto = [r for r in resF if r[5] == 'E_MAS_BASTO']
print(f'  --- las {len(resto)} degradaciones QUE QUEDAN ---')
for r in resto: print(f'    {r[0]}:{r[1]}  {r[2]}:  {r[3]} -> {r[4]}')
print()
gan = [s for s, t in vivos.items() if F.clasifica(t)[0] != B.brazo_E(t)]
print(f'  --- cuerpos donde F cambia la salida de E: {len(gan)} ---')
for s in gan[:25]:
    print(f'    {s:45s} E={B.brazo_E(vivos[s]):12s} -> F={F.clasifica(vivos[s])[0]:14s} oro={oro[s]}')
with open('puntuacion185.tsv', 'w', encoding='utf-8') as fh:
    fh.write('slug\toro\tbrazo_E\tbrazo_F\n')
    for s, t in sorted(vivos.items()): fh.write(f'{s}\t{oro[s]}\t{B.brazo_E(t)}\t{F.clasifica(t)[0]}\n')

# ---------- 185-D3: LA COTA SE SELLO CON EL PUNTUADOR EQUIVOCADO ----------
# La cota dice "sin romper ninguno de los 71 aciertos EXACTOS". Pero la 184 ya habia
# COMPRADO la leccion de que la igualdad exacta CASTIGA que el brazo sea mas preciso que
# el oro (`Patron 456`, y la metrica jerarquica de `184-P4` existe justo por eso).
# Sellar "aciertos exactos" despues de eso es sellar contra una metrica que esta KB
# ya habia jubilado. Se mide con LAS DOS y se publican las dos.
print()
print('=== 185-D3 -- EL MISMO ARREGLO, PUNTUADO CON LA METRICA JERARQUICA DE 184-P4 ===')
jer_E = sum(1 for s, t in vivos.items() if M.acierta(B.brazo_E(t), oro[s]))
jer_F = sum(1 for s, t in vivos.items() if M.acierta(F.clasifica(t)[0], oro[s]))
print(f'  {"puntuador":34s} {"brazo E":>9s} {"brazo F":>9s}   delta')
print(f'  {"igualdad EXACTA":34s} {ex_E:9d} {ex_F:9d}   {ex_F-ex_E:+d}')
print(f'  {"jerarquica (igualdad O refinamiento)":34s} {jer_E:9d} {jer_F:9d}   {jer_F-jer_E:+d}')
print()
rotos_jer = [s for s, t in vivos.items()
             if M.acierta(B.brazo_E(t), oro[s]) and not M.acierta(F.clasifica(t)[0], oro[s])]
print(f'  aciertos JERARQUICOS rotos por el arreglo: {len(rotos_jer)}')
for s in rotos_jer: print(f'    {s}: oro={oro[s]}  E={B.brazo_E(vivos[s])}  F={F.clasifica(vivos[s])[0]}')
print()
print('  --- ¿los 8 "rotos" son REFINAMIENTOS del oro? uno por uno ---')
for s in rotos:
    f_ = F.clasifica(vivos[s])[0]
    print(f'    {s:28s} oro={oro[s]:8s} F={f_:14s} refina(F,oro)={M.refina(f_, oro[s])}')
