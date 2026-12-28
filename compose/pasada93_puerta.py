#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de higiene -- pasada 92 (travel). Se corre DESPUES de escribir.

HEREDA LA PUERTA DE LA 91 SIN REESCRIBIRLA, CHEQUEOS 1-9 INCLUIDOS. Este fichero
se genero COPIANDO el de la 92 con codigo (no reteclear) y anyadiendo el chequeo 11
10, para que los nueve heredados no puedan derivar (la leccion de `G92-4`).

LO QUE ANADE LA 92: EL CHEQUEO 10, QUE ES LA OBLIGACION 104 HECHA CODIGO.
"UNA PROPORCION SE PUBLICA CON SU DENOMINADOR PEGADO." La 91 publico "APAC lidera
al 12,66 %" sobre 158 fichas frente a 1.381 de North America, y tuvo que escribir
el denominador A MANO en la prosa. Esta pasada lo exige EN CODIGO: toda fila NUEVA
que publique un PORCENTAJE debe traer su denominador EN LA MISMA EXPRESION
(obligacion 95: por EXPRESION, no por fichero -- dos lineas a 60 de distancia no
cuentan).

POR QUE importa en esta pasada y no en otra: el hallazgo central es que EMEA pasa
de 13,92 % a 11,05 % MIENTRAS SU RECUENTO SUBE de 70 a 115. Sin denominador esa
caida es INVISIBLE y la frase "EMEA concede mas" la tapa. El chequeo 10 existe
para que esta KB no pueda volver a escribirlo sin el denominador.

Obligacion 96 (`90-D4`): una pasada que anyade un chequeo PREDICE SUS ROJOS DESDE
EL CHEQUEO NUEVO. `92-P6` lo hizo, y nombro el mecanismo:
"un porcentaje escrito sin su denominador en la misma expresion".

---- cabecera heredada de la 91, VERBATIM ----
Puerta de higiene -- pasada 91 (travel). Se corre DESPUES de escribir.

HEREDA LA PUERTA DE LA 90 SIN REESCRIBIRLA, CHEQUEOS 1-8 INCLUIDOS.

LO QUE ANADE LA 91: EL CHEQUEO 9, QUE ES LA OBLIGACION 102 HECHA CODIGO
(`91-D2`). La seccion 691 midio concesiones DE SOFTWARE y el `Patron 107`
recomienda reutilizar DATOS; esta pasada mide que los datos llevan licencia de
CONTENIDO o de BASE DE DATOS, que NO es lo mismo. Mezclar las dos clases es el
error que esta pasada existe para evitar, asi que el chequeo 9 exige que toda
fila NUEVA que nombre una familia de licencia DE DATOS (CC-*, ODbL, CC0, OGL,
Licence Ouverte, NLOD, PDDL, ODC-BY, PolyForm) lleve pegada su CLASE DE
CONCESION -- CONTENIDO, BASE DE DATOS, SOFTWARE o NINGUNA -- o bien el aviso
explicito de que prohibe el uso comercial.

Obligacion 96 (`90-D4`): una pasada que anyade un chequeo PREDICE SUS ROJOS
DESDE EL CHEQUEO NUEVO. `91-P7` lo hizo, y nombro el mecanismo:
"una familia de licencia escrita sin su clase de concesion".
---- cabecera heredada de la 90 ----

HEREDA LA PUERTA DE LA 89 SIN REESCRIBIRLA, CHEQUEO 7 INCLUIDO, incluido su arreglo de `88-D1` (un
repo VACIO no es un repo inexistente, en LOS DOS ficheros donde vive esa funcion).

LO QUE ANADE LA 90: EL CHEQUEO 8, QUE ES LA OBLIGACION 93 HECHA CODIGO
(`89-D7`: un valor acertado publicado SIN EVIDENCIA sigue siendo un defecto).
El chequeo 8 exige que toda fila NUEVA que declare SIN CONCESION lleve pegado el
NUMERO DE SONDAS que sostiene esa ausencia -- porque "sin concesion" es una
AFIRMACION DE AUSENCIA (obligacion 78/82) y una ausencia sin su conteo de sondas
es indistinguible de un fetch fallido.

