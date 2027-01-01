#!/usr/bin/env python3
# Lector de concesiones CABECERA-PRIMERO (169-P1, de 168-D1).
# La 168 publico AGPL donde el fichero dice EUPL-1.2 porque el apendice de
# compatibilidad de la EUPL ENUMERA GPL/AGPL/LGPL/MPL/EPL y el lector casaba
# por subcadena. Aqui la familia NOMBRADA EN LA CABECERA gana siempre.
import re, sys, os

# Orden importa: Affero y Lesser ANTES que GPL a secas; EUPL antes que nada.
TITULOS = [
 (r'european union public licence',            'EUPL'),
 (r'gnu affero general public license',        'AGPL'),
 (r'gnu lesser general public license',        'LGPL'),
 (r'gnu general public license',               'GPL'),
 (r'mozilla public license',                   'MPL'),
 (r'eclipse public license',                   'EPL'),
 (r'apache license',                           'Apache'),
 (r'\bmit license\b',                          'MIT'),
 (r'\bisc license\b',                          'ISC'),
 (r'open software license',                    'OSL'),
 (r'academic free license',                    'AFL'),
 (r'\bthe unlicense\b',                        'Unlicense'),
 (r'creative commons',                         'CC'),
 (r'polyform',                                 'PolyForm'),
 (r'bsd (2|3|two|three)[- ]clause',            'BSD'),
 (r'boost software license',                   'BSL'),
]
def version(txt, fam):
    if fam in ('Apache',):
        if re.search(r'version 2\.0', txt): return 'Apache-2.0'
        return 'Apache-?'
    if fam in ('GPL','AGPL','LGPL'):
        m = re.search(r'version (\d)', txt)
        return f'{fam}-{m.group(1)}.0' if m else f'{fam}-?'
    if fam == 'MPL':
        return 'MPL-2.0' if '2.0' in txt else 'MPL-?'
    if fam == 'EPL':
        m = re.search(r'v?(\d\.\d)', txt)
        return f'EPL-{m.group(1)}' if m else 'EPL-?'
    if fam == 'EUPL':
        m = re.search(r'v\.? ?(\d\.\d)', txt)
        return f'EUPL-{m.group(1)}' if m else 'EUPL-?'
    if fam == 'OSL': return 'OSL-3.0' if '3.0' in txt else 'OSL-?'
    if fam == 'AFL': return 'AFL-3.0' if '3.0' in txt else 'AFL-?'
    return fam

def resolver(path):
    raw = open(path, 'rb').read().decode('utf-8', 'replace')
    # 168-D4: normalizar el salto de linea SIEMPRE antes de buscar una frase.
    plano = re.sub(r'\s+', ' ', raw).strip()
    cabecera = plano[:400].lower()
    cuerpo = plano.lower()
    for pat, fam in TITULOS:
        if re.search(pat, cabecera):
            v = version(cabecera if fam != 'Apache' else cabecera, fam)
            # MIT != MIT-0: lo que distingue a MIT-0 es una AUSENCIA (167-D1)
            if fam == 'MIT':
                atrib = 'above copyright notice and this permission notice shall be included' in cuerpo
                return ('MIT' if atrib else 'MIT-0'), 'CABECERA', ('atribucion' if atrib else 'SIN atribucion')
            # BSD real se distingue por el numero de clausulas en el cuerpo
            return v, 'CABECERA', ''
    # Sin familia en la cabecera: BSD y otros que no se titulan
    if 'redistribution and use in source and binary forms' in cuerpo:
        n = 3 if 'neither the name' in cuerpo else 2
        return f'BSD-{n}-Clause', 'CUERPO', 'sin titulo, resuelto por clausulas'
    for pat, fam in TITULOS:
        if re.search(pat, cuerpo):
            return version(cuerpo, fam), 'SUBCADENA_CUERPO', 'NO nombrada en cabecera'
    return 'NO_RESUELVE', 'NINGUNO', ''

pub = dict(l.rstrip('\n').split('\t') for l in open('publicado169.tsv'))
sonda = {}
for l in open('sonda169.tsv'):
    s, donde, by = l.rstrip('\n').split('\t')
    sonda[s] = (donde, by)

print('slug\tpublicado\tleido_cabecera\tcanal\tnota\tfichero\tveredicto')
for slug in [l.strip() for l in open('filas50.txt') if l.strip()]:
    donde, by = sonda.get(slug, ('SIN_CONCESION','0'))
    p = pub.get(slug,'?').replace('*','').strip()
    if donde == 'SIN_CONCESION':
        print(f'{slug}\t{p}\tSIN_FICHERO\tNINGUNO\t\t-\tNO_COMPARABLE'); continue
    safe = slug.replace('/','_')  # 169-D1: tr '/' '__' mapea CARACTER a CARACTER, no produce doble _
    fam, canal, nota = resolver(f'cuerpos/{safe}')
    # normalizar para comparar: familia base
    def base(x):
        x = x.replace('**','').strip()
        m = re.match(r'([A-Za-z-]+?)(-[\d.]+)?(-Clause)?$', x)
        return (m.group(1) if m else x).upper().rstrip('-')
    ver = 'IGUAL' if base(p) == base(fam) else 'CAMBIA'
    print(f'{slug}\t{p}\t{fam}\t{canal}\t{nota}\t{donde}\t{ver}')
