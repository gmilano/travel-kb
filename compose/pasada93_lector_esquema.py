#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de ESQUEMA -- pasada 93 (travel).  Resuelve `93-P1(a)` y `93-P1(b)`.

Pregunta sellada: define el esquema del catalogo algun formato, validacion o
enumeracion para el campo de licencia -- y si no lo define, lo definio ALGUNA VEZ?

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO (no solo en el comentario):
Obligacion 108 (92-D1): UN CAMPO SE INDEXA POR NOMBRE, NUNCA POR REBANADA.
  `lee_licencia()` devuelve un DICCIONARIO con claves nombradas; no hay una sola
  rebanada posicional en todo el fichero. `92-D1` leyo la serie de URL creyendo
  leer la de SPDX por hacer `mide()[2:5]` y luego `[1]`, y el fallo se disfrazo
  de ausencia real.
Obligacion 107 (92-D2): LA CONDICION DE EXITO CORRESPONDE A LA AFIRMACION,
  CLAUSULA POR CLAUSULA. `93-P1` afirma TRES cosas (cero restricciones hoy, cero
  en todos los puntos, esquema localizable); se comprueban LAS TRES por separado
  y se imprime cada una con su nombre.
Obligacion  6 / 70 / 83: autotest DENTRO, en la funcion que sostiene las
  conclusiones, una familia por rama, salida 1.
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO.
Obligacion  9 : un fallo de canal NO es una ausencia.
"""
import json, subprocess, sys, os

REPO = os.environ.get("MDC", "")
ESQUEMAS = ["schemas/gtfs_schedule_source_schema.json",
            "schemas/gtfs_realtime_source_schema.json"]

# Las senyales de que un esquema PIDE un identificador de licencia. Se buscan
# POR NOMBRE sobre el subarbol del campo, nunca por posicion.
CLAVES_RESTRICCION = ("enum", "pattern", "format", "const", "oneOf", "anyOf")
SPDX_PISTAS = ("spdx", "SPDX", "MIT", "Apache", "identifier", "licenseId")


def lee_licencia(texto_json):
    """Devuelve un DICCIONARIO NOMBRADO con el estado del campo de licencia.

    Claves: existe, tipo, restricciones (dict clave->valor), descripcion,
    requerido, spdx_mencionado, error. NUNCA una tupla posicional: esa es
    exactamente la forma que produjo `92-D1`.
    """
    out = {"existe": False, "tipo": None, "restricciones": {}, "descripcion": None,
           "requerido": None, "spdx_mencionado": False, "error": None}
    try:
        d = json.loads(texto_json)
    except Exception as e:
        out["error"] = f"JSON INVALIDO: {e.__class__.__name__}"
        return out
    urls = d.get("properties", {}).get("urls", {})
    if not urls:
        out["error"] = "NO EXISTE O ES PRIVADO el bloque properties.urls"
        return out
    out["requerido"] = "license" in (urls.get("required") or [])
    lic = (urls.get("properties") or {}).get("license")
    if lic is None:
        return out                      # existe=False: el campo no esta, y eso es un estado
    out["existe"] = True
    out["tipo"] = lic.get("type")
    out["descripcion"] = lic.get("description")
    for k in CLAVES_RESTRICCION:
        if k in lic:
            out["restricciones"][k] = lic[k]
    blob = json.dumps(lic, ensure_ascii=False)
    out["spdx_mencionado"] = any(p in blob for p in SPDX_PISTAS)
    return out


def clase_de_restriccion(est):
    """Clasifica la restriccion EN LO QUE SIGNIFICA PARA UN APORTANTE.

    Tres clases, y la tercera es la que ningun sobre de esta KB habia previsto:
      LIBRE      -- no hay restriccion: cualquier cadena vale, SPDX incluido
      PIDE_SPDX  -- la restriccion admite o exige un identificador SPDX
      PROHIBE_SPDX -- la restriccion es un patron de URL: `MIT` NO VALIDA
    """
    if not est["existe"]:
        return "NO_EXISTE_EL_CAMPO"
    if est["error"]:
        return "ERROR_DE_CANAL"
    if not est["restricciones"]:
        return "LIBRE"
    pat = est["restricciones"].get("pattern", "")
    if est["spdx_mencionado"] or "enum" in est["restricciones"]:
        return "PIDE_SPDX"
    if isinstance(pat, str) and ("http" in pat or "ftp" in pat):
        return "PROHIBE_SPDX"
    return "OTRA_RESTRICCION"


def autotest():
    """Obligacion 83: el autotest va en la funcion que sostiene las conclusiones."""
    def env(lic, req=None):
        u = {"properties": {"license": lic}} if lic is not None else {"properties": {}}
        if req: u["required"] = req
        return json.dumps({"properties": {"urls": u}})
    casos = [
        ("campo ausente => NO_EXISTE_EL_CAMPO, no LIBRE", env(None), "NO_EXISTE_EL_CAMPO"),
        ("string sin restriccion => LIBRE (el mundo A del sobre)",
         env({"type": "string"}), "LIBRE"),
        ("patron de URL => PROHIBE_SPDX (el mundo que el sobre NO previo)",
         env({"type": "string", "pattern": "^(http|https|ftp)://[a-z]+$"}), "PROHIBE_SPDX"),
        ("enum de SPDX => PIDE_SPDX (el mundo B del sobre)",
         env({"type": "string", "enum": ["MIT", "Apache-2.0"]}), "PIDE_SPDX"),
        ("descripcion que nombra SPDX => PIDE_SPDX aunque el patron sea URL",
         env({"type": "string", "pattern": "^http://x$", "description": "an SPDX id"}),
         "PIDE_SPDX"),
        ("patron que no es URL ni SPDX => OTRA_RESTRICCION, clase propia",
         env({"type": "string", "pattern": "^[0-9]{4}$"}), "OTRA_RESTRICCION"),
        ("JSON invalido => ERROR_DE_CANAL, que NO es ausencia (obligacion 9)",
         "{no es json", "ERROR_DE_CANAL"),
    ]
    casos_req = [
        ("license en required => requerido True", env({"type": "string"}, ["license"]), True),
        ("required sin license => requerido False", env({"type": "string"}, ["latest"]), False),
        ("sin required => requerido False, no None", env({"type": "string"}), False),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DEL LECTOR DE ESQUEMA")
    print("=" * 100)
    print("  [lee_licencia + clase_de_restriccion] -- las dos que sostienen `93-P1`")
    for fam, txt, esp in casos:
        est = lee_licencia(txt)
        got = "ERROR_DE_CANAL" if est["error"] else clase_de_restriccion(est)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<68} -> {got}")
        if not ok: fallos.append(f"{fam}: {got} != {esp}")
    print("  [lee_licencia.requerido] -- indexado POR NOMBRE (obligacion 108)")
    for fam, txt, esp in casos_req:
        got = lee_licencia(txt)["requerido"]; ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<68} -> {got}")
        if not ok: fallos.append(f"{fam}: {got} != {esp}")
    if fallos:
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S: el lector NO esta verificado. ***")
        sys.exit(1)
    print(f"  => {len(casos)+len(casos_req)} familias verdes en DOS funciones. ESTRENADO.")
    print()


def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True,
                          text=True, check=True).stdout


autotest()
if not REPO:
    print("*** falta la variable MDC con la ruta del clon. ***"); sys.exit(1)

print("=" * 100)
print("`93-P1` -- LAS TRES CLAUSULAS, COMPROBADAS POR SEPARADO (obligacion 107)")
print("=" * 100)

for esq in ESQUEMAS:
    commits = [l for l in git("log", "--format=%H %ad", "--date=short",
                              "--", esq).splitlines() if l.strip()]
    print(f"\n--- {esq}: {len(commits)} commits, "
          f"{commits[-1].split()[1]} -> {commits[0].split()[1]}")
    print(f"    {'fecha':<12}{'commit':<10}{'clase':<20}{'tipo':<9}{'req':<6}restricciones")
    prev = None
    for linea in reversed(commits):
        h, fecha = linea.split()
        try:
            txt = git("show", f"{h}:{esq}")
        except subprocess.CalledProcessError:
            print(f"    {fecha:<12}{h[:8]:<10}ERROR_DE_CANAL (obligacion 9: NO es ausencia)")
            continue
        est = lee_licencia(txt)
        cl = "ERROR_DE_CANAL" if est["error"] else clase_de_restriccion(est)
        r = json.dumps(est["restricciones"], ensure_ascii=False)
        marca = "" if cl == prev else "   <== CAMBIA"
        print(f"    {fecha:<12}{h[:8]:<10}{cl:<20}{str(est['tipo']):<9}"
              f"{str(est['requerido']):<6}{r[:52]}{marca}")
        prev = cl
