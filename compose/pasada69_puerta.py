#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta de la pasada 69 (travel) — obligacion 7: la prescripcion en prosa NO es un
instrumento, la puerta va COMO CODIGO.

Obligacion 10: toda sonda que hashea FALLA RUIDOSAMENTE si la entrada no existe.
`e3b0c44298fc1c149afbf4c8` es el sha256 del vacio y PARECE UN DATO.

Orden de ejecucion, no negociable:
  1. controles POSITIVOS  (bytes de terceros tomados ANTES de sellar el sobre)
  2. controles NEGATIVOS  (cosas que la puerta DEBE marcar)
  3. recien entonces, el escaneo del corpus

Uso:  python3 -I compose/pasada69_puerta.py <raiz-del-kb> [--blobs <dir>]
"""
import hashlib
import os
import re
import sys

SHA256_VACIO_12 = "e3b0c44298fc"
REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}

# --- (1) controles POSITIVOS: bytes de terceros, leidos antes de sellar -------
# par (longitud, sha256_12). Obligacion 15: son INSTANCIAS, no constantes.
BLOBS_SELLADOS = {
    "blob_gbfs_gbfs.md": (130028, "bf9af6a90c96"),
    "blob_gbfs_systems.csv": (187528, "fb72de065db3"),
    "blob_gbfs_LICENSE": (19467, "e6bc9e9c4747"),
    "blob_gbfs-client_gbfs_static_systems.csv": (187261, "c6c618ec884b"),
    "blob_gbfs-client_gbfs_client.py": (2163, "08271577bc9b"),
    "blob_gbfs-client_gbfs_services.py": (2129, "7cc5ff1bc7aa"),
    "blob_gbfs-client_gbfs_data_providers.py": (1060, "c946acf8b126"),
    "blob_gbfs-client_LICENSE.txt": (1068, "80355e628199"),
}

# --- vocabulario de marcador de posicion -------------------------------------
# NO se incluye "N/A": en esta KB hay celdas cuyo HALLAZGO es *no existe registro*
# y marcarlas convierte un dato legitimo en falso positivo (defecto medido por
# retail en su pasada 54 y heredado aqui).
PLACEHOLDER = {
    "nombre", "name", "repo", "repositorio", "licencia", "license",
    "descripcion", "descripción", "description", "url", "tbd", "todo",
    "xxx", "foo", "bar", "lorem", "ejemplo", "example", "placeholder",
    "<nombre>", "<repo>", "<licencia>", "...", "—?", "???",
}


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def fatal(msg: str) -> None:
    print("FATAL: " + msg, file=sys.stderr)
    raise SystemExit(2)


def celdas(linea: str):
    """Divide una fila de tabla markdown en celdas limpias."""
    s = linea.strip()
    if not s.startswith("|"):
        return None
    s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def es_separador(cs) -> bool:
    return bool(cs) and all(re.fullmatch(r":?-{2,}:?", c or "") for c in cs)


def escanear_tablas(texto: str):
    """
    Devuelve (tablas, filas_datos, defectos).

    Reglas IMPLEMENTADAS (no comentadas):
      - regla de RANURA DE CABECERA: la 1.a fila de cada tabla es cabecera; sus
        celdas NO se evaluan contra el vocabulario de marcador. Solo se evaluan
        las filas de DATOS. Es exactamente el defecto que retail dejo escrito
        como comentario y nunca implemento.
      - se cuenta UNA SOLA VEZ por fila (nada de sumar `Nombre` + `Licencia`).
      - las lineas dentro de un bloque cercado ``` se IGNORAN: son ejemplos y
        tests, no datos (cuarto defecto medido por retail).
    """
    tablas = filas_datos = 0
    defectos = []
    en_cerca = False
    fila_idx = None  # None => no estamos dentro de una tabla

    for n, linea in enumerate(texto.splitlines(), 1):
        if linea.lstrip().startswith("```"):
            en_cerca = not en_cerca
            fila_idx = None
            continue
        if en_cerca:
            continue

        cs = celdas(linea)
        if cs is None:
            fila_idx = None
            continue

        if es_separador(cs):
            continue

        if fila_idx is None:          # primera fila de una tabla nueva
            tablas += 1
            fila_idx = 0              # 0 => era la CABECERA
            continue

        fila_idx += 1
        filas_datos += 1

        if not any(c for c in cs):
            defectos.append((n, "fila vacia", linea.strip()[:70]))
            continue

        # una sola vez por fila
        malas = [c for c in cs if c.lower().strip("`*_ ") in PLACEHOLDER]
        if malas and len(malas) >= max(2, len(cs) // 2):
            defectos.append((n, "cabecera-como-dato", " | ".join(malas)[:70]))

    return tablas, filas_datos, defectos


def main() -> int:
    argv = sys.argv[1:]
    if not argv:
        fatal("falta la raiz del KB. Uso: pasada69_puerta.py <raiz> [--blobs <dir>]")
    raiz = argv[0]
    blobs_dir = None
    if "--blobs" in argv:
        blobs_dir = argv[argv.index("--blobs") + 1]
    if not os.path.isdir(raiz):
        fatal("no es un directorio: %s" % raiz)

    # ---------------- (1) CONTROLES POSITIVOS, ANTES DEL CORPUS -------------
    print("== (1) controles POSITIVOS (bytes de terceros, pre-sobre) ==")
    if blobs_dir is None:
        print("   OMITIDOS: no se paso --blobs. La puerta sigue, pero SIN aval.")
    else:
        if not os.path.isdir(blobs_dir):
            fatal("--blobs apunta a algo que no existe: %s" % blobs_dir)
        for nombre, (largo_esp, hash_esp) in sorted(BLOBS_SELLADOS.items()):
            ruta = os.path.join(blobs_dir, nombre)
            if not os.path.isfile(ruta):
                fatal("control positivo AUSENTE: %s (obligacion 10: no se hashea "
                      "el vacio en silencio)" % ruta)
            data = open(ruta, "rb").read()
            if len(data) == 0:
                fatal("control positivo VACIO: %s" % ruta)
            got = sha12(data)
            if got == SHA256_VACIO_12:
                fatal("control positivo hasheo el VACIO: %s" % ruta)
            if (len(data), got) != (largo_esp, hash_esp):
                fatal("control positivo NO COINCIDE: %s -> (%d, %s), esperado (%d, %s)"
                      % (ruta, len(data), got, largo_esp, hash_esp))
            print("   OK  %-46s %8d B  %s" % (nombre, len(data), got))

    # ---------------- (2) CONTROLES NEGATIVOS, ANTES DEL CORPUS -------------
    print("== (2) controles NEGATIVOS (la puerta DEBE marcarlos) ==")
    negativos = [
        ("cabecera-como-dato",
         "| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n"),
        ("fila vacia",
         "| A | B |\n| --- | --- |\n|  |  |\n"),
    ]
    for etiqueta, muestra in negativos:
        _, _, defs_ = escanear_tablas(muestra)
        if not any(d[1] == etiqueta for d in defs_):
            fatal("control negativo NO se disparo: %s" % etiqueta)
        print("   OK  se dispara: %s" % etiqueta)

    positivos_inertes = [
        ("fila legitima con N/A",
         "| Pais | Registro |\n| --- | --- |\n| Brasil | N/A (prohibido) |\n"),
        ("tabla de una sola fila de datos",
         "| Repo | Estrellas |\n| --- | --- |\n| `MobilityData/gbfs` | 1.000 |\n"),
        ("ejemplo DENTRO de cerca, debe ignorarse",
         "```\n| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n```\n"),
    ]
    for etiqueta, muestra in positivos_inertes:
        _, _, defs_ = escanear_tablas(muestra)
        if defs_:
            fatal("FALSO POSITIVO en control inerte (%s): %r" % (etiqueta, defs_))
        print("   OK  no se dispara: %s" % etiqueta)

    # ---------------- (3) RECIEN AHORA, EL CORPUS ---------------------------
    print("== (3) escaneo del corpus ==")
    mds = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            if fn.endswith(".md"):
                mds.append(os.path.join(dirpath, fn))
    mds.sort()
    if not mds:
        fatal("el corpus no tiene ni un .md (obligacion 10)")

    t_tablas = t_filas = 0
    t_defectos = []
    sin_newline = []
    sin_frontmatter = []
    region_mala = []

    for ruta in mds:
        crudo = open(ruta, "rb").read()
        if not crudo.endswith(b"\n"):
            sin_newline.append(ruta)
        texto = crudo.decode("utf-8")

        rel = os.path.relpath(ruta, raiz)
        if texto.startswith("---\n"):
            fin = texto.find("\n---\n", 4)
            fm = texto[4:fin] if fin != -1 else ""
            m = re.search(r"^region:\s*(.+?)\s*$", fm, re.M)
            if not m:
                sin_frontmatter.append(rel + " (sin region)")
            elif m.group(1) not in REGIONES:
                region_mala.append("%s -> %r" % (rel, m.group(1)))
        else:
            sin_frontmatter.append(rel)

        tb, fi, de = escanear_tablas(texto)
        t_tablas += tb
        t_filas += fi
        t_defectos += [(rel,) + d for d in de]

    print("   ficheros .md            : %d" % len(mds))
    print("   tablas                  : %d" % t_tablas)
    print("   filas de DATOS          : %d" % t_filas)
    print("   sin newline final       : %d %s" % (len(sin_newline), sin_newline or ""))
    print("   sin frontmatter/region  : %d %s" % (len(sin_frontmatter), sin_frontmatter or ""))
    print("   region fuera de vocab.  : %d %s" % (len(region_mala), region_mala or ""))
    print("   defectos de tabla       : %d" % len(t_defectos))
    for d in t_defectos:
        print("      %s:%s  %s  %s" % d)

    # ancla regional, anclada al INICIO DE LINEA (el substring suelto corrompe)
    mercado = os.path.join(raiz, "intel", "market.md")
    if os.path.isfile(mercado):
        tm = open(mercado, encoding="utf-8").read()
        anclas = len(re.findall(r"^## Opportunities by region$", tm, re.M))
        subs = re.findall(r"^### (North America|EMEA|APAC|LATAM|Global)$", tm, re.M)
        print("   ^## Opportunities by region$ : %d (debe ser 1)" % anclas)
        print("   subsecciones ### regionales  : %d -> %s" % (len(subs), subs))
        if anclas != 1:
            fatal("el ancla regional no aparece EXACTAMENTE una vez")

    duros = len(t_defectos) + len(sin_newline) + len(region_mala)
    print("== veredicto: %s ==" % ("PASA" if duros == 0 else "FALLA (%d)" % duros))
    return 0 if duros == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
