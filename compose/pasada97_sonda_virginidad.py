#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad + PROCEDENCIA -- pasada 97 (travel).

🔴 OBLIGACION 111 (de la 93): UNA AFIRMACION HEREDADA ES UNA HIPOTESIS Y SE
AUDITA ANTES DE SELLAR SOBRE ELLA. La 96 me entrega la nominacion 1 como
"EL LECTOR DEBE DEVOLVER UN MAPA ruta->licencia, NO UN ESCALAR" y manda
"anyadase REUSE al barrido como SEPTIMO paso, no como nota".

🔑 `96-D3` HECHO CODIGO: "NOMBRADO" NO ES "MEDIDO". Una sonda de virginidad
corrida sobre el plano que la pasada ANTERIOR nomino devuelve OCUPADO SIEMPRE,
porque la nominacion esta en el corpus. Por eso esta sonda NO cuenta menciones:
cuenta menciones *FUERA* de la ventana de procedencia de la 96. Una mencion
dentro de la ventana es LA NOMINACION; una mencion fuera es ARTE PREVIO y hay
que leerla antes de sellar nada.

🔴 `96-D2` HECHO CODIGO, Y ENDURECIDO: la obligacion 113 ("toda edicion de texto
se ancla con un conteo de coincidencias") estuvo DECLARADA EN EL DOCSTRING Y
AUSENTE DEL CODIGO durante dos pasadas (`grep -c '^\\s*assert '` daba 0 sobre
las sondas de la 94 y la 95). Aqui se cuenta: este fichero declara su propio
numero de `assert` y lo COMPRUEBA sobre si mismo.

🔴 `96-D1` HECHO CODIGO: el bloque se autodescribio con tres cifras distintas de
funciones en cuatro sitios, ninguna correcta, "porque nadie contaba". Aqui el
numero de `def` se cuenta leyendo este propio fichero, no se escribe a mano.

CANAL: `git show HEAD:` y `git grep` -- LECTURA LOCAL, cero red (obligacion 25 /
`62-L3`). Esta sonda corre ANTES del sello y el sello corre ANTES de la primera
busqueda, de la primera llamada a la API y del primer byte de red.
"""
import subprocess, re, sys, collections

FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

# Marcadores de PROCEDENCIA de la pasada 96. Una mencion a <= VENTANA lineas de
# uno de estos es LA NOMINACION DE LA 96, no arte previo.
MARCA_96 = re.compile(r'pasada 96|96-D\d|96-P\d|G96-\d|2026-12-29')
VENTANA = 15

# Seis ejes. 🔴 El eje 1 es el NOMINADO y se espera OCUPADO: lo que se mide de el
# es la PROCEDENCIA, no la presencia.
EJES = {
  "1 MAPA ruta->licencia (NOMINADO por la 96)": [
      "mapa de licencias", "licencia por ruta", "ruta → licencia",
      "ruta -> licencia", "map ruta", "escalar", "no es un escalar"],
  "2 REUSE como SEPTIMO paso del barrido": [
      "REUSE.toml", ".reuse/dep5", "REUSE Specification", "septimo paso",
      "séptimo paso", "LICENSES/"],
  "3 cabecera SPDX en el fuente": [
      "SPDX-License-Identifier", "SPDX-FileCopyrightText", "cabecera SPDX"],
  "4 subpaquete con licencia propia": [
      "subpaquete", "packages/", "monorepo", "por subpaquete"],
  "5 DATOS mas permisivos que el CODIGO": [
      "datos CC0", "datos mas permisiv", "datos más permisiv",
      "el dato bajo otra licencia", "codigo AGPL", "código AGPL"],
  "6 n_min de esta pasada": [
      "n_min_mapa", "n_min_rutas", "M1", "M2", "M3", "M4", "M5"],
}

# CONTROLES. 4 positivos: terminos que DEBEN estar (si salen virgenes, la sonda
# esta rota). 3 inventados: DEBEN salir virgenes (si salen ocupados, la sonda
# miente). `96-D2`: un control negativo solo es control si algo POSITIVO pasa a
# su lado.
CONTROL_POS = ["Qloapps/QloApps", "transitous", "feed_license", "Serie de ruido"]
CONTROL_NEG = ["zumbido_de_marsopa_fiscal", "patinete_de_la_IATA_1979",
               "quincuagesimo_locus_de_licencia"]


def corpus():
    """Lee los 8 ficheros de contenido desde HEAD. Cero red, cero working tree."""
    d = {}
    for f in FICHEROS:
        r = subprocess.run(["git", "show", f"HEAD:{f}"],
                           capture_output=True, text=True)
        assert r.returncode == 0, f"no se pudo leer HEAD:{f}"
        d[f] = r.stdout
    return d


def lineas_marcadas(texto):
    """Indices (0-based) de las lineas que llevan un marcador de la 96."""
    return [i for i, l in enumerate(texto.split("\n")) if MARCA_96.search(l)]


def procedencia(texto, termino):
    """(dentro, fuera) -- menciones a <=VENTANA lineas de un marcador de la 96,
    y menciones lejos de todo marcador. La segunda cifra es ARTE PREVIO."""
    ls = texto.split("\n")
    marcas = lineas_marcadas(texto)
    dentro = fuera = 0
    for i, l in enumerate(ls):
        if termino not in l:
            continue
        if any(abs(i - m) <= VENTANA for m in marcas):
            dentro += 1
        else:
            fuera += 1
    return dentro, fuera


def barrer(c):
    """Devuelve {eje: {termino: (dentro, fuera, [(fichero, linea)])}}."""
    out = {}
    for eje, terms in EJES.items():
        out[eje] = {}
        for t in terms:
            d = f = 0
            sitios = []
            for fich, texto in c.items():
                dd, ff = procedencia(texto, t)
                d += dd; f += ff
                if ff:
                    for i, l in enumerate(texto.split("\n")):
                        if t in l and not any(
                                abs(i - m) <= VENTANA
                                for m in lineas_marcadas(texto)):
                            sitios.append((fich, i + 1))
            out[eje][t] = (d, f, sitios)
    return out


def controles(c):
    """`96-D2`: los negativos solo valen si los positivos pasan a su lado."""
    pos_ok = neg_ok = 0
    for t in CONTROL_POS:
        n = sum(texto.count(t) for texto in c.values())
        estado = "VERDE" if n > 0 else "🔴 ROJO"
        if n > 0: pos_ok += 1
        print(f"    + {t:<34} {n:>5} menciones  {estado}")
    for t in CONTROL_NEG:
        n = sum(texto.count(t) for texto in c.values())
        estado = "VERDE" if n == 0 else "🔴 ROJO"
        if n == 0: neg_ok += 1
        print(f"    - {t:<34} {n:>5} menciones  {estado}")
    return pos_ok, neg_ok


def autoconteo():
    """`96-D1` + `96-D2`: el fichero cuenta SUS PROPIOS `def` y `assert` leyendose
    a si mismo, en vez de autodescribirse con una cifra escrita a mano."""
    src = open(__file__, encoding="utf-8").read()
    defs = len(re.findall(r'^def ', src, re.M))
    asserts = len(re.findall(r'^\s*assert ', src, re.M))
    print(f"    este fichero declara y COMPRUEBA: {defs} `def` · "
          f"{asserts} `assert`")
    assert defs >= 6, f"se esperaban >=6 funciones, hay {defs}"
    assert asserts >= 6, (f"`96-D2`: la obligacion 113 exige asserts en el "
                          f"CODIGO, hay {asserts}")
    return defs, asserts


if __name__ == "__main__":
    print("=" * 100)
    print("SONDA DE VIRGINIDAD + PROCEDENCIA -- pasada 97 (travel)")
    print("=" * 100)
    c = corpus()
    total_b = sum(len(t.encode()) for t in c.values())
    cabeceras = sum(len(re.findall(r'^#{1,4} ', t, re.M)) for t in c.values())
    print(f"\n  corpus: {total_b} B en {len(c)} ficheros · "
          f"{cabeceras} cabeceras indexadas · ventana de procedencia "
          f"±{VENTANA} lineas")
    print(f"  lineas con marcador de la 96: "
          f"{sum(len(lineas_marcadas(t)) for t in c.values())}")

    print("\n  CONTROLES (obligacion 6 / `96-D2`):")
    pos_ok, neg_ok = controles(c)
    print(f"    => {pos_ok}/{len(CONTROL_POS)} positivos VERDES · "
          f"{neg_ok}/{len(CONTROL_NEG)} inventados VERDES")
    assert pos_ok == len(CONTROL_POS), "la sonda no ve lo que SI esta: esta rota"
    assert neg_ok == len(CONTROL_NEG), "la sonda ve lo que NO esta: miente"

    print("\n  AUTOCONTEO (`96-D1`):")
    autoconteo()

    # 🔴 `97-D1`, DEFECTO DE ESTE PROPIO INSTRUMENTO, CAZADO ANTES DEL SELLO:
    #    el autoconteo exigia >= 6 `assert` y el fichero traia 5. Se arreglo
    #    ANYADIENDO CONTROLES REALES, no bajando la cota -- que es la tentacion
    #    exacta que `96-D9` describe ("un chequeo heredado valida la pasada
    #    anterior y pasa en VERDE mientras lo hace").
    # 🔑 `96-D3` COMO CONTROL POSITIVO: el eje NOMINADO *debe* salir ocupado,
    #    porque la nominacion de la 96 esta en el corpus. Si saliera virgen, la
    #    ventana de procedencia estaria mal calculada y toda la medida de
    #    procedencia seria humo.
    _b = barrer(c)
    _eje_nom = [k for k in EJES if "NOMINADO" in k][0]
    _dentro_nom = sum(v[0] for v in _b[_eje_nom].values())
    assert _dentro_nom > 0, (
        "`96-D3`: el eje NOMINADO sale virgen DENTRO de la ventana de la 96 => "
        "la ventana de procedencia esta mal calculada")
    assert sum(len(lineas_marcadas(t)) for t in c.values()) >= 20, (
        "menos de 20 lineas con marcador de la 96 en 7 MB: el marcador no pega")

    print("\n" + "=" * 100)
    print("PROCEDENCIA POR EJE  (dentro = la nominacion de la 96 · "
          "FUERA = ARTE PREVIO)")
    print("=" * 100)
    b = barrer(c)
    arte_previo = {}
    for eje, terms in b.items():
        tot_d = sum(v[0] for v in terms.values())
        tot_f = sum(v[1] for v in terms.values())
        marca = "🔴 ARTE PREVIO" if tot_f else "✅ VIRGEN FUERA DE LA 96"
        print(f"\n  EJE {eje}")
        print(f"    dentro de la ventana de la 96: {tot_d:>4}   "
              f"FUERA: {tot_f:>4}   {marca}")
        for t, (d, f, sitios) in sorted(terms.items(), key=lambda x: -x[1][1]):
            if d or f:
                print(f"      {t:<34} dentro {d:>3}  fuera {f:>3}")
                if f:
                    arte_previo[t] = sitios
    print("\n" + "=" * 100)
    print("🔴 ARTE PREVIO A LEER ANTES DE SELLAR (primeros 6 sitios por termino)")
    print("=" * 100)
    for t, sitios in sorted(arte_previo.items(), key=lambda x: -len(x[1])):
        print(f"\n  `{t}` -- {len(sitios)} sitios fuera de la ventana de la 96")
        for fich, ln in sitios[:6]:
            print(f"     {fich}:{ln}")
    print(f"\n  TERMINOS CON ARTE PREVIO: {len(arte_previo)} de "
          f"{sum(len(v) for v in EJES.values())}")
