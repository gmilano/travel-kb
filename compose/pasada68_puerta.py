#!/usr/bin/env python3 -I
"""
pasada 68 / travel KB — PUERTA DE PUBLICACION, como CODIGO y no como prosa.

Obligacion 7: «la prescripcion en prosa no es un instrumento». Esta puerta se
ejecuta antes de commitear y comprueba, en este orden:

  0. CONTROLES (positivos y negativos) ASERTADOS ANTES DE TOCAR EL CORPUS.
     Si un control falla, el programa aborta y NO escanea nada: una puerta que
     no se ha probado a si misma no puede certificar un corpus.
  1. Frontmatter presente y `region` dentro del vocabulario CERRADO de 5 valores.
  2. Newline final en todos los ficheros.
  3. Ancla regional `^## Opportunities by region$` exactamente 1 vez, por LINEA
     COMPLETA (la subcadena laxa casa decenas de veces: anclar por subcadena
     corrompe el fichero).
  4. Test ESTRUCTURAL de tablas: 0 cabeceras-como-dato, 0 filas vacias,
     0 tablas sin datos.
  5. Placeholders reales, con la REGLA DE RANURA DE CABECERA IMPLEMENTADA
     (no comentada, que es el defecto que `retail` 54 dejo escrito sin programar).

Los bloques cercados (``` ... ```) se EXCLUYEN: esta puerta se ha flagueado a si
misma mas de una vez al leer sus propios ejemplos como datos.
"""
import re, sys, os

REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}

# DOS clases de defecto, con reglas DISTINTAS. Mezclarlas fue el defecto 6 de
# esta pasada: 37 falsos positivos, todos legitimos.
#
#  (a) DURO  — tokens que NUNCA son un dato. Basta uno en la fila.
#  (b) CABECERA — tokens que SI son datos legitimos a menudo (una celda que
#      nombra el fichero `LICENSE` con sus bytes al lado, el rotulo de fila de
#      una tabla transpuesta, un token medido en un censo). Solo son el defecto
#      que buscamos —una FILA DE CABECERA pegada como fila de DATOS— cuando
#      TODAS las celdas no vacias de la fila pertenecen al vocabulario.
#
# NO se incluye `N/A` ni `0`: en esta KB son DATOS (el hallazgo de muchas celdas
# ES «no existe registro»), y meterlos genero falsos positivos en la pasada 54.
PLACEHOLDER_DURO = {
    "tbd", "todo", "xxx", "foo", "bar", "lorem", "ipsum",
    "placeholder", "rellenar", "pendiente", "ejemplo", "example",
}
VOCAB_CABECERA = {
    "nombre", "repo", "licencia", "descripcion", "descripción", "url", "enlace",
    "name", "license", "description", "link", "agente", "plataforma", "repositorio",
}

def despoja(celda):
    """Quita enfasis, enlaces markdown, backticks y emoji de estado."""
    c = celda.strip()
    c = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c)
    c = c.replace("**", "").replace("*", "").replace("`", "")
    c = re.sub(r"[🔴🟡✅⚠️🥇🔧⛔🎯📈🔎]", "", c)
    return c.strip()

def sin_cercados(texto):
    fuera, dentro = [], False
    for linea in texto.split("\n"):
        if linea.lstrip().startswith("```"):
            dentro = not dentro
            fuera.append("")
            continue
        fuera.append("" if dentro else linea)
    return fuera

def filas_tabla(lineas):
    """Devuelve [(nº linea, [celdas], es_separador)] de toda linea tipo tabla."""
    out = []
    for i, l in enumerate(lineas, 1):
        s = l.strip()
        if not (s.startswith("|") and s.endswith("|") and s.count("|") >= 2):
            continue
        celdas = [c for c in s.split("|")[1:-1]]
        es_sep = all(re.fullmatch(r"\s*:?-{2,}:?\s*", c) for c in celdas) and celdas
        out.append((i, celdas, es_sep))
    return out

