#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 188 -- celdas188g.py: EDICION de celdas187f.py (187-D1: se EDITA, no se reescribe
el recorrido). Se anade UNA clase, `VERSION_NO_EN_EL_CUERPO`, que se decide LEYENDO EL
CUERPO y no la celda, porque `187-D6` mostro que la taxonomia de 4 clases archiva como
REFINAMIENTO lo que es una VERSION FABRICADA por el brazo.

Regla de la clase nueva, escrita antes de correrla:
  si el identificador que emite el brazo lleva version X.Y, y el CUERPO no contiene
  ni `X.Y` ni `version X` (con frontera de palabra, `187-D4`), la version NO ESTA EN EL
  CUERPO: el brazo la ha anadido.
Se aplica a TODA celda, sea IGUAL o no, porque la pregunta que `187-P1` dejo abierta es
cuantas `IGUAL` coinciden porque celda y brazo comparten el MISMO error.

Original 187: IDENTICO a celdas184c.py con UNA variable cambiada:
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


# --- 188-P2: la clase nueva, decidida LEYENDO EL CUERPO -----------------------------
VER_RE = re.compile(r'-(\d)\.(\d)$')
# 🔴 `188-D2`: la PRIMERA version de esta regla probaba TRES grafias (`X.Y`,
# `version X`, `Version X`) y marco 4 celdas -- 2 de ellas `wiedehopf/readsb`,
# cuyo cuerpo dice **`GPL, v3 or any later version`**. `v3` es una CUARTA grafia
# de la version, y la regla la leyo como AUSENCIA. Es `89-D9` por sexta vez en
# esta KB: una sonda estrecha no mide ausencia, mide su propio vocabulario.
# Las grafias se prueban EN ORDEN y se DEVUELVE CUAL caso, para que el resultado
# sea auditable y no una sola palabra.
GRAFIAS = [
    ('X.Y',        r'(?<![\d.])%(may)s\.%(men)s(?![\d.])'),
    ('version X',  r'(?i)versi[oó]ne?s?\s+%(may)s(?![\d.])'),
    ('vX',         r'(?i)(?:^|[^a-z0-9])v\.?\s?%(may)s(?![\d.])'),
    ('FAMv X',     r'(?i)(?:gpl|agpl|lgpl|mpl|epl|eupl|osl|afl|cddl|cc|apache)[-\s]?v?%(may)s(?![\d.])'),
    ('X only/later', r'(?i)\b%(may)s\s+(?:or\s+(?:any\s+)?later|only)\b'),
]
def version_en_cuerpo(ident, cuerpo, detalle=None):
    """None si el identificador no lleva version; True/False si la lleva.
    `detalle` (lista opcional) recibe el nombre de la grafia que caso."""
    m = VER_RE.search(ident or '')
    if not m or cuerpo is None: return None
    d = {'may': m.group(1), 'men': m.group(2)}
    for nombre, pat in GRAFIAS:
        if re.search(pat % d, cuerpo):
            if detalle is not None: detalle.append(nombre)
            return True
    if detalle is not None: detalle.append('NINGUNA')
    return False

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
        _det = []
        ven = version_en_cuerpo(nue, B.cuerpo(slug), _det)
        clase2 = 'VERSION_NO_EN_EL_CUERPO' if ven is False else clase
        res.append((rel, i+1, slug, pub, nue, clase, celda[:70], clase2, ven, (_det[0] if _det else '')))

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
print()
print('=== 188-P2 -- LA CLASE `VERSION_NO_EN_EL_CUERPO`, DECIDIDA LEYENDO EL CUERPO ===')
marcadas = [r for r in res if r[7] == 'VERSION_NO_EN_EL_CUERPO']
print('  celdas marcadas                      :', len(marcadas))
print('  de ellas, hoy F_MAS_PRECISO          :', sum(1 for r in marcadas if r[5]=='F_MAS_PRECISO'))
print('  de ellas, hoy IGUAL (error COMPARTIDO):', sum(1 for r in marcadas if r[5]=='IGUAL'))
print('  de ellas, otras clases               :', sum(1 for r in marcadas if r[5] not in ('IGUAL','F_MAS_PRECISO')))
print()
for r in marcadas:
    print('    %-34s:%-6s %-34s celda=%-12s brazo=%-10s (hoy %s)' % (r[0], r[1], r[2], r[3], r[4], r[5]))
print()
pre = [r for r in res if r[5]=='F_MAS_PRECISO']
print('  --- las 2 F_MAS_PRECISO, marcada o no ---')
for r in pre:
    print('    %-34s %-12s -> %-12s  version_en_cuerpo=%s' % (r[2], r[3], r[4], r[8]))
print()
print('  COTA 188-P2: ACIERTO si marcadas == las 2 F_MAS_PRECISO y 0 de las IGUAL')
ok = (len(marcadas) == 2 and all(r[5]=='F_MAS_PRECISO' for r in marcadas)
      and sum(1 for r in marcadas if r[5]=='IGUAL') == 0)
print('  VEREDICTO:', 'ACIERTO' if ok else 'REFUTADA')
print()
print('  --- las IGUAL cuyo identificador LLEVA version (poblacion de riesgo) ---')
riesgo = [r for r in res if r[5]=='IGUAL' and r[8] is not None]
print('     IGUAL con version en el identificador:', len(riesgo),
      '  de ellas con la version EN el cuerpo:', sum(1 for r in riesgo if r[8]))
from collections import Counter as _C
print('  --- reparto de GRAFIAS que casaron en las IGUAL con version ---')
for k, v in _C(r[9] for r in riesgo).most_common():
    print('       %-14s %s' % (k, v))
print('  --- IGUAL sin cuerpo legible (no evaluables) ---')
print('     ', sum(1 for r in res if r[5]=='IGUAL' and r[8] is None and VER_RE.search(r[4] or '')))

with open('cambios188.tsv','w',encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tslug\tpublicado_ident\tbrazo_F\tclase\tcelda\tclase188\tversion_en_cuerpo\n')
    for r in res: fh.write('\t'.join(map(str,r))+'\n')