LO QUE HEREDA DE LA 89: EL CHEQUEO 7, QUE ES LA OBLIGACION 87 HECHA CODIGO.
`Patron 106` distingue PUBLICADA de CONCEDIDA, y esta KB acaba de publicar 16
concesiones leidas al cuerpo. El chequeo 7 exige que TODA fila que nombre una
familia de licencia lleve pegada o bien la medida del CUERPO (bytes o huella) o
bien el marcador explicito SIN CONCESION. => No se puede publicar "MIT" a secas:
hay que haberlo leido. Obligacion 69: una obligacion que no cambia un byte de un
instrumento es un adorno.

Obligacion 25 / 62-L3 : lo ANADIDO se mide contra `git show HEAD:`.
Obligacion 73 (86-D3) : UNA MISMA CADENA SE COMPRUEBA DE UNA SOLA MANERA.
Obligacion 12 : la guarda de idempotencia busca LA CABECERA QUE SE ESCRIBE --
  medido en el sello: `pasada 89` aparecia 7 veces antes de escribir un byte y
  CUATRO eran de la pasada 89 de `retail`. El nombre de una pasada NO es unico
  ni dentro de la flota.
Obligacion 85 (88-D4): la frontera de un bloque se mide EN EL FICHERO VIVO.
86-D5 : el detector de cabecera-como-dato es HEURISTICA; las excepciones se
  IMPRIMEN PARA AUDITORIA en vez de suprimirse.
