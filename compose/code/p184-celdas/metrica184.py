#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 184 -- 184-P4. UNA metrica con JERARQUIA DE ESPECIFICIDAD, y el re-puntaje A-E.

La 183 tuvo que publicar DOS metricas porque la de igualdad exacta CASTIGA que el brazo
sea mas preciso que el oro (`Patron 456`). Su metrica 2 era un parche con dos limites:
  - solo disparaba si `g.startswith('CC-')`  => CC0, MPL, GPL quedaban fuera;
  - se apoyaba en `v.startswith(g + '-')`, que es una prueba de CADENA, no de LICENCIA,
    y por eso admite `CC-BY` -> `CC-BY-NC`, que NO es mas preciso: es OTRA licencia.

Aqui la relacion se define sobre la ESTRUCTURA del identificador, no sobre la cadena:

    (familia, elementos, version)

  v REFINA a g   <=>   familia(v) == familia(g)
                   AND elementos(v) == elementos(g)     <-- anadir NC/SA/ND NO es refinar
                   AND version(g) is None
                   AND version(v) is not None

Anadir o quitar un ELEMENTO cambia lo que se puede hacer con el codigo, asi que nunca es
un refinamiento; anadir la VERSION a un oro que no la tiene si lo es.
"""
import re

ELEMS = ('BY', 'NC', 'SA', 'ND')

def parse(ident):
    """'CC-BY-NC-SA-4.0' -> ('CC', ('BY','NC','SA'), '4.0');  'CC0' -> ('CC0', (), None)"""
    if not ident:
        return (None, (), None)
    s = ident.strip()
    m = re.search(r'-((?:\d+\.\d+|\d+))(?:-[A-Za-z]+)?$', s)
    ver = m.group(1) if m else None
    cuerpo = s[:m.start()] if m else s
    partes = cuerpo.split('-')
    fam = partes[0]
    elems = tuple(p.upper() for p in partes[1:] if p.upper() in ELEMS)
    resto = tuple(p for p in partes[1:] if p.upper() not in ELEMS)
    return (fam + ('-' + '-'.join(resto) if resto else ''), elems, ver)

def refina(v, g):
    fv, ev, vv = parse(v)
    fg, eg, vg = parse(g)
    return (v != g and fv == fg and ev == eg and vg is None and vv is not None)

def acierta(v, g):
    """LA metrica: igualdad, o refinamiento de especificidad."""
    return v == g or refina(v, g)
