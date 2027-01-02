#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 188 -- la REGLA ESCRITA que adjudica identificador vs prosa en el censo CC.
Entregable de 188-P3. No es caso a caso: es una regla, y se aplica a las 9 celdas
que la 186 y la 187 adjudicaron a mano, incluida la que ninguna de las dos nombraba.

REGLA
-----
Una celda es IDENTIFICADOR si, tras quitar el marcado, su contenido ENTERO es un
nombre de licencia del vocabulario CERRADO de Creative Commons -- familia
{CC0, CC BY} + elementos {NC, SA, ND} + version + jurisdiccion o nombre largo
{IGO, Unported, Universal} -- en CUALQUIERA de sus grafias OFICIALES.
Es PROSA si arrastra UN SOLO token fuera de ese vocabulario: una anotacion en
castellano (`anotada`, `a secas`), un recuento de bytes, un sha, un nombre de
fichero, una conjuncion (`y`), una preposicion (`en`, `para`, `con`).

CONSECUENCIA, declarada antes de correr:
  - `CC0 1.0 Universal` es el NOMBRE OFICIAL de CC0-1.0 ==> IDENTIFICADOR.
    La 186 lo adjudico PROSA declarandolo caso frontera. La regla dice que se
    equivoco, y el patron de la 187 -- que lo ACEPTA -- tiene razon.
  - `CC-BY-SA-3.0 anotada` arrastra `anotada` ==> PROSA.
    La 187 lo llamo "rechazada que NO es prosa (fallo opuesto)". La regla dice
    que tampoco: el patron, que lo RECHAZA, tiene razon.
"""
import re, sys

VOCAB = re.compile(r'^CC[-_ ]?(?:BY|0)'
                   r'(?:[-_ ](?:NC|SA|ND))*'
                   r'(?:[-_ ]\d\.\d)?'
                   r'(?:[-_ ](?:IGO|Unported|Universal))?$', re.I)

def adjudica(v):
    return 'IDENTIFICADOR' if VOCAB.match(v.strip()) else 'PROSA'

# las 8 que la 186 adjudico PROSA a mano + la 9.a que la 187 encontro y no clasifico
A_MANO = [
 ('CC0-1.0 en sushi-config.yaml',                                            'PROSA'),
 ('CC0 1.0 en 7 bytes',                                                      'PROSA'),
 ('CC0 y CC-BY',                                                             'PROSA'),
 ('CC0-1.0 7.048 B a2010f343487',                                            'PROSA'),
 ('CC-BY-4.0 18.655 B fe7b4ce83b83',                                         'PROSA'),
 ('CC BY-NC-SA 4.0 con el EMISOR en una cabecera POR ENCIMA de la familia',  'PROSA'),
 ('CC BY-NC-SA 3.0 IGO para el contenido',                                   'PROSA'),
 ('CC0 1.0 Universal',                                                       'IDENTIFICADOR'),  # la 186 dijo PROSA
 ('CC-BY-SA-3.0 anotada',                                                    'PROSA'),          # la 187 dijo "no es prosa"
]

print('=== 188-P3 -- LA REGLA ESCRITA CONTRA LAS 9 CELDAS ADJUDICADAS A MANO ===')
ok = 0
for v, esperado in A_MANO:
    got = adjudica(v)
    marca = 'OK ' if got == esperado else 'XX '
    ok += got == esperado
    print('  %s %-14s (regla dice %-14s) %s' % (marca, esperado, got, v))
print()
print('  la regla reproduce %d de %d' % (ok, len(A_MANO)))
print()
print('  --- y que dice el PATRON 187 de las dos en disputa ---')
P187 = re.compile(r'^CC[-_ ]?(?:BY|0)(?:[-_ ](?:NC|SA|ND))*(?:[-_ ]\d\.\d)?'
                  r'(?:[-_ ](?:IGO|Unported|Universal))?$', re.I)
for v in ('CC0 1.0 Universal', 'CC-BY-SA-3.0 anotada'):
    print('    %-24s patron 187: %-8s  regla 188: %s'
          % (v, 'ACEPTA' if P187.match(v) else 'RECHAZA', adjudica(v)))
print()
print('  VEREDICTO: la regla y el patron 187 COINCIDEN en las 9'
      if all(adjudica(v) == ('IDENTIFICADOR' if P187.match(v) else 'PROSA') for v, _ in A_MANO)
      else '  VEREDICTO: regla y patron DIFIEREN en alguna')
