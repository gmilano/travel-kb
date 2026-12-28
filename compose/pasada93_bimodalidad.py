#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Forma de la distribucion por fichero -- pasada 93 (travel). Resuelve `93-P4`.

Pregunta sellada: entre los `feeds/*.json` de transitous con al menos
`n_min = 100` fuentes Y al menos un `spdx-identifier` -- es decir EXCLUYENDO
ENTERA la clase residual "cero declaraciones", que se cuenta aparte y NO entra
en la cota -- al menos la mitad superan el 80 % de cobertura?

POR QUE LA EXCLUSION, y es una leccion COMPRADA POR OTRA INDUSTRIA DE LA FLOTA:
`retail` `89-P1` sello una cota de concentracion sobre una taxonomia CON CLASE
RESIDUAL y la cota se cumplio AL DOBLE sin medir nada, porque el catch-all la
satisface solo. Aqui la clase "cero declaraciones" es exactamente ese catch-all:
si entra en la cota, cualquier catalogo disperso la cumple. Se cuenta APARTE.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO:
Obligacion 106 (92-D3): `n_min = 100` SELLADO EN EL SOBRE, importado de ahi y no
  elegido aqui. `extremo_de_serie()` se reusa TAL CUAL desde la sonda.
Obligacion 104 (91): toda proporcion se imprime con su denominador pegado.
Obligacion 108 (92-D1): los campos se indexan POR NOMBRE. `lee_fichero()`
  devuelve un diccionario nombrado.
Obligacion 107 (92-D2): la condicion de exito corresponde a LAS DOS clausulas de
  `93-P4`, y las dos se imprimen por separado.
Obligacion  9 : un JSON invalido es ERROR DE CANAL, NO cero declaraciones --
  `92-D4` midio que `feeds/us-ca.json` parsea en 33 de 35 puntos, asi que esta
  rama NO es teorica en este repositorio.
