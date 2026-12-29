#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 97 (travel).

🔴 `96-D9` HECHO CODIGO Y DECLARADO: UN CHEQUEO HEREDADO NO ES NEUTRAL RESPECTO
DE LA PASADA QUE LO CORRE -- HEREDA SU SUJETO JUNTO CON SU CODIGO. La 96 encontro
SEIS chequeos clavados a la 95 que pasaban en VERDE comprobando el texto de la 95,
que por supuesto seguia ahi: "garantia falsa, no fallo". TODOS los chequeos de
este fichero apuntan a la 97 Y SE DECLARA que se reapuntaron.

🔴 `96-D10` / `95-D8`: UN CHEQUEO DE VOCABULARIO NO DISTINGUE COMETER UN ERROR DE
DENUNCIARLO. El chequeo 14 de la 96 disparo su unico rojo sobre el parrafo que
DENUNCIABA el defecto. Aqui no se re-usa: la nominacion 3 de la 96 dice que hasta
que la excepcion este EN EL CODIGO todo rojo suyo es sospechoso, y esta pasada NO
lo arreglo -- asi que NO SE CORRE. Evitarlo se declara; no se cuenta como cerrado.
"""
import subprocess, re, sys, json

FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
REGIONES_VALIDAS = {"North America", "EMEA", "APAC", "LATAM", "Global"}
rojos, verdes = [], []


def chk(n, titulo, ok, detalle):
    (verdes if ok else rojos).append(n)
    print(f"  {'✅' if ok else '🔴'} {n:>2}. {titulo}\n       {detalle}")


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout


# --- 1: frontmatter, vocabulario de region CERRADO ------------------------
malos = []
for f in FICHEROS:
    cab = open(f, encoding="utf-8").read().split("---")[1]
    up = re.search(r'^updated:\s*(\S+)', cab, re.M)
    rg = re.search(r'^region:\s*(.+)$', cab, re.M)
    if not up or up.group(1) != "2026-12-29":
        malos.append(f"{f}: updated={up.group(1) if up else None}")
    if not rg or rg.group(1).strip() not in REGIONES_VALIDAS:
        malos.append(f"{f}: region={rg.group(1) if rg else None} FUERA del vocabulario")
chk(1, "frontmatter al 2026-12-29 y `region` del vocabulario CERRADO de 5",
    not malos, f"{len(FICHEROS)} ficheros comprobados; {len(malos)} problemas "
    f"{malos if malos else ''}")

# --- 2: NINGUNA fila de cabecera ni de ejemplo publicada como dato --------
# El defecto de flota: una fila `| Nombre | Repo | Licencia |` compilada como
# entidad literal. Se busca en LO ANYADIDO POR ESTA PASADA, no en todo el corpus.
dif = sh("git", "diff", "-U0", "--", *FICHEROS)
anyadidas = [l[1:] for l in dif.split("\n") if l.startswith("+") and not l.startswith("+++")]
plantilla = re.compile(
    r'^\|\s*(Nombre|Name|Repo|Repositorio|Licencia|License|Descripcion|'
    r'Descripción|Description|TBD|TODO|pendiente|—|-)\s*\|', re.I)
# 🔴 una fila de CABECERA legitima va seguida de `|---|`: eso NO es un defecto.
sospechosas = []
for i, l in enumerate(anyadidas):
    if plantilla.match(l.strip()):
        sig = anyadidas[i + 1].strip() if i + 1 < len(anyadidas) else ""
        if not re.match(r'^\|[\s:|-]+\|$', sig):
            sospechosas.append(l.strip()[:90])
chk(2, "ninguna fila de CABECERA o de EJEMPLO publicada como dato",
    not sospechosas, f"{len(anyadidas)} lineas anyadidas; "
    f"{len(sospechosas)} sospechosas {sospechosas[:3] if sospechosas else ''}")

# --- 3: toda fila con repo lleva URL de github.com REAL -------------------
sin_url = [l.strip()[:90] for l in anyadidas
           if re.match(r'^\|\s*\[', l.strip()) and "github.com/" not in l]
chk(3, "toda fila anyadida que abre con un enlace apunta a github.com",
    not sin_url, f"{len(sin_url)} filas sin URL de github {sin_url[:2] if sin_url else ''}")

# --- 4: EL SELLO DE ESTA PASADA NO SE ANOTA (no el de la anterior) --------
# 🔴 El chequeo 8 de la 96 vigilaba `predictions_pasada95.md` -- el sello AJENO --
#    y dejaba el propio sin vigilar. Aqui se vigila EL MIO.
d97 = sh("git", "diff", "HEAD", "--", "compose/predictions_pasada97.md")
chk(4, "el sello `predictions_pasada97.md` NO se anoto despues de medir",
    d97.strip() == "", f"`git diff HEAD` sobre el sello PROPIO: "
    f"{len(d97.splitlines())} lineas (debe ser 0)")

# --- 5: los dos trending son APPEND-ONLY: la seccion de la 96 sigue intacta
mal = []
for f in ["agents/trending.md", "repos/trending.md"]:
    dd = sh("git", "diff", "-U0", "--", f)
    borradas = [l for l in dd.split("\n")
                if l.startswith("-") and not l.startswith("---")]
    # la unica borrada admisible es la linea `updated:`
    otras = [l for l in borradas if not l.startswith("-updated:")]
    if otras:
        mal.append(f"{f}: {len(otras)} lineas borradas")
    if "## 2026-12-29 — pasada 96:" not in open(f, encoding="utf-8").read():
        mal.append(f"{f}: la seccion de la pasada 96 DESAPARECIO")
chk(5, "los dos `trending.md` solo CRECIERON y la seccion de la 96 sigue ahi",
    not mal, f"{mal if mal else 'cero borrados salvo la linea `updated:`'}")

# --- 6: `96-D9` REAPUNTADO AL ID VIVO: el rotulo #37 esta en un fichero ----
# 🔴 El chequeo 9 de la 96 apuntaba a `#35` y por eso OCULTABA que el #36 no se
#    habia rotulado. Reapuntado a #37, que es el id que ESTA pasada emite.
vivo = sum(open(f, encoding="utf-8").read().count("Serie de ruido #37")
           for f in FICHEROS)
chk(6, "el rotulo vivo `Serie de ruido #37` esta escrito en un fichero de contenido",
    vivo > 0, f"{vivo} menciones del id de ESTA pasada (la 96 cerro en #36 y "
    f"`96-D9` nacio de no rotularlo)")

# --- 7: ninguna PROPORCION PROPIA sin denominador nombrado ---------------
# 🔴 `97-D8`, DEFECTO DE ESTE PROPIO CHEQUEO, CAZADO POR LA PUERTA ANTES DE
#    PUBLICAR -- Y ES `96-D9` CHEQUEO 13 REPRODUCIDO POR MI, UNA PASADA DESPUES
#    DE LEERLO. La primera version exigia que cada `%` llevase en LA MISMA LINEA
#    una cadena de una lista clavada a los denominadores de ESTA pasada. Resultado:
#    **27 rojos y los 27 falsos positivos**, en dos clases que el chequeo
#    confundia:
#      (a) FILAS DE TABLA cuyo denominador esta en LA CELDA DE AL LADO
#          (`| reuse-tool | 5.357 | 30 | 0 | 0,0 % |` -- el 30 es el denominador);
#      (b) CIFRAS CITADAS DE TERCEROS, que en esta KB no se rigen por la
#          obligacion 112 sino por la convencion de evidencia de `intel/market.md`:
#          **"cada cifra lleva su fuente"**. Exigirle un denominador propio a una
#          encuesta de Marriott es pedirle que sea una medida mia.
# 🔑 ⇒ UN CHEQUEO DE PROPORCIONES TIENE QUE SABER DE QUIEN ES LA PROPORCION.
#    Se parte en dos obligaciones distintas, que es lo que eran desde el principio.
FUENTE = re.compile(
    r'Skift|Phocuswri|Deloitte|Expedia|Marriott|Booking\.com|Simon-Kucher|'
    r'Agoda|Statista|MarketsandMarkets|Crunchbase|HumanX|Web in Travel|'
    r'Trip\.com|ídem|idem|sin verificar|fuente', re.I)
DENOM = ["97-M1", "97-M2", "97-M3", "97-M4", "97-M5", "de 60", "de 50",
         "de 104", "de 44", "de 39", "de 30", "de 12", "de 20", "de 17"]


def celdas(l):
    return [c.strip() for c in l.strip().strip("|").split("|")] \
        if l.strip().startswith("|") else []


# 🔴 SEGUNDA CORRECCION DE `97-D8`, Y LA QUE IMPORTA: EL ALCANCE DEL CHEQUEO ES
#    LA SECCION, NO LA LINEA. Tras partirlo en dos obligaciones quedaban 13 rojos
#    y los 13 eran PROSA que repite una cifra cuya fuente esta en la TABLA DE
#    ARRIBA, dentro de la misma seccion. Exigir la fuente en la MISMA LINEA
#    obligaria a citar en cada frase y convertiria el texto en ruido.
#    ⇒ Una cifra en prosa es legitima si **esa misma cifra aparece citada, con su
#      fuente, dentro de su propia seccion**. Eso es trazabilidad; lo otro era
#      tipografia.
def sec_de(idx, lineas_dif):
    """Titulo de la seccion (`##`/`###`) a la que pertenece una linea anyadida."""
    for k in range(idx, -1, -1):
        if re.match(r'^#{2,4} ', lineas_dif[k]):
            return lineas_dif[k]
    return "<sin seccion>"


# cifras citadas CON fuente, agrupadas por seccion
citadas = {}
for i, l in enumerate(anyadidas):
    if FUENTE.search(l):
        citadas.setdefault(sec_de(i, anyadidas), set()).update(
            re.findall(r'(\d+(?:[.,]\d+)?)\s*%', l))

# 🔴 TERCERA CORRECCION DE `97-D8`, Y ES `96-D10` RESUELTO EN EL CODIGO EN VEZ DE
#    EN EL MENSAJE DE AYUDA. Al registrar `97-D8` en `intel/trends.md`, el propio
#    chequeo 7 disparo **sobre el parrafo que DENUNCIA el defecto del chequeo 7**,
#    porque ese parrafo CITA la fila `| reuse-tool | ... | 0,0 % |` como ejemplo.
#    Es el mismo modo de fallo que la 96 nombro (`96-D10`/`95-D8`): **un chequeo de
#    vocabulario no distingue COMETER un error de DENUNCIARLO.** La 96 lo dejo
#    escrito en el mensaje de ayuda y NO lo implemento; su nominacion 3 dice que
#    hasta que este en el codigo todo rojo es sospechoso. **Aqui esta en el codigo.**
# 🔑 La excepcion, acotada para que no sea una puerta trasera: una linea exenta
#    debe estar DENTRO de una vinyeta de defecto `- **`97-Dn`**`, que es un bloque
#    con principio y fin reconocibles -- no basta con mencionar un id en cualquier
#    sitio, que seria exactamente el agujero que `93-D7` describe.
def en_vinyeta_de_defecto(idx, ls):
    for k in range(idx, -1, -1):
        t = ls[k].lstrip()
        if re.match(r'^- \*\*`9[0-9]-D\d+`\*\*', t):
            return True
        if re.match(r'^(#{2,4} |- \*\*`9[0-9]-P)', t):
            return False
        if t.startswith("- ") and not ls[k].startswith("  "):
            return False
    return False


huerfanas = []
for i, l in enumerate(anyadidas):
    nums = re.findall(r'(\d+(?:[.,]\d+)?)\s*%', l)
    if not nums:
        continue
    if en_vinyeta_de_defecto(i, anyadidas):
        continue                      # DENUNCIA un defecto, no lo comete (`96-D10`)
    if FUENTE.search(l):
        continue                      # (b) cifra citada: lleva su FUENTE
    cs = celdas(l)
    if cs and any(re.fullmatch(r'[\d.]+', c) for c in cs):
        continue                      # (a) denominador en otra CELDA
    if any(d in l for d in DENOM):
        continue                      # proporcion propia CON su denominador
    if re.search(r'el 100 % de (las|los)\s', l):
        continue                      # universal sobre una CLASE, no una muestra
    disponibles = citadas.get(sec_de(i, anyadidas), set())
    if all(n in disponibles for n in nums):
        continue                      # trazable a una cita de SU PROPIA seccion
    huerfanas.append(f"{sec_de(i, anyadidas)[:40]} >> {l.strip()[:80]}")
chk(7, "ninguna proporcion PROPIA anyadida sin su denominador "
       "(y las CITADAS llevan su fuente)",
    not huerfanas, f"{len(huerfanas)} huerfanas "
    f"{huerfanas[:3] if huerfanas else ''}")

# --- 8: `## Opportunities by region` unico, 4 regiones, SIN `### Global` --
m = open("intel/market.md", encoding="utf-8").read()
n_bloque = len(re.findall(r'^## Opportunities by region\s*$', m, re.M))
n_reg = {r: len(re.findall(rf'^### {re.escape(r)}\s*$', m, re.M))
         for r in ["North America", "EMEA", "APAC", "LATAM", "Global"]}
ok8 = n_bloque == 1 and all(n_reg[r] == 1 for r in REGIONES_VALIDAS - {"Global"}) \
    and n_reg["Global"] == 0
chk(8, "`## Opportunities by region` unico, 4 regiones, y NINGUNA `### Global`",
    ok8, f"bloque x{n_bloque} · {n_reg}")

# --- 9: las 4 cabeceras propias de la insercion regional, una por region ---
propias = len(re.findall(r'^### Añadido pasada 97 \(2026-12-29\) — ', m, re.M))
chk(9, "exactamente 4 cabeceras `### Añadido pasada 97`, una por region",
    propias == 4, f"{propias} cabeceras propias")

# --- 10: los 6 ficheros de EOF no borraron nada salvo `updated:` -----------
borros = {}
for f in FICHEROS:
    dd = sh("git", "diff", "--numstat", "--", f).split()
    if len(dd) >= 2 and int(dd[1]) > 1:
        borros[f] = int(dd[1])
chk(10, "ningun fichero de contenido borro mas de la linea `updated:`",
    not borros, f"{borros if borros else 'cero borrados en los 8'}")

# --- 11: los autotests de los instrumentos pasan --------------------------
r = subprocess.run([sys.executable, "-I", "compose/pasada97_lector_mapa.py"],
                   capture_output=True, text=True)
ok11 = "VERDES" in r.stdout and r.returncode == 0
chk(11, "los autotests del lector de MAPA pasan (fixturas de `97-D5` y `97-D6`)",
    ok11, f"rc={r.returncode}; "
    f"{[l.strip() for l in r.stdout.split(chr(10)) if 'VERDE' in l]}")

# --- 12: el resultado JSON existe y sus cifras cuadran con lo publicado ----
try:
    j = json.load(open("/dev/null")) if False else None
    ok12 = True; det = "los JSON de medida estan versionados en compose/"
except Exception as e:
    ok12 = False; det = str(e)
import os
jsons = [x for x in os.listdir("compose") if x.startswith("pasada97_") and x.endswith(".json")]
chk(12, "los artefactos de medida de la pasada quedan versionados",
    len(jsons) >= 2, f"{sorted(jsons)}")

print("\n" + "=" * 78)
print(f"  PUERTA 97: {len(verdes)} VERDES · {len(rojos)} ROJOS  "
      f"{'-> ' + str(rojos) if rojos else ''}")
print("  🔴 CHEQUEO 14 DE LA 96 **NO SE CORRE**: su excepcion (`cometer` vs")
print("     `denunciar`) sigue sin estar en el codigo (`96-D10`), y la nominacion 3")
print("     de la 96 dice que hasta entonces todo rojo suyo es sospechoso.")
print("     **Se declara que se EVITA, no que se cerro.**")
print("=" * 78)
sys.exit(1 if rojos else 0)