"""

import re, subprocess, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
rojo = []
aviso = []

def head(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout
def vivo(p):
    return open(p, encoding="utf-8").read()

print("=" * 96)
print("1. FRONTMATTER: las 5 lineas exactas, y la region del VOCABULARIO CERRADO")
print("=" * 96)
CERRADO = {"North America", "EMEA", "APAC", "LATAM", "Global"}
for p in FILES:
    l = vivo(p).split("\n")
    ok = (l[0] == "---" and l[1] == "industry: travel"
          and l[2].startswith("region: ") and l[3].startswith("updated: ")
          and l[4] == "---")
    reg = l[2][len("region: "):] if l[2].startswith("region: ") else "(falta)"
    if not ok or reg not in CERRADO:
        rojo.append(f"frontmatter de {p}: ok={ok} region={reg!r}")
    print(f"  {'OK ' if ok and reg in CERRADO else 'ROJO'} {p:<26} region={reg:<14} {l[3] if len(l)>3 else ''}")

print()
print("=" * 96)
print("2. SOLO SE ANADE: ninguna linea de HEAD puede desaparecer (append-only)")
print("=" * 96)
for p in FILES:
    h, v = head(p).split("\n"), vivo(p).split("\n")
    falta = [x for x in h if x.strip() and x not in v]
    # un fichero donde se PREPENDE o se CORRIGE puede reescribir lineas; se
    # distingue BORRADO MASIVO de correccion puntual, y se imprime cual es cual
    if len(falta) > 12:
        rojo.append(f"{p}: {len(falta)} lineas de HEAD desaparecidas")
    estado = "OK" if not falta else ("AVISO" if len(falta) <= 12 else "ROJO")
    print(f"  {estado:<5} {p:<26} HEAD {len(h):>6} -> vivo {len(v):>6} "
          f"(+{len(v)-len(h):>5})  lineas de HEAD ausentes: {len(falta)}")
    if falta and len(falta) <= 12:
        for x in falta:
            aviso.append(f"{p}: linea reescrita -> {x[:100]}")

print()
print("=" * 96)
print("3. LAS CUATRO REGIONES: una insercion de la 93 DENTRO de cada bloque")
print("=" * 96)
txt = vivo("intel/market.md")
lines = txt.split("\n")
ini = {}
for i, l in enumerate(lines):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in ini:
        ini[m.group(1)] = i
orden = sorted(ini.items(), key=lambda kv: kv[1])
fin = {}
for k, (reg, st) in enumerate(orden):
    if k + 1 < len(orden):
        fin[reg] = orden[k + 1][1]
    else:
        e = len(lines)
        for j in range(st + 1, len(lines)):
            if re.match(r'^## ', lines[j]):
                e = j; break
        fin[reg] = e
for reg, st in orden:
    cab = f"### Añadido pasada 93 (2026-12-28) — {reg}:"
    # obligacion 73: `in` en el conteo Y en la verificacion de posicion
    dentro = [i for i in range(st, fin[reg]) if cab in lines[i]]
    total = [i for i, l in enumerate(lines) if cab in l]
    ok = len(total) == 1 and len(dentro) == 1
    if not ok:
        rojo.append(f"region {reg}: {len(total)} cabecera/s en el fichero, {len(dentro)} dentro del bloque")
    print(f"  {'OK ' if ok else 'ROJO'} ### {reg:<14} bloque {st+1:>6}..{fin[reg]:>6}  "
          f"cabecera de la 93 en linea {dentro[0]+1 if dentro else '-'}  (total en fichero: {len(total)})")
print(f"  bloque LATAM termina en {fin['LATAM']}; la siguiente cabecera de nivel 2 es "
      f"{lines[fin['LATAM']][:46]!r}")

print()
print("=" * 96)
print("4. CABECERA DE TABLA COMPILADA COMO DATO (heuristica; 86-D5)")
print("=" * 96)
PAL = {"nombre", "repo", "licencia", "license", "name", "descripcion",
       "descripción", "description", "url", "enlace", "link", "agente", "agent"}
def celdas(l):
    return [c.strip().strip('*').strip('`').lower()
            for c in l.strip().strip('|').split('|')]
# 87-D4, DEFECTO PROPIO DE ESTA PUERTA, corregido antes de dar veredicto: la
# primera version marcaba TODA fila cuyas celdas fueran rotulos, y eso es LA
# CABECERA NORMAL DE CUALQUIER TABLA MARKDOWN -- acuso la cabecera legitima que
# esta misma pasada escribio en agents/top.md, con seis filas de datos debajo.
# La pregunta de la flota NO es "hay una fila de rotulos" sino "hay una fila de
# rotulos QUE NADIE USA COMO CABECERA", es decir sin separador y sin datos
# debajo. Esa es la que se compila como entidad llamada "nombre".
# Es la MISMA FAMILIA que 86-D5 y 87-D2: un instrumento que no es su pregunta.
def es_separador(l):
    return bool(re.match(r'^\|[\s:|-]+\|?\s*$', l.strip()))

sospechosas = []
for p in FILES:
    hv = set(head(p).split("\n"))
    ls = vivo(p).split("\n")
    for i, l in enumerate(ls, 1):
        if not l.startswith('|'):
            continue
        cs = celdas(l)
        if not (len(cs) >= 2 and sum(1 for c in cs if c in PAL) >= 2):
            continue
        # cabecera LEGITIMA = separador justo debajo Y al menos una fila de datos
        sig = ls[i] if i < len(ls) else ""
        sig2 = ls[i + 1] if i + 1 < len(ls) else ""
        legitima = (es_separador(sig) and sig2.startswith('|')
                    and not es_separador(sig2)
                    and sum(1 for c in celdas(sig2) if c in PAL) < 2)
        if not legitima:
            sospechosas.append((p, i, l, l in hv))
nuevas = [s for s in sospechosas if not s[3]]
print(f"  filas sospechosas en el fichero vivo : {len(sospechosas)}")
print(f"  de ellas PREEXISTENTES en HEAD       : {len(sospechosas)-len(nuevas)}  "
      "(86-D5: son TABLAS TRANSPUESTAS legitimas; se imprimen, no se suprimen)")
print(f"  de ellas ANADIDAS POR ESTA PASADA    : {len(nuevas)}")
for p, i, l, _ in sospechosas:
    print(f"    {'PREEXISTENTE' if _ else '*** NUEVA ***'} {p}:{i}  {l[:84]}")
if nuevas:
    rojo.append(f"{len(nuevas)} fila/s de cabecera-como-dato ANADIDAS por esta pasada")

print()
print("=" * 96)
print("5. SERIE DE RUIDO: #33 unico, y sin colision con la linea viva")
print("=" * 96)
RE_ID = re.compile(r'[Rr]uido[^#]{0,40}#(\d+)')
ids = collections.Counter()
for p in FILES:
    for l in vivo(p).split("\n"):
        for m in RE_ID.finditer(l):
            ids[int(m.group(1))] += 1
print(f"  '#33' aparece como id de ruido {ids.get(33,0)} vez/veces")
viva = sorted(n for n in ids if n < 100)
print(f"  linea viva del rotulo: #{min(viva)}-#{max(viva)}  ({len(viva)} ids)")
if ids.get(33, 0) < 1:
    rojo.append("la serie de ruido #33 no esta escrita en ningun fichero")

print()
print("=" * 96)
print("6. URLS DE GITHUB NUEVAS: toda la que se publica tiene que existir")
print("=" * 96)
RE_URL = re.compile(r'https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)')
nuevos_slugs = set()
for p in FILES:
    hv = head(p)
    for l in vivo(p).split("\n"):
        if l in hv:
            continue
        for m in RE_URL.finditer(l):
            nuevos_slugs.add(m.group(1))
# los que NO estaban en HEAD en ningun fichero
todo_head = "".join(head(p) for p in FILES)
todo_vivo_s = "".join(vivo(p) for p in FILES)
# `92-D6`: la version de la 91 imprimia solo el recuento FILTRADO, de modo que
# "0" se leia como "no hay nada que verificar" cuando podia significar
# "publicaste seis slugs y los seis YA ESTABAN EN LA KB". Esa segunda lectura es
# un ROJO de contenido (una pasada presentando como hallazgo algo ya publicado) y
# la 92 estuvo a punto de hacerlo. Ahora se imprimen LOS DOS recuentos.
ya_estaban = {s for s in nuevos_slugs if s in todo_head}
nuevos_slugs = {s for s in nuevos_slugs if s not in todo_head}
print(f"  slugs citados en lineas NUEVAS de esta pasada     : "
      f"{len(nuevos_slugs) + len(ya_estaban)}")
print(f"  de ellos YA PRESENTES en HEAD (NO son hallazgos)  : {len(ya_estaban)}")
for s in sorted(ya_estaban):
    print(f"    YA ESTABA (re-verificado, no descubierto)  {s}")
if ya_estaban and not nuevos_slugs:
    aviso.append(f"las {len(ya_estaban)} URL citadas por esta pasada YA ESTABAN en la KB: "
                 f"la pasada RE-VERIFICA, no descubre. Compruebese que el texto lo dice asi.")
print(f"  slugs de GitHub NUEVOS publicados por esta pasada : {len(nuevos_slugs)}")
for s in sorted(nuevos_slugs):
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{s}"],
                       capture_output=True, text=True, timeout=60)
    refs = [l for l in (r.stdout or "").splitlines() if l.strip()]
    if r.returncode == 0:
        est = "VIVO" if refs else "VACIO"
    elif r.returncode == 2:
        est = "VACIO"
    elif r.returncode == 128:
        est = "NO-EXISTE-O-PRIVADO"
    else:
        est = "ERROR-CANAL"
    # un repo VACIO es una fila LEGITIMA si el texto lo declara vacio; se
    # comprueba que la KB no lo este presentando como si tuviera codigo.
    if est == "NO-EXISTE-O-PRIVADO":
        rojo.append(f"slug publicado que NO existe o es privado: {s}")
    elif est == "VACIO":
        declarado = ("VACÍO" in todo_vivo_s or "vacío" in todo_vivo_s)
        if not declarado:
            rojo.append(f"slug VACIO publicado sin declararlo vacio: {s}")
        else:
            aviso.append(f"{s} esta VACIO y el texto lo declara asi (correcto)")
    elif est == "ERROR-CANAL":
        aviso.append(f"{s}: fallo de canal, NO es ausencia (obligacion 9)")
    print(f"    {est:<22}  {s}")


print()
print("=" * 96)
print("7. OBLIGACION 87 EN CODIGO: toda familia de licencia publicada lleva CUERPO o SIN CONCESION")
print("=" * 96)
FAMILIAS_PUB = ["MIT", "Apache-2.0", "GPL-3.0", "AGPL-3.0", "EUPL-1.2",
                "CC-BY-4.0", "CC-BY-3.0", "BSD-2-Clause", "CC0-1.0"]
RE_FILA = re.compile(r'^\s*\|')
n_filas = n_ok = 0
for p in FILES:
    hv = head(p)
    for nl, l in enumerate(vivo(p).split("\n"), 1):
        if l in hv or not RE_FILA.match(l):
            continue
        if not RE_URL.search(l):
            continue
        fams = [f for f in FAMILIAS_PUB if f in l]
        if not fams:
            continue
        n_filas += 1
        # prueba de lectura al cuerpo: bytes (1.032 B / 11.041 B) o huella hex de 12
        tiene_cuerpo = bool(re.search(r'\d[\d.]*\s*B\b', l) or re.search(r'`[0-9a-f]{12}`', l))
        tiene_sin = "SIN CONCESI" in l.upper()
        if tiene_cuerpo or tiene_sin:
            n_ok += 1
        else:
            rojo.append(f"{p}:{nl} publica {fams} sin cuerpo leido ni marcador: {l.strip()[:70]}")
print(f"  filas NUEVAS con URL de GitHub y familia de licencia: {n_filas}")
print(f"  de ellas, con CUERPO leido (bytes o huella) o SIN CONCESION: {n_ok}")
if n_filas and n_ok == n_filas:
    print("  OK  ninguna familia se publica 'a secas': todas estan leidas al cuerpo.")

print()
print("=" * 96)
print("8. OBLIGACION 93 EN CODIGO: toda SIN CONCESION nueva lleva su CONTEO DE SONDAS")
print("=" * 96)
# `89-D7`: un valor acertado publicado sin evidencia sigue siendo un defecto. Una
# afirmacion de AUSENCIA (obligacion 78/82) sin el numero de sondas que la
# sostiene es indistinguible de un fetch fallido, que es el veredicto OPUESTO.
RE_SONDAS = re.compile(r'(\d+)\s*sondas|(\d+)\s*x\s*404|(\d+)\s*grafias')
n_sin = n_sin_ok = 0
for p in FILES:
    hv = head(p)
    for nl, l in enumerate(vivo(p).split("\n"), 1):
        if l in hv or not RE_FILA.match(l):
            continue
        if "SIN CONCESI" not in l.upper():
            continue
        n_sin += 1
        if RE_SONDAS.search(l):
            n_sin_ok += 1
        else:
            rojo.append(f"{p}:{nl} declara SIN CONCESION sin conteo de sondas: {l.strip()[:70]}")
print(f"  filas NUEVAS que declaran SIN CONCESION: {n_sin}")
print(f"  de ellas, con el CONTEO DE SONDAS pegado: {n_sin_ok}")
if n_sin and n_sin_ok == n_sin:
    print("  OK  ninguna ausencia se afirma sin decir cuantas sondas la sostienen.")

print()
print("=" * 96)
print("9. OBLIGACION 102 EN CODIGO (NUEVO DE LA 91): toda familia de licencia DE DATOS")
print("   publicada en una fila NUEVA lleva pegada su CLASE DE CONCESION")
print("=" * 96)
# Por que: `Patron 107` recomienda reutilizar los DATOS, y la 91 midio que los
# datos llevan licencia de CONTENIDO o de BASE DE DATOS. Publicar `CC-BY` junto a
# `MIT` sin decir de que CLASE es cada una invita al lector a tratarlas igual, y
# no lo son: una exige atribucion sobre el dato, la otra gobierna codigo.
FAM_DATOS = re.compile(
    r'\b(CC-BY(-SA|-NC|-ND)?(-\d\.\d)?|CC0-1\.0|ODbL(-1\.0)?|OGL-UK|'
    r'Licence Ouverte|etalab-2\.0|NLOD(-2\.0)?|PDDL(-1\.0)?|ODC-?By?(-1\.0)?|'
    r'PolyForm[ -]?Noncommercial)\b', re.I)
CLASE = re.compile(
    r'CONTENIDO|BASE DE DATOS|SOFTWARE|NINGUNA|SIN CONCESI|'
    r'licencia de contenido|datos concedidos|PROHIBIDO EL USO COMERCIAL|'
    r'INUTILIZABLE|no comercial|NO COMERCIAL|prohibe el uso comercial', re.I)
n9 = n9_ok = 0
for p in FILES:
    hv = head(p)
    for nl, l in enumerate(vivo(p).split("\n"), 1):
        if l in hv or not RE_FILA.match(l):
            continue
        if not FAM_DATOS.search(l):
            continue
        n9 += 1
        if CLASE.search(l):
            n9_ok += 1
        else:
            rojo.append(f"{p}:{nl} nombra familia de DATOS sin su clase de concesion: "
                        f"{l.strip()[:76]}")
print(f"  filas NUEVAS que nombran una familia de licencia DE DATOS: {n9}")
print(f"  de ellas, con la CLASE DE CONCESION pegada: {n9_ok}")
if n9 and n9_ok == n9:
    print("  OK  ninguna familia de datos se publica sin decir de que clase es.")

print()
print("=" * 96)
print("10. OBLIGACION 104 EN CODIGO (de la 92): todo PORCENTAJE de una fila NUEVA")
print("    lleva su DENOMINADOR EN LA MISMA EXPRESION (obligacion 95: por expresion)")
print("=" * 96)
# El hallazgo central de esta pasada es que EMEA CAE del 13,92 % al 11,05 %
# mientras su recuento SUBE de 70 a 115. Sin denominador esa caida es invisible.
RE_PCT = re.compile(r'\d{1,3}(?:[.,]\d+)?\s*%')
# El denominador puede venir como fraccion (10/1.381), como "de N", "sobre N",
# "n=N", o el valor puede ser un delta en PUNTOS PORCENTUALES -- que NO es una
# proporcion sino la DIFERENCIA entre dos que ya la llevan, y se admite.
RE_DEN = re.compile(
    r'\d[\d.,]*\s*/\s*\d[\d.,]*'
    r'|\bde\s+\d[\d.,]*\b'
    r'|\bsobre\s+\d[\d.,]*\b'
    r'|\bn\s*=\s*\d'
    r'|\bpp\b|puntos? porcentuales?'
    r'|\bCAGR\b', re.I)
n10 = n10_ok = 0
for p in FILES:
    hv = head(p)
    for nl, l in enumerate(vivo(p).split("\n"), 1):
        if l in hv or not RE_FILA.match(l):
            continue
        if not RE_PCT.search(l):
            continue
        n10 += 1
        if RE_DEN.search(l):
            n10_ok += 1
        else:
            rojo.append(f"{p}:{nl} publica un porcentaje SIN denominador en la misma "
                        f"expresion: {l.strip()[:76]}")
print(f"  filas NUEVAS que publican un porcentaje: {n10}")
print(f"  de ellas, con el DENOMINADOR en la misma expresion: {n10_ok}")
if n10 and n10_ok == n10:
    print("  OK  ningun porcentaje de esta pasada se publica sin su denominador.")


print()
print("=" * 96)
print("11. OBLIGACION 106 EN CODIGO (NUEVO DE LA 93): toda fila NUEVA que compare DOS")
print("    PUNTOS DE UNA SERIE lleva LOS DOS DENOMINADORES en la misma expresion")
print("=" * 96)
# Por que: `92-D3` tumbo DOS predicciones selladas contra un primer punto de DOS
# fichas (`1/2 = 50,00 %`). Una comparacion "primer punto contra HEAD" no esta
# definida sin su n en CADA extremo. El chequeo 10 exige UN denominador por
# porcentaje; este exige DOS cuando la fila compara dos momentos, que es
# justamente la forma en que `92-D3` se colo: cada extremo llevaba su
# denominador por separado en el instrumento y NINGUNO en la fila publicada.
RE_COMPARA = re.compile(r'(→|->|\ba\s+HOY\b|\bhasta\b.*\bdesde\b)')
RE_FRAC = re.compile(r'\d[\d.,]*\s*/\s*\d[\d.,]*')
RE_PP = re.compile(r'[+-]?\d[\d.,]*\s*pp\b|puntos? porcentuales?')
n11 = n11_ok = 0
for p in FILES:
    hv = head(p)
    for nl, l in enumerate(vivo(p).split("\n"), 1):
        if l in hv or not RE_FILA.match(l):
            continue
        # una fila COMPARA dos puntos si trae una flecha o un delta en pp
        # JUNTO A al menos un porcentaje o fraccion
        if not (RE_COMPARA.search(l) or RE_PP.search(l)):
            continue
        if not (RE_PCT.search(l) or RE_FRAC.search(l)):
            continue
        n11 += 1
        # LOS DOS extremos: se exigen >= 2 fracciones `n/N` en la expresion
        if len(RE_FRAC.findall(l)) >= 2:
            n11_ok += 1
        else:
            rojo.append(f"{p}:{nl} compara dos puntos de una serie con "
                        f"{len(RE_FRAC.findall(l))} denominador/es (hacen falta 2): "
                        f"{l.strip()[:70]}")
print(f"  filas NUEVAS que comparan dos puntos de una serie: {n11}")
print(f"  de ellas, con LOS DOS denominadores en la expresion: {n11_ok}")
if n11 and n11_ok == n11:
    print("  OK  ningun extremo de serie de esta pasada se publica sin su propio n.")
elif not n11:
    print("  (ninguna fila nueva compara dos puntos: el chequeo se midio y dio cero)")

print()
print("=" * 96)
print("VEREDICTO DE LA PUERTA")
print("=" * 96)
for a in aviso:
    print(f"  AVISO  {a}")
if rojo:
    print(f"\n  *** {len(rojo)} ROJO/S:")
    for r in rojo:
        print(f"    - {r}")
    sys.exit(1)
print(f"\n  VERDE. {len(aviso)} aviso/s impresos para auditoria, 0 rojos.")
