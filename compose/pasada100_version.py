#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`100-P2` -- devolver la VERSION a las filas de familia desnuda. Pasada 100.

Nominacion 3 de la 99. Denominador re-derivado antes de sellar (`100-M3b` = 60
repositorios distintos nombrados en las 95 celdas de familia desnuda).

🔴 `99-D7` APLICADO LITERAL: *"esta KB YA TIENE un lector por TITULO
   (`pasada78_licencia_por_titulo.py`) y escribi uno peor teniendolo."* Aqui se
   IMPORTA ese lector y solo se le anyade lo que no cubre:
     - `familia_por_titulo` resuelve la familia y, para las GNU, la version.
     - Apache/MPL/OSL/AFL las devuelve con version FIJA en el nombre: para esas
       se LEE la version de la linea `Version N.N`, no se asume.
     - `BSD` la devuelve DESNUDA: el numero de clausulas NO esta en el titulo,
       esta en la ESTRUCTURA (condiciones numeradas). Se declara como CANAL
       APARTE con su propia regla, porque no es una lectura de titulo.
     - `CC BY` y `EUPL` no estan en su tabla: se anyaden por titulo.

🔴 `curl -sI` es 403 (vigesimosegunda pasada).
"""
import re, os, sys, json, hashlib, subprocess, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

T78 = carga("compose/pasada78_licencia_por_titulo.py", "t78")

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "license","license.md","license.txt","licence","licence.md",
           "COPYING","COPYING.txt","COPYRIGHT","NOTICE","LICENSE-MIT","LICENSE-APACHE",
           "LICENSE.rst","docs/LICENSE","LICENSE-2.0.txt","MIT-LICENSE","MIT-LICENSE.txt"]
RAMAS = ["main","master"]

# --- lo que el lector de la 78 NO cubre ---------------------------------
# 🔴🔴 `100-D1`, DEFECTO MIO, Y ES EL DE SIEMPRE EN ESTA KB CON OTRA CARA.
#    Mi primer patron de CC BY era `Creative Commons Attribution`, y las TRES
#    celdas de CC BY salieron **SIN LINEA DE TITULO**. Leido el fichero:
#      `digital-cargo/...`  linea 1 = **"Attribution 4.0 International"**
#      `transitland/...`    linea 1 = **"Attribution 4.0 International"**
#      `MobilityData/gbfs`  linea 1 = "Creative Commons Legal Code"
#                           linea 2 = **"Attribution 3.0 Unported"**
#    🔑 **LA LINEA DE TITULO DE UNA CC BY NO CONTIENE NI "Creative" NI "Commons".**
#    El nombre de la licencia vive en la palabra `Attribution` + la version, y
#    `Creative Commons Legal Code` es un ENCABEZADO DE SERIE, no el titulo.
#    Es `Patron 130` otra vez: busque la familia por el nombre con que YO la
#    llamo (`CC BY`), no por el nombre con que el FICHERO se llama a si mismo.
#    🥇 Y el arreglo produjo el hallazgo de version que la nominacion 3 pide:
#    `MobilityData/gbfs` es **CC BY-3.0 Unported** y las otras dos **CC BY-4.0
#    International** -- DOS VERSIONES DISTINTAS en la misma familia desnuda.
TIT_EXTRA = [
    ("EUPL",   r"European Union Public Licence|EUPL"),
    ("CC BY",  r"^Attribution[- ](?:\d|ShareAlike|NonCommercial|NoDerivat)"
               r"|Creative Commons Attribution"),
    ("ODbL",   r"Open Database License|ODbL"),
]
# el titulo de una CC lleva su version en la PROPIA linea: "Attribution 4.0
# International". Se lee de ahi, no de una linea `Version N`.
RE_VER_CC = re.compile(r"^Attribution[\w-]*\s+(\d+(?:\.\d+)?)\s*"
                       r"(International|Unported|Generic)?", re.I)
RE_VER_LINEA = re.compile(r"\bVersion\s+(\d+(?:\.\d+)?)", re.I)
RE_VER_V     = re.compile(r"\bv\.?\s*(\d+(?:\.\d+)?)", re.I)

def baja(slug, ruta, rama):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{ruta}"
    d = "/tmp/_v100.bin"
    try:
        r = subprocess.run(["curl","-s","-o",d,"-w","%{http_code}",url],
                           capture_output=True, text=True, timeout=45)
    except subprocess.TimeoutExpired:
        return None
    if (r.stdout or "").strip() != "200": return None
    return open(d,"rb").read()

def sonda(slug):
    for rama in RAMAS:
        for g in GRAFIAS:
            b = baja(slug, g, rama)
            if b is not None: return b, f"{rama}/{g}"
    return None, None

def clausulas_bsd(blob):
    """CANAL APARTE, regla propia: las condiciones numeradas de una BSD son
    lineas que empiezan por `N.` dentro del articulado. 2-Clause, 3-Clause y
    4-Clause se distinguen por su NUMERO, no por el titulo."""
    t = blob
    m = re.search(r'\b(\d)[- ]Clause\b', t, re.I)          # a veces SI lo dice
    if m: return f"{m.group(1)}-Clause", "el propio texto lo nombra"
    n = len(re.findall(r'^\s*(\d)\.\s', t, re.M))
    tiene_endorse = bool(re.search(r'Neither the name|may not be used to endorse', t, re.I))
    tiene_adv     = bool(re.search(r'All advertising materials', t, re.I))
    if tiene_adv:     return "4-Clause", "cláusula de publicidad presente"
    if tiene_endorse: return "3-Clause", "cláusula de no-endoso presente"
    if n >= 2:        return "2-Clause", f"{n} condiciones numeradas, sin no-endoso"
    return None, f"no se pudo contar ({n} condiciones numeradas)"

def version_de(blob, fam_titulo):
    """Devuelve (familia_con_version, canal, nota)."""
    lineas = [l.strip() for l in blob.splitlines() if l.strip()]
    cab = lineas[:6]
    # 1) familias GNU: el lector de la 78 ya trae la version
    if re.match(r'^(GPL|AGPL|LGPL)-\d', fam_titulo or ""):
        return fam_titulo, "titulo-78", "versión en la línea Version N"
    if (fam_titulo or "").endswith("SIN VERSIÓN"):
        return fam_titulo, "titulo-78", "familia GNU sin línea de versión"
    # 2) extras por titulo
    for nombre, pat in TIT_EXTRA:
        for l in cab:
            if re.search(pat, l, re.I):
                v = None
                if nombre == "CC BY":
                    for l2 in cab:
                        mc = RE_VER_CC.match(l2)
                        if mc:
                            v = mc.group(1)
                            if mc.group(2): nota_cc = mc.group(2)
                            break
                for l2 in cab:
                    if v: break
                    m = RE_VER_LINEA.search(l2) or RE_VER_V.search(l2)
                    if m: v = m.group(1); break
                if v and "." not in v: v = f"{v}.0"
                return (f"{nombre}-{v}" if v else f"{nombre}-SIN VERSIÓN"), "titulo-extra", l[:60]
    # 3) BSD: canal estructural aparte
    if fam_titulo == "BSD":
        c, nota = clausulas_bsd(blob)
        return (f"BSD-{c}" if c else "BSD-SIN VERSIÓN"), "estructura-bsd", nota
    # 4) Apache / MPL / OSL / AFL: el nombre de la 78 trae version FIJA; se LEE
    m = re.match(r'^(Apache|MPL|OSL|AFL)-', fam_titulo or "")
    if m:
        fam = m.group(1)
        for l in cab:
            mv = RE_VER_LINEA.search(l) or RE_VER_V.search(l)
            if mv:
                v = mv.group(1); v = v if "." in v else f"{v}.0"
                return f"{fam}-{v}", "titulo-version-leida", l[:60]
        return f"{fam}-SIN VERSIÓN", "titulo-version-leida", "sin línea Version en la cabecera"
    # 5) familias sin version (MIT, ISC, Unlicense, 0BSD)
    if fam_titulo in ("MIT","ISC","Unlicense","0BSD"):
        return fam_titulo, "sin-version-posible", "la familia no tiene versión que omitir"
    return (fam_titulo or "SIN LÍNEA DE TÍTULO"), "no-resuelto", "—"

if __name__ == "__main__":
    T78._assert_controles()
    datos = json.load(open("compose/pasada100_desnudas_filas.json", encoding="utf-8"))
    slugs = sorted(datos["slugs"])
    filas = datos["filas"]
    print(f"`100-M3b` repositorios distintos a resolver: {len(slugs)}  (sellado: 60)\n")
    out = {}
    for i, s in enumerate(slugs, 1):
        b, ruta = sonda(s)
        if b is None:
            out[s] = {"estado":"SIN CONCESIÓN LEGIBLE", "ruta":None}
            print(f"  [{i:>2}/{len(slugs)}] 🔴 {s:<44} sin concesión legible "
                  f"({len(GRAFIAS)*2} sondas)")
            continue
        try: blob = b.decode("utf-8", "replace")
        except Exception: blob = ""
        ft = T78.familia_por_titulo(blob)
        fv, canal, nota = version_de(blob, ft)
        resuelta = bool(re.search(r'-\d', fv)) or canal == "sin-version-posible"
        out[s] = {"estado":"LEIDO", "ruta":ruta, "bytes":len(b),
                  "sha12":hashlib.sha256(b).hexdigest()[:12],
                  "familia_titulo":ft, "familia_version":fv,
                  "canal":canal, "nota":nota, "resuelta":resuelta}
        m = "✅" if resuelta else "⬜"
        print(f"  [{i:>2}/{len(slugs)}] {m} {s:<44} {fv:<22} [{canal}] {ruta} {len(b)} B")

    leidos = [v for v in out.values() if v["estado"] == "LEIDO"]
    res = [v for v in leidos if v.get("resuelta")]
    print("\n" + "="*78)
    print(f"  leídos            : {len(leidos)} de {len(slugs)}")
    print(f"  `100-P2` RESUELTOS: {len(res)} de {len(slugs)}  (bar sellado ≥ 36)"
          f"  -> {'✅ ACIERTO' if len(res) >= 36 else '🔴 REFUTADA'}")
    print("="*78)
    print("  por CANAL de resolución:")
    for c, n in collections.Counter(v["canal"] for v in leidos).most_common():
        print(f"     {c:<24} {n}")
    print("  por FAMILIA resuelta:")
    for f, n in collections.Counter(v["familia_version"] for v in leidos).most_common():
        print(f"     {f:<24} {n}")

    # `100-P2b`: filas corregibles = las que nombran un repo resuelto
    corr = [(f,i,fam,sl) for f,i,fam,sl in filas
            if out.get(sl,{}).get("resuelta") and
               out[sl]["familia_version"].split("-")[0].upper().replace(" ","") ==
               fam.upper().replace(" ","").replace("-","").replace("CCBY","CCBY")[:len(out[sl]["familia_version"].split("-")[0])].upper()]
    corr_amplio = [(f,i,fam,sl) for f,i,fam,sl in filas if out.get(sl,{}).get("resuelta")]
    print(f"\n  `100-P2b` filas que NOMBRAN un repo resuelto: {len(corr_amplio)} de {len(filas)}"
          f"  (bar sellado ≥ 20)  -> {'✅ ACIERTO' if len(corr_amplio) >= 20 else '🔴 REFUTADA'}")
    json.dump({"repos": out, "filas_corregibles": corr_amplio},
              open("compose/pasada100_version_resultado.json","w"), indent=1, ensure_ascii=False)
    print("  escrito compose/pasada100_version_resultado.json")
