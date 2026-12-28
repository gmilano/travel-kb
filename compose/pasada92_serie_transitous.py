#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie temporal del AGREGADOR -- pasada 92 (travel).  Mide `92-P3`.

Candidato (b) de la nominacion de la 91: `public-transport/transitous`, que es
un repositorio git, de modo que la historia de su declaracion se recupera SIN
UNA SOLA LLAMADA DE RED una vez clonado.

PREGUNTA SELLADA (`92-P3`): la cobertura de `spdx-identifier` por fuente, ¿es un
ESCALON (existe UN SOLO commit tras el cual salta en mas de la mitad de su valor
actual) o una RAMPA (se acumula gradualmente)?
POR QUE IMPORTA: si es escalon, la palanca de Globant es UNA contribucion bien
colocada; si es rampa, es trabajo continuo de curacion y se presupuesta distinto.

>>> DOS CANALES DE ADOPCION, Y FECHARLOS MAL CUESTA UN ANYO <<<
`REUSE.toml` aparece el 2025-02-07, pero su mensaje de commit dice
"Fix reuse compliance", no "Add". El canal ANTERIOR es `.reuse/dep5`, que
aparece el 2024-02-10 -- SEIS DIAS despues del commit inicial del repositorio.
=> Fechar la adopcion de REUSE por `REUSE.toml` la situaria CASI UN ANYO TARDE.
   `REUSE.toml` no es la adopcion: es la MIGRACION del formato antiguo al nuevo.
   Este instrumento mide LOS DOS y lo dice.

OBLIGACIONES IMPLEMENTADAS EN CODIGO:
Obligacion  6 / 70 / 83 : autotest DENTRO, una familia por rama, salida 1, en
  LA FUNCION QUE SOSTIENE LAS CONCLUSIONES (`cuenta_fuentes`).
