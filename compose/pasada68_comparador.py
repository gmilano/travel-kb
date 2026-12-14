#!/usr/bin/env python3 -I
"""
pasada 68 / travel KB — comparador de propagacion ALTAS vs BAJAS.

Mide, entre dos revisiones de un fichero CSV del emisor (o entre una revision del
emisor y una copia de un consumidor):
  - ALTAS      : claves presentes en B y no en A
  - BAJAS      : claves presentes en A y no en B   (borrado de fila)
  - CIERRES    : claves presentes en ambos cuyo campo `type` pasa a `closed`  (retirada EN SITIO)
  - REAPERTURAS: claves presentes en ambos cuyo campo `type` deja de ser `closed`
  - CHURN      : celdas distintas en claves presentes en ambos, por columna

Obligacion 2 (TODA MEDIDA MIDE UNA SOLA COSA): `baja por borrado de fila` y
`retirada en sitio` se cuentan en CONTADORES SEPARADOS y NUNCA se suman en una
sola cifra de "retiradas". Obligacion 3 (SIMETRIA): `solo_en_A` y `solo_en_B` son
columnas separadas, nunca un unico "numero de diferencias".
Obligacion 5 (DOS DENOMINADORES): se imprime siempre filas_leidas y filas_no_clasificables.
"""
import csv, sys, hashlib, os

KEY = "ident"

def load(path):
    """Devuelve (dict clave->fila, cabecera, n_leidas, n_sin_clave)."""
    with open(path, newline="", encoding="utf-8", errors="replace") as fh:
        rd = csv.DictReader(fh)
        hdr = rd.fieldnames or []
        rows, nread, nokey = {}, 0, 0
        for r in rd:
            nread += 1
            k = (r.get(KEY) or "").strip()
            if not k:
                nokey += 1
                continue
            rows.setdefault(k, []).append(r)
    return rows, hdr, nread, nokey

def compare(pa, pb, label_a, label_b):
    A, ha, na, ka = load(pa)
    B, hb, nb, kb = load(pb)
    out = {}
    out["cabecera_igual"] = (ha == hb)
    out["cols_A"] = len(ha); out["cols_B"] = len(hb)
    out["solo_A"] = sorted(set(A) - set(B))      # BAJAS: borrado de fila
    out["solo_B"] = sorted(set(B) - set(A))      # ALTAS
    comunes = sorted(set(A) & set(B))
    cierres, reaperturas, churn_cols, filas_churn = [], [], {}, 0
    cols = [c for c in ha if c in (hb or [])]
    dup_a = sum(1 for k in A if len(A[k]) > 1)
    dup_b = sum(1 for k in B if len(B[k]) > 1)
    for k in comunes:
        ra, rb = A[k][0], B[k][0]
        ta = (ra.get("type") or "").strip()
        tb = (rb.get("type") or "").strip()
        if ta != "closed" and tb == "closed":
            cierres.append(k)
        elif ta == "closed" and tb != "closed":
            reaperturas.append(k)
        dif = False
        for c in cols:
            if c == KEY:
                continue
            if (ra.get(c) or "") != (rb.get(c) or ""):
                churn_cols[c] = churn_cols.get(c, 0) + 1
                dif = True
        if dif:
            filas_churn += 1
    out.update(dict(label_a=label_a, label_b=label_b, n_A=na, n_B=nb,
                    sin_clave_A=ka, sin_clave_B=kb, claves_A=len(A), claves_B=len(B),
                    dup_A=dup_a, dup_B=dup_b, comunes=len(comunes),
                    cierres=cierres, reaperturas=reaperturas,
                    churn_cols=churn_cols, filas_churn=filas_churn))
    return out

def imprime(o):
    print(f"--- {o['label_a']}  ->  {o['label_b']} ---")
    print(f"  cabecera identica = {o['cabecera_igual']}  ({o['cols_A']} col -> {o['cols_B']} col)")
    print(f"  filas leidas A/B      = {o['n_A']} / {o['n_B']}   (sin clave: {o['sin_clave_A']} / {o['sin_clave_B']})")
    print(f"  claves distintas A/B  = {o['claves_A']} / {o['claves_B']}   (claves duplicadas: {o['dup_A']} / {o['dup_B']})")
    print(f"  ALTAS   (solo en B, fila nueva)   = {len(o['solo_B'])}")
    print(f"  BAJAS   (solo en A, fila borrada) = {len(o['solo_A'])}")
    print(f"  CIERRES (type -> closed, EN SITIO)= {len(o['cierres'])}")
    print(f"  REAPERTURAS (closed -> otro)      = {len(o['reaperturas'])}")
    print(f"  filas comunes con algun cambio    = {o['filas_churn']} de {o['comunes']}")
    top = sorted(o['churn_cols'].items(), key=lambda x: -x[1])[:8]
    print(f"  churn por columna (top): " + ", ".join(f"{c}={n}" for c, n in top))
    if o['solo_A']:
        print(f"  muestra BAJAS   : {o['solo_A'][:12]}")
    if o['cierres']:
        print(f"  muestra CIERRES : {o['cierres'][:12]}")
    if o['reaperturas']:
        print(f"  muestra REAPERT.: {o['reaperturas'][:12]}")

if __name__ == "__main__":
    a, b = sys.argv[1], sys.argv[2]
    la = sys.argv[3] if len(sys.argv) > 3 else os.path.basename(a)
    lb = sys.argv[4] if len(sys.argv) > 4 else os.path.basename(b)
    imprime(compare(a, b, la, lb))
