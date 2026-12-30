#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Denominadores de la KB `travel` -- cota `135-P4` (nominacion 4 de la 134). CERO RED.

MOTIVO, medido por la 134: el sobre de la 133 cito **289 filas** y la 134 midio **323** sobre
ficheros sin cambios, porque la 133 lo conto con un `scratchpad/enum.py` **que no esta en el
repositorio**. Un denominador que no se puede re-correr no es un denominador: es una cita.

Imprime TODO numero que la pasada 135 publica. Si un numero de aqui no coincide con el escrito
en los ficheros, uno de los dos esta mal y el que manda es este.

    python3 -I compose/denominadores.py
"""
import os, re, json, glob, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CONTENIDO = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
             "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
MARCADOR = re.compile(r'NOASSERTION|SIN CONCESI[OÓ]N|SIN_CONCESION_LOCALIZABLE|'
                      r'sin concesi[oó]n localizable', re.I)
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+?)(?=[)\]\s`,/]|$)')

def jget(f, *ks):
    d = json.load(open(os.path.join(AQUI, f)))
    for k in ks: d = d[k]
    return d

def medidas():
    m = {}
    # --- corpus de cuerpos
    dirs = sorted(d for d in glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
    sellados = [d for d in dirs if not d.endswith("135_cuerpos")]
    nombres = {}
    for d in sellados:
        for f in os.listdir(d): nombres.setdefault(f, []).append(d)
    m["directorios de cuerpos (sellados)"] = len(sellados)
    m["ficheros en los directorios sellados"] = sum(len(os.listdir(d)) for d in sellados)
    m["nombres distintos (CORPUS SELLADO)"] = len(nombres)
    m["nombres en mas de un directorio"] = sum(1 for v in nombres.values() if len(v) > 1)
    # 🔴 pasada 138: la REPARACION retiro los 38 cuerpos mal archivados, asi que el valor
    # congelado de la 135 (36 fantasmas sobre 396 nombres) quedo OBSOLETO y este instrumento
    # lo GRITO -- que es exactamente para lo que `137-P3` lo construyo. La atribucion esta en
    # `pasada138_denominador.json`: 34 fantasmas + 3 tardios + 1 sobrevenido = 38 retirados,
    # 396 - 38 = 358. Se compara contra el denominador de la 138 y se conserva el de la 135
    # como HISTORIA, no se silencia ninguno.
    m["cuerpos FANTASMA `__master__` (135-D1, historico)"] = jget("pasada135_denominador.json", "fantasmas_sellado")
    m["cuerpos FANTASMA `__master__` (tras la reparacion 138)"] = jget("pasada138_denominador.json", "fantasmas_sellado")
    m["OBJETOS DISTINTOS REALES"] = jget("pasada135_denominador.json", "objetos_reales_sellado")
    m["cuerpos traidos por la 135"] = len(os.listdir(os.path.join(AQUI, "pasada135_cuerpos")))
    # --- lector
    m["desacuerdos titulo<->articulado (135-P1)"] = len(jget("pasada135_medida.json", "desacuerdos_reales"))
    m["residuo CONCEDE+sin familia, solo titulo"] = len(jget("pasada135_medida.json", "residuo_solo_titulo_sellado"))
    m["residuo CONCEDE+sin familia, con articulado"] = len(jget("pasada135_medida.json", "residuo_v7_sellado"))
    m["residuo, NUMERADOR de 135-P2 (sin SPDX)"] = len(jget("pasada135_medida.json", "residuo_v7_numerador"))
    m["rescatados por el articulado"] = len(jget("pasada135_medida.json", "rescatados_por_articulado"))
    m["veredictos que cambian con re.I (135-D5)"] = jget("pasada135_caja.json", "cambian")
    m["cuerpos con linea SPDX (135-M3)"] = jget("pasada135_spdx.json", "con_spdx")
    m["cuerpos que SOLO nombra el SPDX"] = len(jget("pasada135_spdx.json", "solo_spdx_los_nombra"))
    # --- celdas publicadas, CONTADAS AQUI sobre los ficheros vivos
    filas_marc, celdas = 0, 0
    for f in CONTENIDO:
        for linea in open(os.path.join(RAIZ, f), encoding="utf-8"):
            if linea.lstrip().startswith("|") and MARCADOR.search(linea) and SLUG.search(linea):
                filas_marc += 1
    m["filas de tabla con marcador y slug (VIVO)"] = filas_marc
    m["celdas contradichas (sellado por la 134)"] = jget("pasada134_filas.json", "celdas_contradichas")
    m["celdas de la tabla de desmentido (135-P3)"] = jget("pasada135_desmentido.json", "n")
    m["  de ellas, linea CONFIRMADA"] = jget("pasada135_desmentido.json", "confirmadas")
    m["  de ellas, RE-LOCALIZADAS"] = jget("pasada135_desmentido.json", "movidas")
    m["  de ellas, NO localizadas"] = jget("pasada135_desmentido.json", "no_localizadas")
    m["repos distintos en las 102"] = jget("pasada134_filas.json", "repos_distintos")
    # --- serie de ruido, LEIDA de los ficheros (nunca del campo de rotacion)
    viva = [int(x) for f in CONTENIDO for x in
            re.findall(r'Serie de ruido #(\d+)', open(os.path.join(RAIZ, f), encoding="utf-8").read())]
    censo = [int(x) for f in CONTENIDO for x in
             re.findall(r'Censo de ruido #(\d+)', open(os.path.join(RAIZ, f), encoding="utf-8").read())]
    m["Serie de ruido, maximo LEIDO (la viva)"] = max(viva) if viva else 0
    m["Censo de ruido, maximo LEIDO (OTRA serie)"] = max(censo) if censo else 0
    return m

if __name__ == "__main__":
    m = medidas()
    ancho = max(len(k) for k in m)
    print("DENOMINADORES DE `travel` -- re-contados ahora, no citados\n" + "=" * (ancho + 10))
    for k, v in m.items():
        print("%-*s  %6d" % (ancho, k, v))
    print("=" * (ancho + 10))
    # comprobaciones de consistencia: si una falla, el numero publicado esta mal
    fallos = []
    if m["nombres distintos (CORPUS SELLADO)"] - m["cuerpos FANTASMA `__master__` (tras la reparacion 138)"] \
       != jget("pasada138_denominador.json", "objetos_reales_sellado"):
        fallos.append("358 - fantasmas != objetos reales (denominador de la 138)")
    if m["celdas de la tabla de desmentido (135-P3)"] != m["celdas contradichas (sellado por la 134)"]:
        fallos.append("la tabla de desmentido no cubre las 102")
    if (m["  de ellas, linea CONFIRMADA"] + m["  de ellas, RE-LOCALIZADAS"]
            + m["  de ellas, NO localizadas"]) != m["celdas de la tabla de desmentido (135-P3)"]:
        fallos.append("confirmadas + movidas + perdidas != 102")
    if m["Serie de ruido, maximo LEIDO (la viva)"] >= m["Censo de ruido, maximo LEIDO (OTRA serie)"]:
        fallos.append("ojo: las dos series se han cruzado, revisar obligacion 124")
    print(("🔴 INCONSISTENCIAS: " + "; ".join(fallos)) if fallos else "CONSISTENCIA: OK")
    sys.exit(1 if fallos else 0)
