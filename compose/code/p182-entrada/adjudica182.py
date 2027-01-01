#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""182-P1, segunda mitad: ADJUDICACION A MANO de las 46 filas en desacuerdo.
Cada veredicto de ADJ sale de LEER la cabecera del cuerpo integro, una por una
(89-D5 de retail / 178-D3: adjudicar, no proponer candidatos).
Clases nuevas que esta KB no tenia: FUENTE-DISPONIBLE y MULTI.
"""
import os, collections
D = os.path.dirname(os.path.abspath(__file__))

# slug -> (familia adjudicada a mano, nota)
ADJ = {
 '0lucamarangon-qhse/green-claims-it': ('MULTI', 'MIT para scripts/, otra para el resto (italiano)'),
 'Abrechen2/TravStats': ('AGPL-3.0', 'Affero x19 => concesion AGPL real, no referencia cruzada'),
 'CIA-Oceanix/GeoTrackNet': ('MULTI', 'SPDX (MIT OR CECILL-C)'),
 'CarregaErvilhas/nap-dashboard': ('PolyForm-NC', 'SPDX PolyForm-Noncommercial-1.0.0'),
 'EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer': ('GPL-3.0', 'SPDX GPL-3.0-only EN CABECERA'),
 'HL7/davinci-pas': ('HL7-FHIR', 'licencia FHIR de HL7, no es aviso suelto'),
 'HL7/fhir-ips': ('HL7-FHIR', 'licencia FHIR de HL7, no es aviso suelto'),
 'Jxck-S/plane-notify': ('FUENTE-DISPONIBLE', 'Plane Notify Source-Available License 1.0'),
 'MikkoParkkola/trvl': ('PolyForm-NC', 'titulo canonico en cabecera'),
 'NOAA-EMC/NCEPLIBS-bufr': ('LGPL', 'aviso NOAA + LGPL'),
 'NOAA-MDL/iwxxm-us-modelling': ('USGov-PD', '17 USC 105, obra de empleado federal'),
 'OpenTripPlanner/OpenTripPlanner': ('MULTI', 'LGPL-3.0 + Apache-2.0 + LGPL-2.1 EN EL MISMO FICHERO'),
 'SauloCruz/TipPool': ('FUENTE-DISPONIBLE', 'Elastic License 2.0'),
 'SebAlbert/osm2railML': ('GPL-3.0', 'GPL v3 reproducida'),
 'TaskarCenterAtUW/AccessMap': ('GPL-3.0', 'aviso GPL v3'),
 'backmarket-oss/dac7': ('MULTI', '## Licenses, tooling vs resto'),
 'efphe/ZaK': ('GPL-3.0', 'pure GPL3 license'),
 'entur/osm-to-netex': ('EUPL', 'EUPL v1.2 en cabecera; el AGPL del apendice es COMPATIBILIDAD'),
 'gpgoodman/ridb-normalizer': ('SIN-CONCESION', 'demonstration and educational purposes only: no concede nada'),
 'hsdn/metar-taf': ('GPL-3.0', 'aviso GPL v3'),
 'hyperknot/openfreemap': ('MULTI', '## Licenses: MIT el proyecto, otras los datos'),
 'ianTPE/tetra-unfold': ('FUENTE-DISPONIBLE', 'uso comercial excluido, licencia comercial aparte'),
 'interline-io/transitland-lib': ('MULTI', 'dual license model, declarado en cabecera'),
 'kish210/airload': ('PROPIETARIA', 'End User Licence, all rights reserved'),
 'legalize-dev/legalize-eu': ('MIT', 'MIT para software/pipeline'),
 'lexifina/european-union-law': ('CC0-1.0', 'textos dedicados al dominio publico CC0 1.0'),
 'majidkabir/Carbonara': ('PolyForm-NC', 'titulo canonico en cabecera'),
 'majidkabir/Sootcase': ('PolyForm-NC', 'titulo canonico en cabecera'),
 'mater1996/travel-planning': ('PolyForm-NC', 'titulo canonico en cabecera'),
 'meleknurb/agentic-trip-planner': ('PROPIETARIA', 'all rights reserved, portfolio purposes only'),
 'mgoberfield/GIFTs': ('GPL-3.0', 'aviso GPL v3'),
 'n8n-io/n8n': ('FUENTE-DISPONIBLE', 'Sustainable Use License de n8n'),
 'nick-knowles/NeTEx-XML': ('GPL-3.0', 'copyright CEN + GPL v3'),
 'odoo/odoo': ('LGPL', 'LGPL v3; el GPL v3 que cita es el texto que la LGPL INCORPORA'),
 'openimis/openimis-be_py': ('ACUERDO-CLICK', 'users must agree to the following terms'),
 'openimis/openimis-dist_dkr': ('ACUERDO-CLICK', 'users must agree to the following terms'),
 'openmrs/openmrs-core': ('MPL-2.0', 'MPL 2.0 en cabecera; el SPDX posterior no manda'),
 'opentripplanner/OpenTripPlanner': ('MULTI', 'DUPLICADO por caja de OpenTripPlanner/OpenTripPlanner'),
 'sfomuseum/go-bcbp-wasm': ('BSD', 'all rights reserved es el PREAMBULO BSD (89-D3)'),
 'sfomuseum/go-bcbp': ('BSD', 'all rights reserved es el PREAMBULO BSD (89-D3)'),
 'swlines/CIFReader': ('POR-FICHERO', 'GPL v3 salvo los ficheros listados'),
 'tsegers/opendeco': ('MIT-0', 'MIT No Attribution; el SPDX posterior no manda'),
 'visa/trusted-agent-protocol': ('ACUERDO-CLICK', 'acuerdo de click a un contrato externo'),
 'w3c/baggage': ('MULTI', 'W3C Software and Document para Reports + W3C 3-clause BSD para tests'),
 'wiedehopf/readsb': ('GPL-3.0', 'GPL v3 or any later version'),
 'wiedehopf/tar1090': ('GPL-2.0', 'GPL v2 or later, titulo Version 2'),
}

rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(D, 'brazos182.tsv'), encoding='utf-8')][1:]
ac = collections.Counter(); tot = 0
fallos = collections.defaultdict(list)
for r in rows:
    slug, oro, a, b, c = r[0], r[2], r[3], r[4], r[5]
    if slug not in ADJ:
        continue
    v = ADJ[slug][0]
    tot += 1
    for nom, val in (('oro_181', oro), ('A_orig_integro', a), ('B_arregl_prefijo', b), ('C_arregl_integro', c)):
        if val == v:
            ac[nom] += 1
        else:
            fallos[nom].append((slug, val, v))

print('== ADJUDICACION A MANO -- %d filas en desacuerdo, cada una leida en cabecera ==' % tot)
print()
for nom in ('oro_181', 'A_orig_integro', 'B_arregl_prefijo', 'C_arregl_integro'):
    print('  %-20s acierta %2d de %d  (%4.1f %%)' % (nom, ac[nom], tot, 100.0*ac[nom]/tot))
print()
print('== CLASES QUE NINGUN CLASIFICADOR DE ESTA KB TIENE ==')
cl = collections.Counter(v for v, _ in ADJ.values())
for k, v in cl.most_common():
    print('  %-20s %2d' % (k, v))
print()
print('== REGRESIONES del brazo A (cambio la celda y la EMPEORO) ==')
for slug, val, v in fallos['A_orig_integro']:
    oro = [r[2] for r in rows if r[0] == slug][0]
    if oro == v and val != v:
        print('  %-46s oro %-12s (CORRECTO) -> A %-12s  | %s' % (slug, oro, val, ADJ[slug][1]))
print()
print('== REGRESIONES del brazo C (mi clasificador, sobre cuerpo integro) ==')
for slug, val, v in fallos['C_arregl_integro']:
    oro = [r[2] for r in rows if r[0] == slug][0]
    if oro == v and val != v:
        print('  %-46s oro %-12s (CORRECTO) -> C %-12s  | %s' % (slug, oro, val, ADJ[slug][1]))

with open(os.path.join(D, 'adjudica182.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('slug\tadjudicado_a_mano\toro_181\tA\tB\tC\tnota\n')
    for r in rows:
        if r[0] in ADJ:
            fh.write('\t'.join([r[0], ADJ[r[0]][0], r[2], r[3], r[4], r[5], ADJ[r[0]][1]]) + '\n')
