#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quien publica el `feed_license` -- pasada 96 (travel).

🥇 LA PREGUNTA QUE NACE DE LEER LOS VALORES, NO DE SELLARLA.

Al leer uno a uno los 17 `feed_license` de la muestra (obligacion 6/127-R4) se ve
que el unico valor NO VACIO -- la cadena literal `none`, id=1071, NZ -- y un
valor VACIO -- id=621, US -- comparten `feed_publisher_name`:
**`Trillium Solutions, Inc.`**, una consultora de datos de transporte de EEUU que
publica feeds POR CUENTA de muchas agencias pequenyas.

HIPOTESIS, declarada antes de medirla y NO sellada (nace a mitad de pasada, asi
que se puntua como HALLAZGO, no como prediccion -- obligacion: no se sella lo ya
visto): la "adopcion" de `feed_license` no es una convencion que se propaga por
vecindad institucional, sino **UNA PLANTILLA CSV DE UN PROVEEDOR**, replicada
sobre sus agencias cliente.

🔴 SI ES CIERTO, DESMONTA EL MECANISMO QUE EL SOBRE DE ESTA PASADA NOMBRO para
`96-P2(b)` ("las convenciones se propagan por vecindad institucional... la tasa
tiene que agruparse por region"): no se agrupa por REGION, se agrupa por
PROVEEDOR DE PUBLICACION, y un proveedor cruza fronteras (US y NZ en la misma
muestra, con la misma plantilla).

FALSADOR DE LA HIPOTESIS: si los 17 se reparten entre >= 8 publicadores
distintos, la plantilla NO explica el patron y la hipotesis cae.
"""
import json, io, csv, pathlib, subprocess, zipfile, collections, concurrent.futures as cf

M = json.loads(pathlib.Path("compose/pasada96_muestra.json").read_text())
R = json.loads(pathlib.Path("compose/pasada96_adopcion_resultado.json").read_text())
url = {f["id"]: f["url"] for v in M["muestra"].values() for f in v}


def publisher(d):
    """Devuelve (region, id, cc, publisher, valor, tiene_columna)."""
    u = url[d["id"]]
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "120",
                        "--max-filesize", "60000000", "-o", "-", u],
                       capture_output=True)
    if r.stdout[:2] != b"PK":
        return (d["region"], d["id"], d["cc"], "(no releible)", None, None)
    try:
        z = zipfile.ZipFile(io.BytesIO(r.stdout))
        fi = next(n for n in z.namelist() if n.lower().endswith("feed_info.txt"))
        t = z.read(fi).decode("utf-8-sig", "replace")
        filas = list(csv.reader(io.StringIO(t)))
        cols = [c.strip().lower() for c in filas[0]]
        fila = filas[1] if len(filas) > 1 else []
        def campo(c):
            return fila[cols.index(c)].strip() if c in cols and len(fila) > cols.index(c) else None
        return (d["region"], d["id"], d["cc"],
                campo("feed_publisher_name") or "(sin publisher)",
                campo("feed_license"), "feed_license" in cols)
    except Exception as e:
        return (d["region"], d["id"], d["cc"], f"(error {type(e).__name__})", None, None)


# TODOS los que abrieron Y traen feed_info (E5), no solo los que traen la columna:
# si se mirasen solo los 17 se estaria condicionando sobre el resultado.
objetivo = [d for d in R if d.get("e5")]
print(f"  midiendo el publisher de los {len(objetivo)} feeds de `E5` "
      f"(NO solo de los 17: condicionar sobre el resultado seria circular)")
filas = []
with cf.ThreadPoolExecutor(max_workers=8) as ex:
    for t in ex.map(publisher, objetivo):
        filas.append(t)

con = [t for t in filas if t[5] is True]
sin = [t for t in filas if t[5] is False]
print(f"\n  con columna `feed_license`: {len(con)}   ·   sin ella: {len(sin)}")

pub_con = collections.Counter(t[3] for t in con)
pub_sin = collections.Counter(t[3] for t in sin)
print(f"\n  PUBLICADORES DE LOS QUE *SI* TRAEN LA COLUMNA:")
for p, k in pub_con.most_common():
    print(f"    {k:>4}  {p[:70]}")
print(f"\n  => publicadores distintos: {len(pub_con)}  "
      f"(falsador de la hipotesis: >= 8 ⇒ la plantilla NO lo explica)")
if pub_con:
    top, ntop = pub_con.most_common(1)[0]
    print(f"  => el mayor, `{top[:50]}`, cubre {ntop}/{len(con)} = "
          f"{100.0*ntop/len(con):.2f} % de los que traen la columna")

print(f"\n  PUBLICADORES DE LOS QUE *NO* LA TRAEN (control: {len(sin)} feeds):")
for p, k in pub_sin.most_common(10):
    print(f"    {k:>4}  {p[:70]}")
print(f"  => publicadores distintos sin la columna: {len(pub_sin)}")
solape = set(pub_con) & set(pub_sin)
print(f"\n  🔑 PUBLICADORES QUE APARECEN EN LOS DOS LADOS: {len(solape)} "
      f"{sorted(p[:40] for p in solape)}")
print(f"     (si un publicador esta en los dos lados, la plantilla NO es "
      f"determinista para el)")

print(f"\n  LAS FILAS CON COLUMNA, UNA A UNA:")
for reg, i, cc, p, v, _ in sorted(con, key=lambda t: (t[0], t[2] or "")):
    print(f"    {reg[:4]:<5}{(cc or '--'):<4}id={i:<7}{(v if v else '(VACIO)'):<10}"
          f"{p[:52]}")

pathlib.Path("compose/pasada96_publicadores.json").write_text(json.dumps(
    {"con_columna": [list(t) for t in con], "sin_columna": [list(t) for t in sin],
     "pub_con": dict(pub_con), "pub_sin": dict(pub_sin)},
    ensure_ascii=False, indent=1), encoding="utf-8")