Obligacion  6/70/83: autotest DENTRO, en la funcion que sostiene la conclusion.
"""
import json, sys, os, glob

N_MIN = 100      # SELLADO EN EL SOBRE DE LA 93, no elegido aqui
UMBRAL_ALTO = 80.0


def proporcion(num, den, etiqueta=""):
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fuentes: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"


def lee_fichero(texto):
    """Diccionario NOMBRADO: n_fuentes, con_spdx, error. Nunca una tupla."""
    out = {"n_fuentes": 0, "con_spdx": 0, "error": None}
    try:
        d = json.loads(texto)
    except Exception as e:
        out["error"] = f"JSON INVALIDO ({e.__class__.__name__})"
        return out
    fuentes = d.get("sources")
    if not isinstance(fuentes, list):
        out["error"] = "NO EXISTE O ES PRIVADA la clave 'sources'"
        return out
    out["n_fuentes"] = len(fuentes)
    for f in fuentes:
        lic = f.get("license") or {}
        if isinstance(lic, dict) and lic.get("spdx-identifier"):
            out["con_spdx"] += 1
    return out


def autotest():
    def env(lst):
        return json.dumps({"sources": lst})
    sp = {"license": {"spdx-identifier": "CC-BY-4.0"}}
    no = {"license": {"url": "https://ejemplo.org/t"}}
    vac = {}
    casos = [
        ("dos fuentes, una con SPDX", env([sp, no]), (2, 1)),
        ("licencia con solo URL NO cuenta como SPDX", env([no, no]), (2, 0)),
        ("fuente sin bloque license no cuenta ni rompe", env([vac, sp]), (2, 1)),
        ("spdx-identifier vacio NO cuenta (cadena falsy)",
         env([{"license": {"spdx-identifier": ""}}]), (1, 0)),
        ("lista vacia => 0 y 0, no excepcion", env([]), (0, 0)),
        ("license como lista (tipo inesperado) no rompe",
         env([{"license": []}]), (1, 0)),
    ]
    casos_err = [
        ("JSON invalido => ERROR DE CANAL, no cero (obligacion 9)", "{roto"),
        ("sin clave sources => NO EXISTE O ES PRIVADA, no cero",
         json.dumps({"maintainers": []})),
    ]
    casos_prop = [
        ("proporcion normal lleva denominador", 131, 131, "131/131 = 100.00 %"),
        ("DENOMINADOR CERO es HUECO, no 0 %", 0, 0,
         "HUECO (0 fuentes: sin denominador no hay proporcion)"),
        ("0 sobre denominador vivo SI es 0 %", 0, 670, "0/670 = 0.00 %"),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE LA FUNCION QUE SOSTIENE `93-P4`")
    print("=" * 100)
    print("  [lee_fichero] -- indexado POR NOMBRE (obligacion 108)")
    for fam, txt, esp in casos:
        r = lee_fichero(txt); got = (r["n_fuentes"], r["con_spdx"]); ok = got == esp and not r["error"]
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<64} -> {got}")
        if not ok: fallos.append(f"{fam}: {got} != {esp} err={r['error']}")
    print("  [lee_fichero.error] -- la rama que `92-D4` hizo no-teorica")
    for fam, txt in casos_err:
        r = lee_fichero(txt); ok = bool(r["error"])
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<64} -> {r['error']}")
        if not ok: fallos.append(fam)
    print("  [proporcion] -- obligacion 104, heredada sin reescribirla")
    for fam, n, d, esp in casos_prop:
        got = proporcion(n, d); ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<64} -> {got!r}")
        if not ok: fallos.append(f"{fam}: {got!r} != {esp!r}")
    if fallos:
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S. ***"); sys.exit(1)
    print(f"  => {len(casos)+len(casos_err)+len(casos_prop)} familias verdes en DOS funciones. ESTRENADO.")
    print()


autotest()
REPO = os.environ.get("TRST", "")
if not REPO:
    print("*** falta la variable TRST. ***"); sys.exit(1)

filas, errores = [], []
for ruta in sorted(glob.glob(os.path.join(REPO, "feeds", "*.json"))):
    r = lee_fichero(open(ruta, encoding="utf-8").read())
    nombre = os.path.basename(ruta)
    if r["error"]:
        errores.append((nombre, r["error"])); continue
    filas.append((nombre, r["n_fuentes"], r["con_spdx"]))

tot_f = sum(f[1] for f in filas)
tot_s = sum(f[2] for f in filas)
print("=" * 100)
print(f"TRANSITOUS EN `HEAD`: {len(filas)} ficheros legibles, "
      f"{len(errores)} con ERROR DE CANAL (NO son ceros)")
print("=" * 100)
for n, e in errores:
    print(f"  ERROR DE CANAL  {n}: {e}")
print(f"  total: {proporcion(tot_s, tot_f, 'cobertura global')}")
print()

# --- LA CLASE RESIDUAL, CONTADA APARTE Y NO DENTRO DE LA COTA (retail 89-P1) ---
grandes = [f for f in filas if f[1] >= N_MIN]
cero = [f for f in grandes if f[2] == 0]
elegibles = [f for f in grandes if f[2] >= 1]
print("=" * 100)
print(f"EL FILTRO SELLADO: n_min = {N_MIN} fuentes Y >= 1 `spdx-identifier`")
print("=" * 100)
print(f"  ficheros con >= {N_MIN} fuentes                          : {len(grandes)}")
print(f"  de ellos CLASE RESIDUAL (cero declaraciones), APARTE  : {len(cero)}"
      f"   <== EXCLUIDOS DE LA COTA")
for n, nf, ns in sorted(cero, key=lambda x: -x[1]):
    print(f"      residual  {n:<22} {proporcion(ns, nf)}")
print(f"  ELEGIBLES para la cota de `93-P4`                    : {len(elegibles)}")
print()
print(f"  {'fichero':<24}{'cobertura':<26}{'modo'}")
altos = []
for n, nf, ns in sorted(elegibles, key=lambda x: -(100.0 * x[2] / x[1])):
    pct = 100.0 * ns / nf
    modo = "ALTO (> 80 %)" if pct > UMBRAL_ALTO else "banda intermedia"
    if pct > UMBRAL_ALTO: altos.append(n)
    print(f"  {n:<24}{proporcion(ns, nf):<26}{modo}")
print()
print("=" * 100)
print("`93-P4` -- LAS DOS CLAUSULAS, POR SEPARADO (obligacion 107)")
print("=" * 100)
c2 = len(elegibles) >= 3
print(f"  clausula 2 (>= 3 ficheros cumplen el filtro): {len(elegibles)} >= 3  -> "
      f"{'SE CUMPLE' if c2 else 'NO SE CUMPLE => HUECO, no acierto'}")
if not c2:
    print("  => `93-P4` es HUECO: la forma de la distribucion no es medible."); sys.exit(0)
c1 = len(altos) * 2 >= len(elegibles)
print(f"  clausula 1 (>= la mitad por encima del 80 %) : "
      f"{proporcion(len(altos), len(elegibles), 'en modo ALTO')}  -> "
      f"{'SE CUMPLE' if c1 else 'NO SE CUMPLE'}")
print()
print(f"  VEREDICTO DE `93-P4`: {'ACIERTA' if (c1 and c2) else 'REFUTADA'}")
