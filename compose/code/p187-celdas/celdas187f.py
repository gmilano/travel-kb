#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 187 -- celdas187f.py: IDENTICO a celdas184c.py con UNA variable cambiada:
`MEJORA 138 / 138` y eso resultara ser un DEFECTO DEL INSTRUMENTO (184-D3), no un hallazgo.

La celda publicada NO es un identificador: es una celda ANOTADA que ya lleva
{familia, ambito} en prosa ("MIT *o* Apache-2.0 (LICENSE-MIT 1083B + LICENSE-APACHE)").
El brazo E emite un TOKEN PELADO ("MIT"). Comparar los dos por igualdad de cadena
compara dos COSAS DISTINTAS, y por eso todo salia "cambia".

Aqui se extrae de la celda su IDENTIFICADOR PRINCIPAL y se compara familia con familia,
con una taxonomia que puede decir que el brazo es PEOR, que es lo que la primera version
no podia expresar:

  IGUAL            -> mismo identificador
  F_MAS_PRECISO    -> E anade version a lo publicado      (refinamiento: CC-BY -> CC-BY-4.0)
  F_MAS_BASTO      -> E PIERDE la version o el ambito     (LGPL-3.0 -> LGPL)   <-- DEGRADACION
  FAMILIA_DISTINTA -> desacuerdo real de familia
"""
import os, re, sys, collections
sys.path.insert(0, '/home/user/travel-kb/compose/code/p184-celdas')
sys.path.insert(0, '/home/user/travel-kb/compose/code/p185-versiones')
os.chdir('/home/user/travel-kb/compose/code/p184-celdas')
import brazos184 as B, metrica184 as M

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TABLAS = ['agents/top.md', 'repos/foundations.md', 'verticals/solutions.md']
ENC_LIC = re.compile(r'licenc?ia|license', re.I)
# 184-D4: que el ENCABEZADO lleve la palabra "licencia" no dice cual es su PAPEL.
# Entre los 1.116 encabezados hay columnas que son el valor HISTORICO ("publicada antes"),
# el badge de la API ("license de la API"), un NOMBRE DE FICHERO ("Fichero de licencia")
# y prosa ("Nota de licencia"). Comparar el brazo contra cualquiera de esas no mide nada.
ENC_NO = re.compile(r'antes|de la API|fichero de licen|badge|insignia|nota de licen|qu[eé] es|url', re.I)
ENC_SI = re.compile(r'le[ií]da|le[ií]do|verificada|archivo', re.I)
def elige_col(campos, limpia):
    cands = [(k, limpia(c)) for k, c in enumerate(campos) if ENC_LIC.search(limpia(c))]
    cands = [(k, h) for k, h in cands if not ENC_NO.search(h)]
    if not cands: return None
    pref = [k for k, h in cands if ENC_SI.search(h)]
    return pref[-1] if pref else cands[0][0]
SLUG_RE = re.compile(r'github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)')

# identificador principal de una celda anotada: el PRIMER token de licencia reconocible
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

oro = B.carga_oro(os.path.join('..','p182-entrada','adjudica182.tsv'), os.path.join('..','p183-oro','oro183.tsv'))
for i,l in enumerate(open('oro184.tsv',encoding='utf-8')):
    if i: f=l.rstrip('\n').split('\t'); oro[f[0]]=f[1]
import clasifica185f as _F
for _i,_l in enumerate(open(os.path.join('..','p186-oro','oro186.tsv'),encoding='utf-8')):
    if _i:
        _f=_l.rstrip('\n').split('\t')
        if len(_f)>=2: oro[_f[0]]=_f[1]
ver = {s: _F.clasifica(B.cuerpo(s))[0] for s in oro if B.cuerpo(s) is not None}

res, sin_ident = [], []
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
            col = elige_col(campos, limpia); continue
        m = SLUG_RE.search(s)
        if not m: continue
        slug = m.group(1).rstrip('.)')
        if slug not in ver or col is None or col >= len(campos): continue
        celda = limpia(campos[col])
        mi = IDENT.search(celda)
        if not mi:
            sin_ident.append((rel, i+1, slug, celda)); continue
        pub = normaliza(mi.group(1)); nue = normaliza(ver[slug])
        if pub == nue: clase = 'IGUAL'
        elif M.refina(nue, pub): clase = 'F_MAS_PRECISO'
        elif M.refina(pub, nue): clase = 'F_MAS_BASTO'
        else:
            fp,ep,_ = M.parse(pub); fn_,en,_ = M.parse(nue)
            clase = 'FAMILIA_DISTINTA' if fp != fn_ else 'F_MAS_BASTO'
        res.append((rel, i+1, slug, pub, nue, clase, celda[:70]))

cnt = collections.Counter(r[5] for r in res)
print('=== 187 POBLACION -- brazo F + oro186 contra las celdas PUBLICADAS ===')
print(f'  celdas con columna de licencia Y identificador extraible : {len(res)}')
print(f'  celdas sin identificador reconocible (no se tocan)       : {len(sin_ident)}')
print()
for k in ('IGUAL','F_MAS_PRECISO','F_MAS_BASTO','FAMILIA_DISTINTA'):
    print(f'    {k:17}: {cnt[k]:4}  ({100*cnt[k]/len(res):4.1f} %)')
print()
print(f'  >>> 184-P1 sello: de las celdas que CAMBIEN, REFINAMIENTO > MEJORA')
cam = len(res) - cnt['IGUAL']
print(f'      celdas que cambian = {cam}   REFINAMIENTO(F_MAS_PRECISO) = {cnt["F_MAS_PRECISO"]}   '
      f'MEJORA(FAMILIA_DISTINTA) = {cnt["FAMILIA_DISTINTA"]}   DEGRADACION(F_MAS_BASTO) = {cnt["F_MAS_BASTO"]}')
print(f'      veredicto: ' + ('ACIERTO' if cnt['F_MAS_PRECISO'] > cnt['FAMILIA_DISTINTA'] else 'REFUTADA'))
print()
print('  --- F_MAS_BASTO: las celdas que el encargo habria DEGRADADO ---')
for r in [x for x in res if x[5]=='F_MAS_BASTO'][:18]:
    print(f'    {r[0]}:{r[1]}  {r[2]}:  {r[3]} -> {r[4]}')
print(f'    ... total {cnt["F_MAS_BASTO"]}')
print()
print('  --- FAMILIA_DISTINTA: desacuerdo real ---')
for r in [x for x in res if x[5]=='FAMILIA_DISTINTA'][:18]:
    print(f'    {r[0]}:{r[1]}  {r[2]}:  {r[3]} -> {r[4]}   | celda: {r[6]}')
print(f'    ... total {cnt["FAMILIA_DISTINTA"]}')
with open('cambios184.tsv','w',encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tslug\tpublicado_ident\tbrazo_E\tclase\tcelda\n')
    for r in res: fh.write('\t'.join(map(str,r))+'\n')

