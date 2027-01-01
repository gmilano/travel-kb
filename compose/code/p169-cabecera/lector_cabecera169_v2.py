#!/usr/bin/env python3
# Lector v2 (169-P1 / Receta P169-1). Orden CORRECTO, medido en la 169:
#   0. PUNTERO     un 200 no es una concesion: 44 B que dicen "see COPYING" no otorgan nada
#   1. CABECERA    la familia NOMBRADA en los primeros 400 B gana (168-D1, EUPL vs su apendice)
#   2. CLAUSULA    la concesion SIN TITULO solo se resuelve por su clausula operativa
#   3. INCORPORA   un texto que INCORPORA codigo ajeno cita otras licencias: no casar subcadenas
import re, os
TITULOS = [
 (r'european union public licence','EUPL'),(r'gnu affero general public license','AGPL'),
 (r'gnu lesser general public license','LGPL'),(r'gnu general public license','GPL'),
 (r'mozilla public license','MPL'),(r'eclipse public license','EPL'),
 (r'apache license','Apache'),(r'\bmit license\b','MIT'),(r'\bisc license\b','ISC'),
 (r'open software license','OSL'),(r'academic free license','AFL'),
 (r'\bthe unlicense\b','Unlicense'),(r'creative commons','CC'),(r'polyform','PolyForm'),
 (r'w3c software and document license','W3C'),(r'boost software license','BSL'),
]
CL_MIT  = 'permission is hereby granted, free of charge'
CL_ATR  = 'above copyright notice and this permission notice shall be included'
CL_UNL  = 'free and unencumbered software released into the public domain'
CL_BSD  = 'redistribution and use in source and binary forms'
def plano(p):
    return re.sub(r'\s+',' ',open(p,'rb').read().decode('utf-8','replace')).strip()
def ver(t,f):
    if f=='Apache': return 'Apache-2.0' if 'version 2.0' in t else 'Apache-?'
    if f in ('GPL','AGPL','LGPL'):
        m=re.search(r'version (\d)',t); return f'{f}-{m.group(1)}.0' if m else f'{f}-?'
    if f=='MPL': return 'MPL-2.0' if '2.0' in t else 'MPL-?'
    if f=='EUPL':
        m=re.search(r'v\.? ?(\d\.\d)',t); return f'EUPL-{m.group(1)}' if m else 'EUPL-?'
    if f=='CC':
        m=re.search(r'attribution[ -]?(\d\.\d)',t)
        return f'CC-BY-{m.group(1)}' if m else 'CC-BY-?'
    return f
def resolver(path, prof=0):
    if not os.path.exists(path): return ('SIN_FICHERO','NINGUNO','')
    t = plano(path); low = t.lower(); cab = low[:400]
    # 0. PUNTERO
    if len(t) < 300 and re.search(r'(see|licensed by contributors under|license information)', low):
        destino = path + '__COPYING'
        if prof == 0 and os.path.exists(destino):
            f,c,n = resolver(destino, 1)
            return (f, 'PUNTERO->'+c, 'el fichero de 200 era un puntero de %d B' % len(t))
        for pat,fam in TITULOS:
            if re.search(pat,low): return (ver(low,fam),'PUNTERO_URL','puntero de %d B a una URL' % len(t))
        return ('PUNTERO_SIN_DESTINO','PUNTERO','%d B, no otorga nada' % len(t))
    # 3. INCORPORA: declara SU familia y luego cita las del codigo incorporado
    if re.search(r'(incorporates|individual source files)', low):
        for pat,fam in TITULOS:
            if re.search(pat, cab): return (ver(cab,fam),'CABECERA+INCORPORA','cita otras licencias')
        m = re.search(r'licensed under the (gpl|agpl|lgpl|mit|apache)[, ]+v?\.? ?(\d)', low)
        if m:
            f = m.group(1).upper(); f = 'Apache' if f=='APACHE' else f
            return (f'{f}-{m.group(2)}.0', 'PRIMERA_FRASE', 'texto que INCORPORA codigo ajeno')
    # 1. CABECERA
    for pat,fam in TITULOS:
        if re.search(pat, cab):
            if fam=='MIT':
                return ('MIT' if CL_ATR in low else 'MIT-0'),'CABECERA',('atribucion' if CL_ATR in low else 'SIN atribucion')
            return ver(cab,fam),'CABECERA',''
    # 2. CLAUSULA (concesion SIN TITULO)
    if CL_UNL in low: return 'Unlicense','CLAUSULA','sin titulo'
    if CL_MIT in low:
        return ('MIT' if CL_ATR in low else 'MIT-0'),'CLAUSULA','sin titulo'
    if CL_BSD in low:
        return ('BSD-3-Clause' if 'neither the name' in low else 'BSD-2-Clause'),'CLAUSULA','sin titulo'
    for pat,fam in TITULOS:
        if re.search(pat,low): return ver(low,fam),'SUBCADENA_CUERPO','NO nombrada en cabecera'
    return 'NO_RESUELVE','NINGUNO',''
def norm(x):
    x=x.replace('**',''); x=re.sub(r'\(.*?\)',' ',x); x=re.sub(r'[`*]',' ',x)
    x=x.split('—')[0].split(',')[0].strip()
    return re.sub(r'-or-later$|-only$','',x).upper().strip()
def fam(x):
    m=re.match(r'([A-Z0-9]+)',norm(x)); return m.group(1) if m else norm(x)
pub=dict(l.rstrip('\n').split('\t') for l in open('publicado169.tsv'))
print('slug\tpublicado\tleido_v2\tcanal\tnota\tveredicto')
cnt={}
for slug in [l.strip() for l in open('filas50.txt') if l.strip()]:
    safe=slug.replace('/','_'); p=pub.get(slug,'?')
    f,c,n=resolver(f'cuerpos/{safe}')
    if f=='SIN_FICHERO': v='NO_COMPARABLE'
    elif p=='SIN_FILA_DE_TABLA': v='SIN_FILA'
    elif f in ('NO_RESUELVE','PUNTERO_SIN_DESTINO'): v='NO_RESUELVE'
    elif fam(p)==fam(f) or norm(p)==norm(f): v='IGUAL'
    else: v='CAMBIA'
    cnt[v]=cnt.get(v,0)+1; cnt['canal:'+c]=cnt.get('canal:'+c,0)+1
    print(f'{slug}\t{p}\t{f}\t{c}\t{n}\t{v}')
import sys
for k in sorted(cnt): print(f'# {k}\t{cnt[k]}', file=sys.stderr)
