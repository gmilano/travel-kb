#!/usr/bin/env python3
"""pasada 67 - PUERTA DE CALIDAD, COMO CODIGO (obligacion 7).
La prescripcion en prosa no es un instrumento. Los controles se asertan ANTES
de escanear el corpus (defecto de la pasada 54 de retail, heredado como regla).

Comprueba:
  1. placeholders reales (cabecera-como-dato) EXCLUYENDO bloques de codigo cercado
  2. ancla regional exacta ^## Opportunities by region$  == 1   (nunca por subcadena)
  3. frontmatter y vocabulario CERRADO de region
  4. tablas: 0 cabeceras-como-dato, 0 filas vacias, 0 tablas sin datos
  5. newline final
Uso: python3 -I pasada67_puerta.py <raiz_del_kb>
"""
import sys, os, re, hashlib

REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}
# Vocabulario de placeholder: SOLO tokens de plantilla. 'N/A' se excluye a proposito:
# la pasada 54 lo incluyo y marco como defecto celdas cuyo HALLAZGO es "no hay registro".
PLACEHOLDER = {"nombre", "repo", "licencia", "descripcion", "descripción",
               "name", "license", "description", "url", "tbd", "todo",
               "xxx", "lorem ipsum", "ejemplo", "placeholder", "foo", "bar"}

def despojar_cercados(texto):
    """Quita bloques ``` ... ``` para que los tests de la propia puerta y los
    ejemplos de codigo no se cuenten como datos del corpus (defecto 4 de la 54)."""
    fuera, dentro = [], False
    for linea in texto.split("\n"):
        if linea.lstrip().startswith("```"):
            dentro = not dentro
            fuera.append("")
            continue
        fuera.append("" if dentro else linea)
    return "\n".join(fuera)

def celdas(linea):
    s = linea.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in s[1:-1].split("|")]

def es_separador(cs):
    return cs is not None and all(re.fullmatch(r":?-{2,}:?", c or "") for c in cs if c != "")

def analiza_tablas(texto):
    """Devuelve (n_tablas, n_filas_datos, cabeceras_como_dato, filas_vacias, tablas_sin_datos).
    REGLA DE RANURA DE CABECERA, implementada y no comentada: la primera fila de una
    tabla es su CABECERA por posicion; solo se denuncia una fila de cabecera que
    aparezca DESPUES del separador, es decir, ocupando una ranura de DATOS."""
    lineas = texto.split("\n")
    n_tab = n_fil = vacias = sin_datos = 0
    cabeceras_dato = []
    i = 0
    while i < len(lineas):
        if celdas(lineas[i]) is not None and i + 1 < len(lineas) and es_separador(celdas(lineas[i + 1])):
            n_tab += 1
            i += 2
            datos = 0
            while i < len(lineas) and celdas(lineas[i]) is not None:
                cs = celdas(lineas[i])
                if not es_separador(cs):
                    datos += 1
                    n_fil += 1
                    if all(c == "" for c in cs):
                        vacias += 1
                    # cabecera-como-dato: TODA la fila son tokens de plantilla.
                    # Se cuenta UNA VEZ por fila (defecto 2 de la 54: doble conteo).
                    no_vacias = [c for c in cs if c != ""]
                    if no_vacias and all(
                        re.sub(r"[`*_]", "", c).strip().lower() in PLACEHOLDER for c in no_vacias
                    ):
                        cabeceras_dato.append((i + 1, lineas[i][:90]))
                i += 1
            if datos == 0:
                sin_datos += 1
        else:
            i += 1
    return n_tab, n_fil, cabeceras_dato, vacias, sin_datos