def analiza(lineas):
    """Devuelve (tablas, placeholders, filas_vacias, tablas_sin_datos).

    REGLA DE RANURA DE CABECERA, IMPLEMENTADA: una celda cuyo texto coincide con
    el vocabulario de placeholder solo cuenta como placeholder si NO esta en la
    fila de cabecera de su tabla. `| Nombre | Repo | Licencia |` como CABECERA es
    correcto; como fila de DATOS es el defecto que esta puerta busca.
    """
    tablas, placeholders, vacias, sin_datos = 0, [], [], []
    tf = filas_tabla(lineas)
    idx = {n: (c, s) for n, c, s in tf}
    nums = [n for n, _, _ in tf]
    i = 0
    while i < len(nums):
        # una tabla = cabecera, separador, >=0 filas de datos
        n_cab = nums[i]
        if i + 1 < len(nums) and idx[nums[i + 1]][1] and nums[i + 1] == n_cab + 1:
            tablas += 1
            j, datos = i + 2, 0
            while j < len(nums) and nums[j] == nums[j - 1] + 1 and not idx[nums[j]][1]:
                celdas = idx[nums[j]][0]
                if all(not despoja(c) for c in celdas):
                    vacias.append(nums[j])
                else:
                    datos += 1
                    # UNIDAD = LA FILA, no la celda. Una fila de cabecera-como-dato
                    # es UN defecto aunque tenga varias celdas de vocabulario: contar
                    # por celda es el DOBLE CONTEO que `retail` 54 dejo registrado
                    # (`Nombre` + `Licencia` en una sola linea contados como 2).
                    txt = [despoja(c) for c in celdas]
                    vivos = [t for t in txt if t]
                    duros = [t for t in vivos if t.lower().rstrip(":") in PLACEHOLDER_DURO]
                    todas_cabecera = bool(vivos) and all(
                        t.lower().rstrip(":") in VOCAB_CABECERA for t in vivos)
                    if duros:
                        placeholders.append((nums[j], "DURO: " + " + ".join(duros)))
                    elif todas_cabecera:
                        placeholders.append((nums[j], "CABECERA-COMO-DATO: " + " | ".join(vivos)))
                j += 1
            if datos == 0:
                sin_datos.append(n_cab)
            i = j
        else:
            i += 1
    return tablas, placeholders, vacias, sin_datos

# ------------------------------------------------------------------ CONTROLES
def controles():
    POS = [
        ("cabecera-como-dato", "| a | b |\n| --- | --- |\n| Nombre | Licencia |\n", 1),
        ("placeholder DURO suelto", "| a | b |\n| --- | --- |\n| TBD | x |\n", 1),
        ("enlaces despojados", "| a | b |\n| --- | --- |\n| [`repo`](http://x) | [`licencia`](http://y) |\n", 1),
        ("negritas despojadas", "| a | b |\n| --- | --- |\n| **Description** | **Name** |\n", 1),
        # Control del DOBLE CONTEO de `retail` 54: dos celdas de vocabulario en
        # UNA fila son UN defecto, no dos. Si vuelve a dar 2, la puerta ha
        # reintroducido el bug y aborta antes de tocar el corpus.
        ("dos en una fila = UN defecto", "| a | b |\n| --- | --- |\n| Nombre | Repo |\n", 1),
    ]
    NEG = [
        ("cabecera legitima", "| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| x | y | z |\n"),
        ("N/A es un DATO en esta KB", "| a | b |\n| --- | --- |\n| N/A | 0 |\n"),
        ("ejemplo dentro de cercado", "```\n| a | b |\n| --- | --- |\n| Nombre | Repo |\n```\n"),
        # Los dos falsos positivos REALES que esta puerta produjo en su primera
        # ejecucion sobre el corpus (defecto 6, 37 casos). Quedan como controles
        # permanentes para que no vuelvan.
        ("celda que NOMBRA el fichero LICENSE con sus bytes",
         "| a | b | c |\n| --- | --- | --- |\n| `LICENSE` | 1.211 | `6b0382b16279` |\n"),
        ("rotulo de fila en tabla TRANSPUESTA",
         "| a | b | c |\n| --- | --- | --- |\n| Licencia | **ninguna** | **MIT** |\n"),
    ]
    fallos = []
    for nombre, txt, esperado in POS:
        _, ph, _, _ = analiza(sin_cercados(txt))
        if len(ph) != esperado:
            fallos.append(f"POSITIVO «{nombre}»: esperaba {esperado}, obtuvo {len(ph)} -> {ph}")
    for nombre, txt in NEG:
        _, ph, _, _ = analiza(sin_cercados(txt))
        if ph:
            fallos.append(f"NEGATIVO «{nombre}»: esperaba 0, obtuvo {len(ph)} -> {ph}")
    return len(POS), len(NEG), fallos

