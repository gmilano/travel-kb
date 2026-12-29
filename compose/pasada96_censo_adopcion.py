#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censo de adopcion ESTRATIFICADO -- pasada 96 (travel). Resuelve `96-P2/P3/P4`.

CONTESTA, EN UN SOLO BARRIDO, LAS TRES NOMINACIONES DE DATOS DE LA 95:
  `G95-1` la tasa de `feed_license` sobre un denominador grande Y ESTRATIFICADO
          POR REGION, no sobre 17 de una muestra transversal sin estratificar.
  `G95-5` QUE CONTIENE el campo: se detecto la columna, nadie leyo los VALORES.
  `G95-7` por que `attributions.txt` tambien esta a cero, medido sobre 80+.

🔴 LO QUE LA 95 DEJO ESCRITO Y AQUI SE RESPETA:
  `95-D3` EL PROXY NO REENVIA `Range`: toda lectura por rangos esta ANULADA en
          este entorno. El directorio central de un zip vive al FINAL del
          fichero, asi que hay que bajarlo ENTERO. Se usa `--max-filesize` para
          que el tope lo aplique el CLIENTE antes de gastar la descarga, y el
          zip NUNCA toca el disco: se abre desde memoria (`BytesIO`). La 95 bajo
          722.197.632 B por descubrirlo tarde.
  `95-D4` `000` NO DISTINGUE «no existe» de «rechazado»: solo la traza
          `[agent-proxy]` desambigua. Se registra el codigo tal cual y NO se
          lee un `000` como «el dominio esta caido».
  `G95-6` la muestra de la 95 era 1 de cada 82 SIN ESTRATIFICAR, elegida para
          cubrir el catalogo entero y NO para sostener un corte regional. Aqui
          la estratificacion es lo PRIMERO que se hace, no un corte posterior.

🔴 DENOMINADORES, DECLARADOS EN EL SOBRE ANTES DE MEDIR:
  E1 enumerados · E2 sorteados · E3 descargados · E4 abiertos ·
  E5 abiertos QUE TRAEN `feed_info.txt`  <-- UNICO denominador de `feed_license`
  E5 ⊆ E4 ⊆ E3 ⊆ E2 ⊆ E1. `attributions.txt` y `licenses.txt` van sobre E4.
  `n_min_adopcion = 30`, SELLADO, y rige IGUAL por region.

🔴 LA REGLA DE REGION ESTA SELLADA EN EL SOBRE y se copia aqui literal. MX va en
  North America. Una fila con codigo de pais que no case se IMPRIME PARA
  AUDITORIA y NO se cuenta (la clase `Global` es para filas SIN codigo, no es un
  cajon de sastre).