# ---------------- CONTROLES, ASERTADOS ANTES DEL CORPUS ----------------
def autotest():
    POS = [
        "| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n",
        "| a | b |\n| --- | --- |\n| TBD | TODO |\n",
        "| x | y |\n| --- | --- |\n| `name` | `license` |\n",
        "| x | y |\n| --- | --- |\n| placeholder | foo |\n",
        "| x | y |\n| --- | --- |\n| lorem ipsum | bar |\n",
    ]
    NEG = [
        # 1. cabecera legitima EN SU RANURA de cabecera -> jamas se denuncia
        "| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| mwgg/Airports | MIT | real |\n",
        # 2. 'N/A' como DATO legitimo: el hallazgo es que no hay registro
        "| region | registro |\n| --- | --- |\n| LATAM | N/A |\n",
        # 3. los propios tests de la puerta, dentro de un bloque cercado
        "```\n| Nombre | Repo |\n| --- | --- |\n| Nombre | Repo |\n```\n",
    ]
    for i, t in enumerate(POS, 1):
        _, _, cab, _, _ = analiza_tablas(despojar_cercados(t))
        assert len(cab) == 1, f"CONTROL POSITIVO {i} FALLO: esperaba 1, dio {len(cab)}"
    for i, t in enumerate(NEG, 1):
        _, _, cab, _, _ = analiza_tablas(despojar_cercados(t))
        assert len(cab) == 0, f"CONTROL NEGATIVO {i} FALLO: esperaba 0, dio {len(cab)}"
    print("CONTROLES: 5 positivos + 3 negativos ASERTADOS OK, antes de tocar el corpus")

def main(raiz):
    autotest()
    tot_t = tot_f = tot_v = tot_sd = 0
    reales = []
    ficheros = []
    for dp, _, fns in os.walk(raiz):
        if ".git" in dp.split(os.sep):
            continue
        for fn in sorted(fns):
            if fn.endswith(".md"):
                ficheros.append(os.path.join(dp, fn))
    print(f"\nCORPUS: {len(ficheros)} ficheros .md")
    sin_nl, fm_ok, fm_mal = [], 0, []
    for p in sorted(ficheros):
        raw = open(p, encoding="utf-8").read()
        if not raw.endswith("\n"):
            sin_nl.append(p)
        if raw.startswith("---\n"):
            fin = raw.find("\n---\n", 4)
            bloque = raw[4:fin] if fin > 0 else ""
            m = re.search(r"^region:\s*(.+?)\s*$", bloque, re.M)
            if m and m.group(1) in REGIONES:
                fm_ok += 1
            else:
                fm_mal.append((p, m.group(1) if m else "(sin region)"))
        else:
            fm_mal.append((p, "(sin frontmatter)"))
        t, f, cab, v, sd = analiza_tablas(despojar_cercados(raw))
        tot_t += t; tot_f += f; tot_v += v; tot_sd += sd
        for ln, txt in cab:
            reales.append(f"{os.path.relpath(p, raiz)}:{ln}: {txt}")

    mk = os.path.join(raiz, "intel", "market.md")
    txt = open(mk, encoding="utf-8").read()
    ancla = len(re.findall(r"^## Opportunities by region$", txt, re.M))
    laxa = txt.count("Opportunities by region") + txt.count("Oportunidades por")
    assert ancla == 1, f"ANCLA REGIONAL = {ancla}, DEBE SER 1"

    print(f"frontmatter con region del vocabulario CERRADO: {fm_ok}/{len(ficheros)}")
    for p, v in fm_mal:
        print(f"   [FRONTMATTER] {os.path.relpath(p, raiz)} -> {v!r}")
    print(f"newline final: {len(ficheros)-len(sin_nl)}/{len(ficheros)}")
    for p in sin_nl:
        print(f"   [SIN NEWLINE] {os.path.relpath(p, raiz)}")
    print(f"tablas={tot_t}  filas_de_datos={tot_f}  filas_vacias={tot_v}  tablas_sin_datos={tot_sd}")
    print(f"ancla ^## Opportunities by region$ = {ancla} (EXACTA)   |   subcadena laxa = {laxa}")
    print(f"\nPLACEHOLDERS REALES: {len(reales)}")
    for r in reales:
        print("   " + r)
    return 0 if not reales and tot_v == 0 and tot_sd == 0 else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