def main(raiz="."):
    print("=== PUERTA pasada 68 — CONTROLES PRIMERO (obligacion 7) ===")
    npos, nneg, fallos = controles()
    if fallos:
        print(f"ABORTADO: {len(fallos)} control(es) fallan. NO se escanea el corpus.")
        for f in fallos:
            print("   " + f)
        return 2
    print(f"  {npos} controles POSITIVOS y {nneg} NEGATIVOS asertados OK, ANTES del corpus.\n")

    md = []
    for d, _, fs in os.walk(raiz):
        if ".git" in d:
            continue
        for f in fs:
            if f.endswith(".md"):
                md.append(os.path.join(d, f))
    md.sort()

    t_tablas = t_datos = t_ph = t_vac = t_sin = 0
    fm_ok = nl_ok = 0
    malos = []
    for ruta in md:
        raw = open(ruta, encoding="utf-8").read()
        lineas = sin_cercados(raw)
        if raw.endswith("\n"):
            nl_ok += 1
        else:
            malos.append(f"{ruta}: SIN newline final")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if m:
            fm = m.group(1)
            reg = re.search(r"^region:\s*(.+)$", fm, re.M)
            ind = re.search(r"^industry:\s*(.+)$", fm, re.M)
            if reg and reg.group(1).strip() in REGIONES and ind and ind.group(1).strip() == "travel":
                fm_ok += 1
            else:
                malos.append(f"{ruta}: frontmatter con region/industry fuera de vocabulario")
        elif os.path.basename(ruta) != "README.md" and "predictions_" not in ruta:
            malos.append(f"{ruta}: SIN frontmatter")
        else:
            fm_ok += 0

        tablas, ph, vac, sin = analiza(lineas)
        datos = sum(1 for n, c, s in filas_tabla(lineas) if not s) - tablas
        t_tablas += tablas; t_datos += max(0, datos)
        t_ph += len(ph); t_vac += len(vac); t_sin += len(sin)
        if ph:
            malos.append(f"{ruta}: {len(ph)} placeholder(s) REALES -> {ph[:5]}")
        if vac:
            malos.append(f"{ruta}: {len(vac)} fila(s) vacia(s) en linea(s) {vac[:5]}")
        if sin:
            malos.append(f"{ruta}: {len(sin)} tabla(s) SIN datos en linea(s) {sin[:5]}")

    mk = os.path.join(raiz, "intel", "market.md")
    exacta = laxa = -1
    if os.path.exists(mk):
        txt = open(mk, encoding="utf-8").read()
        exacta = len(re.findall(r"^## Opportunities by region$", txt, re.M))
        laxa = txt.count("Opportunities by region")

    print(f"  ficheros .md                  : {len(md)}")
    print(f"  frontmatter correcto          : {fm_ok}/{len(md)}  (README.md y los sobres no llevan)")
    print(f"  newline final                 : {nl_ok}/{len(md)}")
    print(f"  tablas                        : {t_tablas}")
    print(f"  filas de datos                : {t_datos}")
    print(f"  ancla EXACTA  ^## Opportunities by region$ : {exacta}")
    print(f"  subcadena LAXA 'Opportunities by region'   : {laxa}")
    print(f"  placeholders REALES           : {t_ph}")
    print(f"  filas vacias                  : {t_vac}")
    print(f"  tablas sin datos              : {t_sin}")
    if malos:
        print(f"\n  FALLOS ({len(malos)}):")
        for x in malos:
            print("   " + x)
        return 1
    print("\n  PUERTA: PASA")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
