#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🥇🥇🥇 EL LECTOR ARREGLADO -- pasada 102 (travel). Nominacion 1 de la 101.

DEFECTO HEREDADO (`101-M5`, probado con fixturas por la 101 y NO arreglado por ella):

    RE_METRICA = r'[,;]?\\s*\\b[0-9][0-9.,\\xa0 ]*\\s*B\\b.*$'

`\\b[0-9]` engancha el `2` de `Apache-2.0` porque `-` abre frontera de palabra, y la
clase `[0-9.,\\xa0 ]*` **admite la COMA**, con lo que cruza el separador y se come
`.0, 11.357 ` hasta la `B`. La celda pierde su version:

    "Apache-2.0, 11.357 B c71d239df917"  ->  "Apache-"  -> strip -> "Apache"

🔑 EL ARREGLO NO ES EL QUE LA NOMINACION 1 PROPONIA, y se dice por que.
   La nominacion proponia (a) exigir separador `[,;]` + espacio, o (b) un lookbehind
   que prohiba arrancar dentro de un token alfanumerico. **Las dos se midieron y las
   dos se quedan cortas** (ver `variantes()`):
     · VARIANTE A (solo lookbehind `(?<![\\w.\\-])`): arregla `Apache-2.0` y NO arregla
       `CC BY 4.0` ni `PolyForm Noncommercial 1.0.0`, **porque ahi la version va
       separada del nombre por un ESPACIO, no por un guion**. 2 de 15 fixturas rojas.
     · VARIANTE B (separador `[,;]` OBLIGATORIO): 0 fixturas rojas **pero fragmenta
       141 celdas** que publican la metrica sin coma (`MIT 1.089 B`,
       `Apache-2.0 11 351 B`) y SUBE los valores distintos de 510 a 554.
     · VARIANTE C, la adoptada: **se saca la COMA de la clase del numero.** En este
       corpus el separador de millares de una cifra de bytes es `.` o un espacio
       (`11.357 B`, `11 351 B`), **nunca una coma**; la coma es SIEMPRE el separador
       entre el valor y su metrica. El numero deja de poder cruzar la coma y la
       version sobrevive sola, con o sin separador.

🔴 OBLIGACION 121 (de `101-D3`): una coincidencia EXACTA con la medicion anterior es
   firma de defecto determinista, no de reproducibilidad. Por eso este fichero no
   re-deriva con el instrumento heredado: REIMPLEMENTA y publica LAS DOS LECTURAS
   LADO A LADO sobre las mismas celdas.
🔴 NOMINACION 3 DE LA 101: ningun bar se sella sobre un denominador que no haya pasado
   fixtura con control POSITIVO y NEGATIVO en la misma pasada. Las 15 fixturas corren
   ANTES del censo y 5 de ellas son controles NEGATIVOS (familias que de verdad estan
   desnudas, y que el arreglo NO debe "rescatar").
