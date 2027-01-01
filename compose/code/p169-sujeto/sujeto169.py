#!/usr/bin/env python3
# 169-P2: canal 3 del piso de salud = el SUJETO (de 168-D3).
# "Cocoapods is no longer supported" marco como muerto un proyecto VIVO de 871*.
import re, os, json
VOCAB = [r'不在维护', r'no longer maintained', r'unmaintained', r'deprecated',
         r'\barchived\b', r'sin mantenimiento', r'não é mais mantido',
         r'\bEOL\b', r'not maintained', r'no longer actively', r'abandoned',
         r'discontinued', r'no longer supported', r'not actively maintained']
# 168-D5: los terminos CORTOS llevan \b obligatorio (eol casa Seoul, Napoleon, neolithic)
NO_PROYECTO = ['cocoapods','carthage','bower','npm','pip','homebrew','swift package manager',
               'python 2','python2','node 1','ubuntu','centos','windows','macos','ios ',
               'oslog','legacy branch','this branch','the old api','v1 api','api v1',
               'travis','appveyor','jenkins','docker hub','heroku','internet explorer']
SI_PROYECTO = ['this repo','this repository','this project','this package','this library',
               'this dataset','this tool','this module','this action','this plugin',
               'the project','the repository','this gem','este repositorio','este proyecto']
def frases(t):
    return re.split(r'(?<=[.!?])\s+|\n\n|\r\n\r\n|(?<=\])\s*\n', t)
res=[]
for line in open('readmes169.tsv'):
    slug, donde, _ = line.rstrip('\n').split('\t')
    safe = slug.replace('/','_')
    raw = open(f'readmes/{safe}','rb').read().decode('utf-8','replace')
    cab = raw[:400]                       # primeros 400 B, como la 168
    plano = re.sub(r'\s+',' ',cab)
    hit=None
    for v in VOCAB:
        m = re.search(v, plano, re.I)
        if not m: continue
        # frase que contiene la coincidencia
        fr = next((f for f in frases(plano) if re.search(v,f,re.I)), plano)
        ini = fr[:m.start()-plano.find(fr)] if plano.find(fr)>=0 else fr
        sujeto_malo = next((s for s in NO_PROYECTO if s in fr.lower()[:max(len(ini),60)]), None)
        sujeto_bueno = next((s for s in SI_PROYECTO if s in fr.lower()), None)
        # regla "see ... below" = nota de changelog, no aviso de fin de vida
        changelog = bool(re.search(r'see .{0,30}(below|changelog|migration)', fr, re.I))
        if sujeto_malo and not sujeto_bueno: veredicto='DESCARTADO_SUJETO'
        elif changelog and not sujeto_bueno: veredicto='DESCARTADO_CHANGELOG'
        elif sujeto_bueno: veredicto='MARCADO'
        else: veredicto='MARCADO_SIN_SUJETO_EXPLICITO'
        hit=dict(slug=slug,termino=m.group(0),frase=fr.strip()[:190],
                 sujeto_malo=sujeto_malo,sujeto_bueno=sujeto_bueno,veredicto=veredicto)
        break
    if hit: res.append(hit)
json.dump(res,open('sujeto169.json','w'),ensure_ascii=False,indent=1)
print(f'Ficheros barridos: 50 | con coincidencia de vocabulario: {len(res)}\n')
for h in res:
    print(f"[{h['veredicto']}] {h['slug']}  <<{h['termino']}>>")
    print(f"   sujeto_malo={h['sujeto_malo']} sujeto_bueno={h['sujeto_bueno']}")
    print(f"   {h['frase']}\n")
