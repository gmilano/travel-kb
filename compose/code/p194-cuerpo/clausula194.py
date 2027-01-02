#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-P3` (nominacion 5 de la 193). CERO RED.

El resolver se copia LITERAL de `compose/code/p169-cabecera/lector_cabecera169_v2.py`.
NO se toca el canal CABECERA (= la linea base, `192-D6`); lo unico que hace esta pasada es
CORRERLO sobre los 86 cuerpos sin titulo en vez de sobre las 50 filas de `filas50.txt`.
Comparado LINEA A LINEA con el original antes de leer el veredicto (`193-D5`): ver diff_clausula194.txt
"""
import os, re, subprocess, collections, sys
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

# ================= COPIA LITERAL de lector_cabecera169_v2.py =================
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
    # 3. INCORPORA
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
# ================= FIN DE LA COPIA LITERAL =================

# ---- CONTROLES EN LA MISMA CORRIDA (189-D1). El positivo se VERIFICA antes (Patron 488). ----
pob_todos = [l.rstrip('\n').split('\t') for l in open('compose/code/p194-cuerpo/poblacion194.tsv')]
ruta = {s: p for s, n, p in pob_todos}
ctl_pos = None
for s, n, p in pob_todos:
    f, c, nota = resolver(p)
    if c == 'CABECERA' and f == 'MIT':
        ctl_pos = (s, p, f, c); break
print("== CONTROLES (misma corrida) ==")
assert ctl_pos, "CONTROL POSITIVO NO ENCONTRADO -- abortado"
print(f"positivo  {ctl_pos[0]:45s} -> {ctl_pos[2]} por {ctl_pos[3]}  (debe ser CABECERA, NO CLAUSULA)")
import tempfile
with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as tf:
    tf.write("Copyright (c) 2027 Nadie. Este fichero no otorga nada y no se titula.\n")
    neg = tf.name
fn, cn, _ = resolver(neg)
print(f"negativo  (cuerpo sin clausula ni titulo)      -> {fn} por {cn}  (debe ser NO_RESUELVE)")
assert ctl_pos[3] == 'CABECERA' and fn == 'NO_RESUELVE', "CONTROL ROTO -- abortado"
os.unlink(neg)
print("controles OK\n")

# ---- LA MEDIDA: los 86 sin titulo ----
sin_titulo = [l.rstrip('\n').split('\t') for l in open('compose/code/p194-cuerpo/sin_titulo194.tsv')]
print(f"== 194-P3: canal CLAUSULA sobre los {len(sin_titulo)} cuerpos sin titulo ==")
canal = collections.Counter(); fam = collections.Counter()
resueltos = []
with open('compose/code/p194-cuerpo/clausula194.tsv','w') as out:
    out.write("slug\tfamilia\tcanal\tnota\tbytes\n")
    for slug, path, nb in sin_titulo:
        f, c, nota = resolver(path)
        canal[c] += 1
        out.write(f"{slug}\t{f}\t{c}\t{nota}\t{nb}\n")
        if c == 'CLAUSULA':
            resueltos.append((slug, f, nb)); fam[f] += 1

print("\ncanal de salida:")
for k, v in canal.most_common(): print(f"  {k:22s} {v}")
print(f"\n>>> 194-P3 NUMERO QUE PUNTUA (resueltos por CLAUSULA) = {len(resueltos)}")
print("desglose por familia resuelta:")
for k, v in fam.most_common():
    pc = 100.0*v/len(resueltos) if resueltos else 0
    print(f"  {k:16s} {v:3d}  ({pc:.1f} % de los resueltos)")
print("\nlos resueltos, uno a uno:")
for s, f, nb in resueltos: print(f"  {s:50s} {f:14s} {nb} B")