📌 CERO RED. `open()` sobre el clon local, nada mas.
"""
import re, sys, json, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

FAM = carga("compose/pasada99_familias_publicadas.py", "fam102")
DES = carga("compose/pasada100_desnudas.py", "des102")

# ---- EL ARREGLO (variante C): la coma NO pertenece al numero ----------
RE_METRICA_102 = re.compile(r'[,;]?\s*(?<![\w.\-])[0-9][0-9.\xa0\u202f ]*\s*B\b.*$', re.I)
# variantes medidas y descartadas, conservadas para que el descarte sea auditable
RE_VAR_A = re.compile(r'[,;]?\s*(?<![\w.\-])[0-9][0-9.,\xa0\u202f ]*\s*B\b.*$', re.I)
RE_VAR_B = re.compile(r'(?:[,;]\s*|^)(?<![\w.\-])[0-9][0-9.,\xa0\u202f ]*\s*B\b.*$', re.I)

def _vd(celda, rx):
    s = FAM.desmarca(celda)
    s = FAM.RE_PAREN.sub("", s)
    s = rx.sub("", s)
    s = FAM.RE_HUELLA.sub("", s)
    s = FAM.RE_RUTA_CITADA.sub("", s)
    s = FAM.RE_COLA.sub("", s)
    return s.strip(" .,;/-")

def valor_declarado_102(celda):
    return _vd(celda, RE_METRICA_102)

# ---- FIXTURAS: 7 heredadas de la 101 + 8 nuevas de la 102 -------------
FIX = [
 ("**Apache-2.0**, 11.357 B `c71d239df917`",  "Apache-2.0",   "POSITIVO heredado: version + metrica"),
 ("**Apache-2.0**",                           "Apache-2.0",   "POSITIVO heredado: version sin metrica"),
 ("**Apache**, 11.357 B `c71d239df917`",      "Apache",       "NEGATIVO heredado: desnuda DE VERDAD + metrica"),
 ("**Apache**",                               "Apache",       "NEGATIVO heredado: desnuda DE VERDAD"),
 ("**EUPL-1.2**, 13.818 B / `15ccc20698d9`",  "EUPL-1.2",     "POSITIVO heredado: la que la 101 escribio"),
 ("**GPL-3.0**, 35.149 B",                    "GPL-3.0",      "POSITIVO heredado: GPL con metrica"),
 ("**MIT**, 1.074 B `18590907f84a`",          "MIT",          "NEGATIVO heredado: MIT no tiene version"),
 ("**BSD-3-Clause**, 1.512 B",                "BSD-3-Clause", "POSITIVO nuevo: familia con guiones y digito"),
 ("**CC BY 4.0**, 18.714 B",                  "CC BY 4.0",    "POSITIVO nuevo: version tras ESPACIO, no guion"),
 ("**AGPL-3.0** (34.524 B leidos)",           "AGPL-3.0",     "POSITIVO nuevo: metrica DENTRO de parentesis"),
 ("11.357 B `c71d239df917`",                  "",             "NEGATIVO nuevo: celda que es SOLO metrica"),
 ("**PolyForm Noncommercial 1.0.0**, 4.956 B","PolyForm Noncommercial 1.0.0","POSITIVO nuevo: TRES grupos de version"),
 ("**Apache-2.0** 11 351 B",                  "Apache-2.0",   "POSITIVO nuevo: millares por ESPACIO, sin coma"),
 ("**MIT** 1.089 B",                          "MIT",          "NEGATIVO nuevo: metrica sin separador"),
 ("**CC BY 4.0**",                            "CC BY 4.0",    "NEGATIVO nuevo: la `B` de `BY` no es la unidad"),
]

def fixturas(verbose=True):
    res = {}
    for nombre, rx in (("heredado", None), ("A", RE_VAR_A), ("B", RE_VAR_B), ("C", RE_METRICA_102)):
        fallos = []
        for celda, esperado, clase in FIX:
            obt = FAM.valor_declarado(celda) if rx is None else _vd(celda, rx)
            if obt != esperado: fallos.append((clase, celda, esperado, obt))
        res[nombre] = fallos
    if verbose:
        print("="*88)
        print("  FIXTURAS (nominacion 3 de la 101): 10 controles POSITIVOS + 5 NEGATIVOS")
        print("="*88)
        for nombre in ("heredado", "A", "B", "C"):
            f = res[nombre]
            marca = "✅" if not f else "🔴"
            print(f"  {marca} lector {nombre:<9} fallan {len(f)} de {len(FIX)}")
            for clase, celda, esp, obt in f:
                print(f"       [{clase}] {celda!r}\n           esperado {esp!r}  obtenido {obt!r}")
    return res

def censo(verbose=True):
    celdas, tablas = FAM.celdas_de_columna_licencia()
    VERS = {"Apache","GPL","AGPL","LGPL","EUPL","MPL","BSD","CC BY"}
    v_old, v_new = collections.Counter(), collections.Counter()
    d_old, d_new = collections.Counter(), collections.Counter()
    cambian, donde_new = [], collections.defaultdict(list)
    for c, f, i in celdas:
        a, b = FAM.valor_declarado(c), valor_declarado_102(c)
        if a and len(a) <= 60:
            v_old[a] += 1
            fam, _ = DES.desnuda(a)
            if fam: d_old[fam] += 1
        if b and len(b) <= 60:
            v_new[b] += 1; donde_new[b].append((f, i))
            fam, _ = DES.desnuda(b)
            if fam: d_new[fam] += 1
        if a != b: cambian.append((f, i, a, b))
    sub_old = {k: n for k, n in d_old.items() if k in VERS}
    sub_new = {k: n for k, n in d_new.items() if k in VERS}
    # residuo: celdas que AUN conservan una metrica tras el arreglo
    resid = [(f, i, valor_declarado_102(c)) for c, f, i in celdas
             if re.search(r'[0-9][0-9.\xa0\u202f ]*\s*B\b', valor_declarado_102(c))]
    out = dict(
        celdas=len(celdas), tablas=tablas,
        distintos_viejo=len(v_old), distintos_nuevo=len(v_new),
        desnudas_viejo=sum(d_old.values()), desnudas_nuevo=sum(d_new.values()),
        desnudas_versionables_viejo=sum(sub_old.values()),
        desnudas_versionables_nuevo=sum(sub_new.values()),
        desglose_viejo=dict(d_old), desglose_nuevo=dict(d_new),
        sub_viejo=sub_old, sub_nuevo=sub_new,
        cambian=len(cambian), residuo_con_metrica=len(resid),
        muestra_cambian=cambian[:40],
        donde_versionables={k: donde_new[k] for k in []},
    )
    # localizacion por CONTENIDO de las desnudas versionables que QUEDAN (obligacion 120)
    quedan = []
    for c, f, i in celdas:
        b = valor_declarado_102(c)
        if not b or len(b) > 60: continue
        fam, _ = DES.desnuda(b)
        if fam in VERS: quedan.append((f, i, fam, c.strip()[:110]))
    out["quedan_versionables"] = quedan
    if verbose:
        print("\n" + "="*88)
        print("  CENSO, LAS DOS LECTURAS LADO A LADO SOBRE LAS MISMAS CELDAS (obligacion 121)")
        print("="*88)
        print(f"  tablas con columna de licencia: {tablas} · celdas bajo ella: {len(celdas)}")
        print(f"  valores declarados distintos   HEREDADO {len(v_old):>5}   ARREGLADO {len(v_new):>5}")
        print(f"  celdas de FAMILIA DESNUDA      HEREDADO {sum(d_old.values()):>5}   ARREGLADO {sum(d_new.values()):>5}")
        print(f"  ... de ellas en las 8 familias VERSIONABLES:")
        print(f"                                 HEREDADO {sum(sub_old.values()):>5}   ARREGLADO {sum(sub_new.values()):>5}")
        print(f"  celdas cuya lectura CAMBIA     {len(cambian)}")
        print(f"  celdas que AUN conservan metrica tras el arreglo: {len(resid)}")
        print(f"\n  desglose ARREGLADO (obligacion 118, con su suma):")
        for fam, n in d_new.most_common():
            marca = "  <= VERSIONABLE" if fam in VERS else ""
            print(f"    {fam:<20} {n:>5}{marca}")
        print(f"    {'SUMA':<20} {sum(d_new.values()):>5}")
        print(f"\n  🔴 LAS QUE QUEDAN DE VERDAD (familias versionables), localizadas por CONTENIDO:")
        for f, i, fam, c in quedan:
            print(f"    {f}:{i} [{fam}] {c}")
    return out

if __name__ == "__main__":
    fx = fixturas()
    res = censo()
    res["fixturas_total"] = len(FIX)
    res["fixturas_fallan"] = {k: len(v) for k, v in fx.items()}
    json.dump(res, open("compose/pasada102_lector_resultado.json", "w"),
              indent=1, ensure_ascii=False, default=str)
    print("\n  escrito compose/pasada102_lector_resultado.json")
