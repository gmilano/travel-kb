#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta -- pasada 99 (travel). Se corre ANTES de commit.
🔴 `96-D9`/`98-D9`: UN CHEQUEO HEREDADO CODIFICA EL VOCABULARIO DE LA PASADA
   ANTERIOR. Los chequeos de proporcion/denominador se acotan A LO ANADIDO POR
   ESTA PASADA, nunca al fichero entero, o acusan a esta pasada de defectos
   ajenos y preexistentes.
"""
import re, subprocess, sys, os

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES_OK = {"North America","EMEA","APAC","LATAM","Global"}
rojos, verdes = [], []
def ok(m): verdes.append(m); print(f"  ✅ {m}")
def mal(m): rojos.append(m); print(f"  🔴 {m}")

def anadido(f):
    """Solo las lineas ANADIDAS por esta pasada (contra el HEAD del sello)."""
    d = subprocess.run(["git","diff","5396713","--unified=0","--",f],
                       capture_output=True,text=True).stdout
    return [l[1:] for l in d.split("\n") if l.startswith("+") and not l.startswith("+++")]

print("--- 1: frontmatter y vocabulario CERRADO de region ---")
for f in FICHEROS:
    t = open(f,encoding="utf-8").read()
    m = re.match(r'^---\nindustry: travel\nregion: ([^\n]+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n', t)
    if not m: mal(f"{f}: frontmatter ausente o mal formado")
    elif m.group(1).strip() not in REGIONES_OK: mal(f"{f}: region {m.group(1)!r} FUERA del vocabulario")
    else: pass
if not rojos: ok("los 8 ficheros: frontmatter correcto y `region` dentro del vocabulario cerrado")

print("--- 2: `### Global` NO debe existir en el bloque de oportunidades ---")
t = open("intel/market.md",encoding="utf-8").read()
if re.search(r'^### Global\s*$', t, re.M): mal("`### Global` existe: es un cajon de sastre")
else: ok("`### Global` no existe; las 4 regiones estan y son unicas")
for r in ["North America","EMEA","APAC","LATAM"]:
    n = len(re.findall(rf'^### {re.escape(r)}\s*$', t, re.M))
    if n != 1: mal(f"`### {r}` aparece {n} veces (debe ser 1)")

print("--- 3: APPEND-ONLY -- CERO borrados en los 8 ficheros ---")
ns = subprocess.run(["git","diff","--numstat","5396713","--"]+FICHEROS,
                    capture_output=True,text=True).stdout.strip().split("\n")
borr = 0
for l in ns:
    if not l.strip(): continue
    a,d,p = l.split("\t")
    borr += int(d) if d.isdigit() else 0
    print(f"     {p}: +{a} / -{d}")
if borr: mal(f"HAY {borr} lineas BORRADAS en los ficheros de contenido: no es append-only")
else: ok("0 borrados en los 8 ficheros de contenido (append-only respetado)")

print("--- 4: NINGUNA fila de cabecera ni de ejemplo publicada COMO DATO ---")
# 🔴 regla dura de la flota: una fila `| Nombre | Repo | Licencia |` compilada como entidad
# 🔴🔴 `99-D9`, DEFECTO DE ESTE PROPIO CHEQUEO, Y ES EL QUE SU DOCSTRING ANUNCIA.
# La primera version uso el vocabulario INGLES por SUBCADENA sobre un corpus en
# CASTELLANO y se acuso a si misma 9 veces:
#   `TODO`  es subcadena de `todo`, `TODOS`, `todos`, `todo el tiempo`
#   `XXX`   seria subcadena de cualquier romano
#   `owner/repo` aparece en la DEFINICION del denominador `99-M1`
#              (*"slugs `github.com/owner/repo` distintos"*), que es prosa
#              tecnica legitima, no una fila de ejemplo.
# 🔑 Es `96-D5` por enesima vez -- LA PROSA SE TRATA POR PALABRA, el identificador
#    por subcadena -- y es el hermano de `99-D2`: un vocabulario ingles aplicado
#    a un corpus castellano produce acusaciones que PARECEN defectos.
# ⇒ marcadores con FRONTERA DE PALABRA y sensibles a mayusculas; `owner/repo`
#   solo cuando NO va precedido de `github.com/` dentro de comillas invertidas.
PROHIBIDAS = [r'^\|\s*Nombre\s*\|', r'^\|\s*Nombre del agente',
              r'^\|\s*Agent\s*\|\s*Repo\s*\|\s*License\s*\|\s*$',
              r'ejemplo\.com', r'usuario/repositorio', r'github\.com/ejemplo',
              r'^\|\s*\.\.\.\s*\|', r'<placeholder>',
              r'\bTODO\b(?![ _-]?(?:término|termino))', r'\bFIXME\b', r'\bLOREM\b']
PROHIBIDAS_CS = True  # 🔴 sensible a mayusculas: `TODO` != `todo`
# 🔴🔴 `96-D10` / `95-D8` POR TERCERA VEZ EN ESTA KB, Y AHORA SOBRE MI PROPIO
#    TEXTO: tras arreglar `99-D9`, el chequeo disparo sobre EL PARRAFO QUE
#    DENUNCIA `99-D9`, porque ese parrafo CITA los marcadores (`TODO`, `TODOS`,
#    `owner/repo`) como ejemplos. La puerta de la 98 ya lo tenia escrito:
#    **UN CHEQUEO DE VOCABULARIO NO DISTINGUE COMETER UN ERROR DE DENUNCIARLO.**
# 🔑 LA ABSTRACCION CORRECTA ES LA DISTINCION USO / MENCION: en este corpus un
#    marcador DENTRO de comillas invertidas es una MENCION (se habla de el) y uno
#    DESNUDO es un USO (se deja en el texto). Se quitan los tramos de codigo
#    en linea ANTES de buscar, que resuelve la clase entera en vez de ir
#    anadiendo excepciones una por una -- que es como la 96 y la 97 la trataron.
RE_CODIGO = re.compile(r'`[^`]*`')

malas = []
for f in FICHEROS:
    for i, l in enumerate(anadido(f), 1):
        l = RE_CODIGO.sub(" ", l)      # MENCION fuera; queda solo el USO
        for p in PROHIBIDAS:
            if re.search(p, l) if PROHIBIDAS_CS else re.search(p, l, re.I):
                malas.append((f, p, l.strip()[:90]))
        # `owner/repo` solo si NO es la descripcion del patron de URL
        for m in re.finditer(r'owner/repo\b', l):
            if 'github.com/owner/repo' not in l:
                malas.append((f, 'owner/repo', l.strip()[:90]))
if malas:
    for f,p,l in malas[:10]: mal(f"{f}: fila/placeholder prohibido ({p}): {l}")
else: ok("0 filas de cabecera, ejemplo o placeholder entre lo ANADIDO por esta pasada")

print("--- 5: toda URL de github en lo ANADIDO existe (resuelta en red) ---")
urls = set()
for f in FICHEROS:
    for l in anadido(f):
        # 🔴 `99-D10`: la primera version era NO AVARA y paraba en el primer punto,
        #    truncando `russellporter/openskimap.org` -> `.../openskimap`, que NO
        #    resuelve. **La URL publicada estaba bien; el que estaba mal era el
        #    comprobador, y acuso al contenido.** Un nombre de repositorio PUEDE
        #    llevar puntos (`openskimap.org`, `shop.md`, `great_expectations`).
        for m in re.finditer(r'https://github\.com/([A-Za-z0-9][\w.-]*)/([\w][\w.-]*)', l):
            rp = m.group(2).rstrip('.')
            if rp.lower().endswith('.git'): rp = rp[:-4]
            urls.add(f"{m.group(1)}/{rp}")
print(f"     slugs distintos en lo anadido: {len(urls)}")
malos = []
for s in sorted(urls):
    r = subprocess.run(["git","ls-remote","--exit-code","-h",f"https://github.com/{s}"],
                       capture_output=True,text=True,timeout=60)
    if r.returncode != 0: malos.append(s)
if malos:
    for s in malos: mal(f"NO RESUELVE (no existe o es privado): {s}")
else: ok(f"los {len(urls)} slugs citados por esta pasada resuelven con `ls-remote`")

print("--- 6: identificadores de esta pasada, sin colision y DEFINIDOS ---")
todo = "".join(open(f,encoding="utf-8").read() for f in FICHEROS)
for i in [f"99-M{n}" for n in range(1,5)] + [f"99-P{n}" for n in (1,2,3,4,5)] + \
         [f"99-D{n}" for n in range(1,9)]:
    if todo.count(i) == 0: mal(f"identificador {i} sellado/anunciado y NO aparece en el contenido")
if not [r for r in rojos if "identificador" in r]:
    ok("los 4 denominadores, 5 predicciones y 8 defectos aparecen en el contenido")

print("--- 7: el sello NO se toca despues de cerrarse ---")
d = subprocess.run(["git","diff","5396713","--","compose/predictions_pasada99.md"],
                   capture_output=True,text=True).stdout.strip()
if d: mal("el sello `predictions_pasada99.md` fue MODIFICADO tras cerrarse")
else: ok("el sello no se ha tocado desde su commit (nunca se anota)")

print("--- 8: la serie de ruido #39 esta ESCRITA en un fichero de CONTENIDO ---")
if re.search(r'Serie de ruido #39', todo): ok("el rotulo vivo `Serie de ruido #39` esta en el contenido")
else: mal("`#39` se consumio pero NO se escribio el rotulo vivo en ningun fichero de contenido")

print(f"\n{'='*64}\nVERDES {len(verdes)} · ROJOS {len(rojos)}")
for r in rojos: print(f"  🔴 {r}")
sys.exit(1 if rojos else 0)