"""
import csv, io, json, random, re, subprocess, sys, zipfile, collections, pathlib

CSV = "/tmp/claude-0/-home-user-globant-kb/5ebc1c60-d672-5fb7-a415-7d5aa30664a3/scratchpad/censo/sources.csv"
SEMILLA = 96            # DECLARADA. El sorteo es reproducible.
POR_REGION = 45         # objetivo por region: 45 para que 30 sobreviva a fallos
TOPE_BYTES = 60_000_000
N_MIN_ADOPCION = 30     # SELLADO en el sobre, no elegido despues

NORTE = {"US", "CA", "MX", "PR", "GL", "BM", "VI", "UM"}
LATAM = {"BR", "AR", "CL", "CO", "PE", "UY", "PY", "BO", "EC", "VE", "CR", "PA",
         "GT", "HN", "SV", "NI", "DO", "CU", "JM", "TT", "HT", "BS", "BB", "GY",
         "SR", "BZ", "AW", "CW", "SX", "KY", "AG", "DM", "GD", "KN", "LC", "VC",
         "MQ", "GP", "GF", "TC", "AI", "MS", "VG", "FK"}
APAC = {"CN", "JP", "KR", "KP", "TW", "HK", "MO", "MN", "IN", "PK", "BD", "LK",
        "NP", "BT", "MV", "AF", "TH", "VN", "KH", "LA", "MM", "MY", "SG", "ID",
        "PH", "BN", "TL", "AU", "NZ", "FJ", "PG", "SB", "VU", "NC", "PF", "WS",
        "TO", "KI", "FM", "MH", "PW", "NR", "TV", "CK", "NU", "AS", "GU", "MP"}


def region(cc):
    """REGLA SELLADA. Devuelve la region o None (fila a auditar)."""
    if not cc:
        return "Global"
    cc = cc.strip().upper()
    if cc in NORTE:
        return "North America"
    if cc in LATAM:
        return "LATAM"
    if cc in APAC:
        return "APAC"
    if len(cc) == 2 and cc.isalpha():
        # Europa + Africa + Oriente Medio = EMEA, por RESTO declarado.
        return "EMEA"
    return None


def http(url, tope=TOPE_BYTES):
    """🔴 `curl -sI` es 403 (17a pasada). Se usa -o - con -w. Y `--max-filesize`
    lo aplica el CLIENTE con el `Content-Length`, que es lo unico que queda
    cuando `Range` esta anulado (`95-D3`)."""
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "120",
                            "--max-filesize", str(tope), "-o", "-",
                            "-w", "\n@@%{http_code}:%{size_download}", url],
                           capture_output=True, timeout=180)
    except subprocess.TimeoutExpired:
        return 0, b"", "timeout"
    out = r.stdout
    j = out.rfind(b"\n@@")
    if j < 0:
        return 0, b"", (r.stderr or b"").decode("utf-8", "replace")[:90]
    try:
        code, _size = out[j + 3:].split(b":")
        code = int(code)
    except ValueError:
        code = 0
    err = (r.stderr or b"").decode("utf-8", "replace")[:90]
    return code, out[:j], err


def abrir(body):
    """Abre el zip DESDE MEMORIA. Devuelve (lista de nombres, error)."""
    try:
        z = zipfile.ZipFile(io.BytesIO(body))
        return z, [i.filename for i in z.infolist()], ""
    except zipfile.BadZipFile as e:
        return None, [], f"BadZipFile: {e}"
    except Exception as e:
        return None, [], f"{type(e).__name__}: {e}"


def leer_feed_info(z, nombres):
    """Devuelve (tiene_feed_info, columnas, valor_de_feed_license).

    🔑 `G95-5`: no basta detectar la COLUMNA. Se devuelve el VALOR."""
    ruta = next((n for n in nombres
                 if n.lower().endswith("feed_info.txt")), None)
    if not ruta:
        return False, [], None
    try:
        crudo = z.read(ruta)
    except Exception:
        return False, [], None
    txt = crudo.decode("utf-8-sig", "replace")
    filas = list(csv.reader(io.StringIO(txt)))
    if not filas:
        return True, [], None
    cols = [c.strip().lstrip("\ufeff").lower() for c in filas[0]]
    if "feed_license" not in cols:
        return True, cols, None
    k = cols.index("feed_license")
    for fila in filas[1:]:
        if len(fila) > k and fila[k].strip():
            return True, cols, fila[k].strip()
    return True, cols, ""      # columna presente y VACIA: estado propio


def clase_valor(v):
    """`96-P3`: la FORMA del valor. URL / SPDX desnudo / prosa / vacio."""
    if v is None:
        return "sin columna"
    if v == "":
        return "columna VACIA"
    if re.match(r'^\s*https?://', v, re.I):
        return "URL"
    if re.fullmatch(r'[A-Za-z0-9.+-]{2,30}', v.strip()) and \
       re.search(r'(MIT|BSD|GPL|Apache|CC[-0-9A-Z]|ODbL|CC0|ISC|MPL|EUPL|'
                 r'OGL|NLOD|Unlicense)', v, re.I):
        return "SPDX desnudo"
    return "prosa libre"


def autotest():
    n = 0
    print("=" * 100)
    print("AUTOTEST (obligacion 6/70/83) -- una familia por rama")
    print("=" * 100)

    # --- region: la regla SELLADA, incluida la decision discutible de MX ----
    assert region("US") == "North America" and region("MX") == "North America", \
        "MX va en North America: sellado en el sobre, no se toca"
    assert region("BR") == "LATAM" and region("AR") == "LATAM"
    assert region("JP") == "APAC" and region("AU") == "APAC"
    assert region("FR") == "EMEA" and region("ZA") == "EMEA" and region("AE") == "EMEA"
    assert region("") == "Global" and region(None) == "Global", \
        "SIN codigo es `Global`, que NO es cajon de sastre"
    assert region("XXX") is None, "una fila que no casa se AUDITA, no se cuenta"
    n += 1

    # --- clase_valor: las cuatro ramas, y «sin columna» != «columna vacia» --
    assert clase_valor("https://creativecommons.org/licenses/by/4.0/") == "URL"
    assert clase_valor("CC-BY-4.0") == "SPDX desnudo"
    assert clase_valor("MIT") == "SPDX desnudo"
    assert clase_valor("Datos abiertos del consorcio, uso libre") == "prosa libre"
    assert clase_valor("") == "columna VACIA"
    assert clase_valor(None) == "sin columna"
    # un nombre de organismo NO es un SPDX aunque sea corto:
    assert clase_valor("Renfe Operadora") == "prosa libre"
    n += 1

    # --- un zip SINTETICO, construido aqui: la rama que sostiene todo -------
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("feed_info.txt",
                   "feed_publisher_name,feed_lang,feed_license\n"
                   "Consorcio,es,https://example.org/lic\n")
        z.writestr("attributions.txt", "organization_name\nAcme\n")
        z.writestr("stops.txt", "stop_id\n1\n")
    z2, nombres, err = abrir(buf.getvalue())
    assert not err and "feed_info.txt" in nombres, (err, nombres)
    tiene, cols, val = leer_feed_info(z2, nombres)
    assert tiene and "feed_license" in cols and val == "https://example.org/lic", \
        (tiene, cols, val)
    assert clase_valor(val) == "URL"
    n += 1

    # --- un zip con feed_info SIN la columna: `tiene` si, `valor` None -----
    buf2 = io.BytesIO()
    with zipfile.ZipFile(buf2, "w") as z:
        z.writestr("feed_info.txt", "feed_publisher_name,feed_lang\nAcme,en\n")
    z3, n3, _ = abrir(buf2.getvalue())
    t3, c3, v3 = leer_feed_info(z3, n3)
    assert t3 is True and v3 is None and "feed_license" not in c3, (t3, c3, v3)
    n += 1

    # --- feed_info DENTRO de una carpeta (caso real: `gtfs/feed_info.txt`) --
    buf3 = io.BytesIO()
    with zipfile.ZipFile(buf3, "w") as z:
        z.writestr("gtfs/feed_info.txt", "feed_license\nODbL\n")
    z4, n4, _ = abrir(buf3.getvalue())
    t4, c4, v4 = leer_feed_info(z4, n4)
    assert t4 and v4 == "ODbL" and clase_valor(v4) == "SPDX desnudo", (t4, c4, v4)
    n += 1

    # --- un cuerpo que NO es zip: no debe reventar -------------------------
    z5, n5, e5 = abrir(b"<html>404</html>")
    assert z5 is None and n5 == [] and e5, (z5, n5, e5)
    n += 1

    # --- BOM al principio del header: el caso que parte una columna ---------
    buf4 = io.BytesIO()
    with zipfile.ZipFile(buf4, "w") as z:
        z.writestr("feed_info.txt", "\ufefffeed_license\nMIT\n".encode("utf-8"))
    z6, n6, _ = abrir(buf4.getvalue())
    t6, c6, v6 = leer_feed_info(z6, n6)
    assert "feed_license" in c6, f"el BOM parte la primera columna: {c6}"
    n += 1

    if n != 7:
        print(f"  🔴 AUTOTEST INCOMPLETO: {n} de 7")
        sys.exit(1)
    print(f"  => {n} familias verdes, BOM y subcarpeta incluidos. ESTRENADO.")
    print()


autotest()

# --------------------------------------------------------------------------
# E1 -- ENUMERADOS, y el reparto regional ANTES de sortear nada
# --------------------------------------------------------------------------
filas = list(csv.DictReader(open(CSV, encoding="utf-8")))
print("=" * 100)
print("E1 -- ENUMERADOS EN EL CENSO MUNDIAL")
print("=" * 100)
print(f"  filas totales en sources.csv: {len(filas)}")

sin_casar = []
elegibles = collections.defaultdict(list)
descartes = collections.Counter()
for f in filas:
    if (f.get("data_type") or "").strip() != "gtfs":
        descartes["no es gtfs (data_type)"] += 1
        continue
    est = (f.get("status") or "").strip().lower()
    if est in ("deprecated", "inactive"):
        descartes[f"status={est}"] += 1
        continue
    url = (f.get("urls.latest") or "").strip()
    if not url:
        descartes["sin urls.latest (no hay canal espejo)"] += 1
        continue
    r = region(f.get("location.country_code"))
    if r is None:
        sin_casar.append(f)
        descartes["codigo de pais no casa: AUDITAR"] += 1
        continue
    if r == "Global":
        descartes["sin codigo de pais"] += 1
        continue
    elegibles[r].append(f)

print(f"\n  descartes, con su motivo:")
for k, v in descartes.most_common():
    print(f"    {v:>6}  {k}")
if sin_casar:
    print(f"\n  🔴 FILAS CON CODIGO QUE NO CASA, IMPRESAS PARA AUDITORIA:")
    for f in sin_casar[:20]:
        print(f"    mdb_source_id={f.get('mdb_source_id')} "
              f"cc={f.get('location.country_code')!r} {f.get('provider','')[:40]}")

E1 = {r: len(v) for r, v in elegibles.items()}
print(f"\n  E1 ELEGIBLES POR REGION (gtfs, no deprecado, con `urls.latest`):")
for r in ["North America", "EMEA", "APAC", "LATAM"]:
    print(f"    {r:<16}{E1.get(r, 0):>6}")
print(f"    {'TOTAL':<16}{sum(E1.values()):>6}")
print(f"\n  paises distintos por region:")
for r in ["North America", "EMEA", "APAC", "LATAM"]:
    ccs = collections.Counter((f.get("location.country_code") or "").upper()
                              for f in elegibles[r])
    print(f"    {r:<16}{len(ccs):>4} paises · top: "
          + ", ".join(f"{k}={v}" for k, v in ccs.most_common(6)))

# --------------------------------------------------------------------------
# E2 -- EL SORTEO ESTRATIFICADO. Semilla DECLARADA.
# --------------------------------------------------------------------------
rng = random.Random(SEMILLA)
muestra = {}
for r in ["North America", "EMEA", "APAC", "LATAM"]:
    pool = sorted(elegibles[r], key=lambda f: int(f["mdb_source_id"]))
    k = min(POR_REGION, len(pool))
    muestra[r] = rng.sample(pool, k)
print()
print("=" * 100)
print(f"E2 -- SORTEO ESTRATIFICADO (semilla {SEMILLA}, objetivo {POR_REGION}/region)")
print("=" * 100)
for r, v in muestra.items():
    print(f"  {r:<16}{len(v):>4} de {E1.get(r,0)}  "
          f"(fraccion de muestreo {len(v)/max(1,E1.get(r,1)):.3f})")
E2 = sum(len(v) for v in muestra.values())
print(f"  E2 = {E2}")
print(f"\n  🔴 LA MUESTRA SOBRE-REPRESENTA A PROPOSITO LAS REGIONES PEQUENYAS.")
print(f"     Por eso el sobre PROHIBE agregar un total mundial sin re-ponderar.")

pathlib.Path("compose/pasada96_muestra.json").write_text(json.dumps(
    {"semilla": SEMILLA, "por_region": POR_REGION, "E1": E1,
     "muestra": {r: [{"id": f["mdb_source_id"],
                      "cc": f.get("location.country_code"),
                      "prov": f.get("provider"),
                      "url": f.get("urls.latest"),
                      "url_licencia": f.get("urls.license")} for f in v]
                 for r, v in muestra.items()}},
    ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\n  muestra congelada en compose/pasada96_muestra.json "
      f"(se sortea UNA vez y no se re-sortea al ver el resultado)")