Obligacion 82 : VACIO / AUSENTE son estados propios, distintos entre si.
Obligacion 101 (91): la declaracion puede vivir en un DIRECTORIO, no en la raiz.
Obligacion 104 (91): toda proporcion se publica con su denominador PEGADO.
"""
import json, os, re, sys, subprocess, collections

RAIZ = sys.argv[1] if len(sys.argv) > 1 else None

def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args),
                          capture_output=True, text=True, check=True).stdout

def proporcion(num, den, etiqueta=""):
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fuentes: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

def cuenta_fuentes(doc):
    """(n_fuentes, n_con_spdx, n_con_url_sin_spdx, n_sin_licencia).
    LA funcion que sostiene las conclusiones.
    Un feed puede traer `sources` ausente, vacio, o no ser lista: los tres son
    estados distintos y ninguno es un error que haya que esconder."""
    if not isinstance(doc, dict):
        return (0, 0, 0, 0)
    src = doc.get("sources")
    if not isinstance(src, list):
        return (0, 0, 0, 0)
    n = con = url = sin = 0
    for s in src:
        if not isinstance(s, dict):
            continue
        n += 1
        lic = s.get("license")
        if not isinstance(lic, dict):
            sin += 1
            continue
        spdx = lic.get("spdx-identifier")
        if isinstance(spdx, str) and spdx.strip():
            con += 1
        elif isinstance(lic.get("url"), str) and lic.get("url").strip():
            url += 1
        else:
            sin += 1
    return (n, con, url, sin)

def autotest():
    casos = [
        ("doc vacio => cero de todo", {}, (0, 0, 0, 0)),
        ("sources ausente => cero, NO error", {"maintainers": []}, (0, 0, 0, 0)),
        ("sources no es lista => cero", {"sources": {"a": 1}}, (0, 0, 0, 0)),
        ("sources vacia => cero (VACIO es estado propio)", {"sources": []}, (0, 0, 0, 0)),
        ("una fuente con spdx-identifier",
         {"sources": [{"license": {"spdx-identifier": "CC0-1.0"}}]}, (1, 1, 0, 0)),
        ("una fuente con url pero SIN spdx => se cuenta aparte",
         {"sources": [{"license": {"url": "http://x/terms"}}]}, (1, 0, 1, 0)),
        ("una fuente SIN bloque license",
         {"sources": [{"name": "x"}]}, (1, 0, 0, 1)),
        ("license presente pero vacio => sin licencia, no con url",
         {"sources": [{"license": {}}]}, (1, 0, 0, 1)),
        ("spdx vacio con url presente => cuenta como URL, no como spdx",
         {"sources": [{"license": {"spdx-identifier": "  ", "url": "http://x"}}]},
         (1, 0, 1, 0)),
        ("spdx vacio y sin url => sin licencia",
         {"sources": [{"license": {"spdx-identifier": ""}}]}, (1, 0, 0, 1)),
        ("license no es dict (es cadena) => sin licencia",
         {"sources": [{"license": "CC0"}]}, (1, 0, 0, 1)),
        ("una fuente que no es dict no se cuenta",
         {"sources": ["x", {"license": {"spdx-identifier": "MIT"}}]}, (1, 1, 0, 0)),
        ("mezcla de tres estados en un solo feed",
         {"sources": [{"license": {"spdx-identifier": "CC-BY-4.0"}},
                      {"license": {"url": "http://y"}},
                      {"name": "z"}]}, (3, 1, 1, 1)),
    ]
    fallos = []
    print("=" * 96)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE `cuenta_fuentes`, QUE SOSTIENE LAS CONCLUSIONES")
    print("=" * 96)
    for fam, doc, esp in casos:
        got = cuenta_fuentes(doc); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(f"cuenta_fuentes = {got}, esperado {esp}  [{fam}]")
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {len(casos)}: NO verificado. ***")
        sys.exit(1)
    print(f"  => {len(casos)} familias verdes. El instrumento esta ESTRENADO.")
    print()

autotest()
if not RAIZ:
    print("sin clon: solo autotest. Uso: pasada92_serie_transitous.py <dir del clon>")
    sys.exit(0)

print("=" * 96)
print("LOS DOS CANALES DE ADOPCION DE REUSE, FECHADOS (obligacion 101)")
print("=" * 96)
for ruta in (".reuse/dep5", "REUSE.toml", "LICENSES"):
    log = git("log", "--reverse", "--format=%ad %h %s", "--date=short", "--", ruta).strip()
    if not log:
        print(f"  {ruta:<14} NO EXISTE O NUNCA EXISTIO en la historia")
        continue
    pri = log.split("\n")[0]
    ult = log.split("\n")[-1]
    print(f"  {ruta:<14} PRIMERO: {pri[:76]}")
    print(f"  {'':<14} ULTIMO : {ult[:76]}")
ini = git("log", "--reverse", "--format=%ad %h", "--date=short").strip().split("\n")[0]
print(f"  commit INICIAL del repositorio: {ini}")

print()
print("=" * 96)
print("`92-P3` -- LA SERIE DE COBERTURA `spdx-identifier` POR FUENTE, UN PUNTO POR MES")
print("=" * 96)
log = git("log", "--reverse", "--format=%H %ad", "--date=short", "--", "feeds")
por_mes = {}
for linea in log.strip().split("\n"):
    if not linea.strip():
        continue
    h, fecha = linea.split()
    por_mes[fecha[:7]] = (h, fecha)
meses = sorted(por_mes)
print(f"  commits que tocan `feeds/`: {len(log.strip().splitlines()):,}")
print(f"  meses con al menos uno     : {len(meses)}  ({meses[0]} .. {meses[-1]})")
print()
print(f"  {'mes':<9}{'commit':<10}{'ficheros':>9}{'fuentes':>9}{'con SPDX':>10}{'%SPDX':>9}"
      f"{'URL s/SPDX':>11}{'sin licencia':>13}")

def mide(commit):
    rutas = [r for r in git("ls-tree", "-r", "--name-only", commit).split("\n")
             if r.startswith("feeds/") and r.endswith(".json")]
    if not rutas:
        return (0, 0, 0, 0, 0, [])
    pet = "".join(f"{commit}:{r}\n" for r in rutas)
    p = subprocess.run(["git", "-C", RAIZ, "cat-file", "--batch"],
                       input=pet.encode(), capture_output=True, check=True)
    buf = p.stdout; pos = 0
    n = con = url = sin = 0
    rotos = []
    for r in rutas:
        nl = buf.index(b"\n", pos)
        cab = buf[pos:nl].decode(errors="replace").split()
        if len(cab) < 3:
            pos = nl + 1; rotos.append((r, "cabecera corta")); continue
        tam = int(cab[2])
        cuerpo = buf[nl + 1: nl + 1 + tam]
        pos = nl + 1 + tam + 1
        try:
            d = json.loads(cuerpo.decode("utf-8"))
        except Exception as e:
            rotos.append((r, f"{type(e).__name__}")); continue
        a, b, c, e_ = cuenta_fuentes(d)
        n += a; con += b; url += c; sin += e_
    return (len(rutas), n, con, url, sin, rotos)


def usca(commit):
    """¿`feeds/us-ca.json` PARSEA en este punto? La 91 reporto que no es JSON
    valido. Si rompe de forma INTERMITENTE, el denominador de la serie oscila en
    cientos de fuentes y una lectura ingenua lo leeria como altas y bajas de
    feeds. Se mide en vez de suponerse."""
    r = subprocess.run(["git", "-C", RAIZ, "cat-file", "-p", f"{commit}:feeds/us-ca.json"],
                       capture_output=True)
    if r.returncode != 0:
        return "NO EXISTE en este punto"
    try:
        d = json.loads(r.stdout.decode("utf-8"))
    except Exception as e:
        return f"ILEGIBLE ({type(e).__name__})"
    n, con, _, _ = cuenta_fuentes(d)
    return f"OK ({n} fuentes, {con} con spdx)"

serie = []
rotos_todos = []
for m in meses:
    h, fecha = por_mes[m]
    nf, n, con, url, sin, rotos = mide(h)
    rotos_todos += [(m, r, e) for r, e in rotos]
    serie.append((m, h, nf, n, con, url, sin))
    pc = "    HUECO" if n == 0 else f"{100.0*con/n:>8.2f}%"
    print(f"  {m:<9}{h[:8]:<10}{nf:>9}{n:>9}{con:>10}{pc}{url:>11}{sin:>13}")

print()
print("  --- VEREDICTO DE `92-P3`, cláusula por cláusula ---")
pts = [s for s in serie if s[3] > 0]
print(f"  puntos con fuentes: {len(pts)}  (cláusula 2 pide historia recuperable)")
if pts:
    hoy = pts[-1][4]
    print(f"  cobertura de HOY ({pts[-1][0]}): {proporcion(pts[-1][4], pts[-1][3])}")
    print(f"  la mitad de hoy = {hoy/2:.1f} fuentes con SPDX")
    saltos = []
    for i in range(1, len(pts)):
        d = pts[i][4] - pts[i-1][4]
        saltos.append((d, pts[i-1][0], pts[i][0]))
    saltos.sort(reverse=True)
    print("  los 6 mayores SALTOS MENSUALES de cobertura absoluta:")
    for d, a, b in saltos[:6]:
        print(f"    {d:+6}  {a} -> {b}   ({100.0*d/hoy:.1f} % del valor de hoy)")
    mayor = saltos[0][0] if saltos else 0
    print(f"  cl.1 ¿un solo salto > la mitad de hoy ({hoy/2:.1f})? "
          f"{'SI -> ESCALON' if mayor > hoy/2 else 'NO -> RAMPA'}  (mayor salto = {mayor})")
    print(f"  => `92-P3` {'ACIERTA (escalon)' if mayor > hoy/2 else 'REFUTADA (es RAMPA)'}")
    # el salto MENSUAL puede esconder un salto por COMMIT: se mira tambien el commit
    print()
    print("  CONTROL: ¿el salto vive en UN COMMIT o repartido en el mes? Se mide el mes mayor")
    if saltos:
        _, ma, mb = saltos[0]
        h0 = por_mes[ma][0]; h1 = por_mes[mb][0]
        cms = git("log", "--reverse", "--format=%H %ad %s", "--date=short",
                  f"{h0}..{h1}", "--", "feeds").strip().split("\n")
        print(f"    commits de `feeds/` entre {ma} y {mb}: {len(cms)}")
        # 🔴 `92-D1`, CAZADO AQUI: la primera version escribia `mide(h0)[2:5]` y
        # comparaba `cur[1] - prev[1]`. `mide` devuelve
        # (n_ficheros, n_fuentes, con_spdx, url_sin_spdx, sin_licencia, rotos),
        # de modo que `[2:5]` es (con_spdx, url, sin) y `[1]` de esa rebanada es
        # LA CUENTA DE URL, no la de SPDX. El control diffeaba la serie
        # EQUIVOCADA y devolvia "ningun commit con salto positivo" -- que es
        # EXACTAMENTE LO QUE PARECE UNA AUSENCIA REAL. Se indexa el campo por
        # NOMBRE de posicion explicita y se deja la constante a la vista.
        I_CON_SPDX = 2
        prev = mide(h0)[I_CON_SPDX]
        mejor = (0, None)
        for linea in cms:
            hh = linea.split()[0]
            cur = mide(hh)[I_CON_SPDX]
            d = cur - prev
            if d > mejor[0]:
                mejor = (d, linea)
            prev = cur
        if mejor[1]:
            print(f"    MAYOR salto de un SOLO commit en ese mes: {mejor[0]:+}  -> {mejor[1][:88]}")
            print(f"    = {100.0*mejor[0]/hoy:.1f} % del valor de hoy")

print()
print(f"  ficheros JSON ILEGIBLES en toda la serie: {len(rotos_todos)}")
for m, r, e in rotos_todos[:6]:
    print(f"    {m}  {r}  -> {e}")

print()
print("=" * 96)
print("EL DENOMINADOR OSCILA, Y LA CAUSA ES UN SOLO FICHERO ROTO (obligacion 104)")
print("  La 91 publico que `feeds/us-ca.json` NO ES JSON VALIDO. Aqui se mide si rompe")
print("  SIEMPRE o A RATOS: si es a ratos, las subidas y bajadas de `fuentes` NO son")
print("  altas y bajas de feeds, son el fichero entrando y saliendo del denominador.")
print("=" * 96)
ant = None
for m, h, nf, n, con, url, sin in serie:
    e = usca(h)
    if e != ant:
        print(f"  {m}  {h[:8]}  fuentes={n:<6} -> us-ca.json: {e}")
        ant = e
