#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-P1` -- La OBLIGACION 137 aplicada HACIA ATRAS sobre las 18 cotas de FILA. CERO RED.

Nominacion 1 de la 109. Se EXTRAE de los sobres 104-108 el texto de la cota de cada uno de los
18 ids que `109-P2b` marco como cota de FILA, y se clasifica:
  (a) direcciones acotadas: UNA (solo FN, o solo FP, o una sola cola de un recuento) o DOS.
  (b) si es UNA: ¿hay en ESE MISMO SOBRE un denominador PUNTUABLE (>= 10) para la contraria?

🔴 `109-D2`: el marcador de la 109 corto los denominadores POR POSICION y no por NOMBRE, y
   habria publicado un REFUTADA como ACIERTO. Aqui cada id se casa por su ID LITERAL.
🔴 Obligacion 116: el denominador 18 se RE-DERIVA CON SU FILTRO. `110-D1`: el filtro NO es
   `es_fila == True` (eso da 78). `109-P2b` acoto *"de esos ids-TASA, los que ademas acotan una
   propiedad DE FILA"*, luego el filtro es `es_fila AND es_tasa` (da 18). **El NOMBRE de la cota
   ("cotas de FILA") carga la MITAD del filtro**: tercera forma de la obligacion 116 en esta KB.
🔴 `89-D2` de retail: toda clasificacion lleva CONTROL POSITIVO y NEGATIVO construidos.
"""
import os, re, sys, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---- (1) RE-DERIVAR el denominador 18 con su FILTRO, no con su nombre (ob. 116) -----------
censo = json.load(open("compose/pasada109_censo_cotas.json", encoding="utf-8"))
# `110-D1`: `es_fila` SOLO da 78. El filtro sellado por `109-P2b` es `es_fila AND es_tasa`.
solo_fila  = sorted(i for i, v in censo["ids_censados"].items() if v.get("es_fila"))
rederivado = sorted(i for i, v in censo["ids_censados"].items()
                    if v.get("es_fila") and v.get("es_tasa"))
heredado = sorted(censo["109-P2b"]["lista"])
print(f"=== (1) DENOMINADOR 18, re-derivado por FILTRO (ob. 116)")
print(f"    🔴 `110-D1`: filtro `es_fila` SOLO        : {len(solo_fila)}  <- el NOMBRE de la cota")
print(f"    ✅ filtro sellado `es_fila AND es_tasa`   : {len(rederivado)}  <- la COTA de `109-P2b`")
print(f"    heredado del campo `lista`: {len(heredado)}")
print(f"    re-derivado por el filtro  : {len(rederivado)}")
print(f"    {'✅ IDENTICOS' if heredado == rederivado else '🔴 DIFIEREN: ' + str(set(heredado) ^ set(rederivado))}")
IDS = rederivado

# ---- (2) EXTRAER el texto de la cota de cada id desde su propio sobre ---------------------
def texto_de(idc):
    pas = idc.split("-")[0]
    f = f"compose/predictions_pasada{pas}.md"
    if not os.path.exists(f): return None, f
    lineas = open(f, encoding="utf-8").read().split("\n")
    # 🔴 `110-D2`: el FORMATO DEL SOBRE CAMBIO entre pasadas. Las 109-110 sellan en TABLA
    # (`| **`id`** | cota |`); las 104-108 sellan en LISTA DE VINYETAS (`- **`id`** · cota`).
    # Buscar solo filas de tabla devolvia `None` en las 18, y `None` se lee como "sin cota".
    hits = []
    for n, l in enumerate(lineas):
        t = l.strip()
        if f"`{idc}`" not in t: continue
        if t.startswith("|"):                      # formato TABLA (109+)
            if f"`{idc}`" in t.split("|")[1]: hits.append(t)
        elif re.match(rf'^[-*]\s*\*\*`{re.escape(idc)}`\*\*', t):   # formato VINYETA (104-108)
            # la cota puede continuar en las lineas siguientes hasta la vinyeta siguiente
            bloque = [t]
            for l2 in lineas[n+1:]:
                if re.match(r'^[-*]\s*\*\*`', l2.strip()) or not l2.strip(): break
                bloque.append(l2.strip())
            hits.append(" ".join(bloque))
    return (hits[0] if hits else None), f

print("\n=== (2) EXTRACCION del texto de cada cota, casada por ID LITERAL (`109-D2`)")
textos, sin_texto = {}, []
for i in IDS:
    t, f = texto_de(i)
    textos[i] = t
    if t is None: sin_texto.append((i, f))
    print(f"  {'✅' if t else '🔴'} {i:<10} {(t or 'NO HALLADO en ' + f)[:112]}")
if sin_texto:
    print(f"  🔴 {len(sin_texto)} id(s) sin texto: {[x[0] for x in sin_texto]}")
    sys.exit("🔴 ABORTA: no se puntua una fraccion sobre ids cuyo texto no se extrajo "
             "(se publicaria 0/N como si fuera una medida)")

# ---- (3) CLASIFICACION: una direccion o dos ----------------------------------------------
# Marcadores lexicos de DIRECCION DEL ERROR, derivados del vocabulario real de los sobres.
RX_FN  = re.compile(r'falso[s]? negativo|\bFN\b|recuperaci[oó]n|recall|no admitid|rechaza', re.I)
RX_FP  = re.compile(r'falso[s]? positivo|\bFP\b|precisi[oó]n|admite de m[aá]s|cuela', re.I)
# Una cota de RECUENTO con un solo operador (>= o <=) acota UNA sola cola.
RX_GE  = re.compile(r'≥|>=|\bal menos\b|\bminimo\b|\bmás de\b|\bmas de\b')
RX_LE  = re.compile(r'≤|<=|\bcomo mucho\b|\bmenos de\b|\bmenor que\b|\bbaja de\b')
RX_CLASE = re.compile(r'clase\s*`?\[|\bentre\b.*\by\b|intervalo|\bEXACTAMENTE\b', re.I)

def direcciones(t):
    """Devuelve (n_direcciones, motivo). DOS si acota error en ambos sentidos o es intervalo."""
    if t is None: return None, "sin texto"
    fn, fp = bool(RX_FN.search(t)), bool(RX_FP.search(t))
    if fn and fp: return 2, "menciona FN y FP"
    if RX_CLASE.search(t): return 2, "cota de INTERVALO / clase de dos lados (acota las dos colas)"
    ge, le = bool(RX_GE.search(t)), bool(RX_LE.search(t))
    if ge and le: return 2, "dos operadores: acota las dos colas"
    if fn: return 1, "solo FN / recuperacion"
    if fp: return 1, "solo FP / precision"
    if ge or le: return 1, "una sola cola de un recuento"
    return 1, "sin operador reconocible: se cuenta como UNA (conservador)"

# CONTROLES construidos (`89-D2`): el clasificador DEBE acertar en los cuatro
CTRL = [("| **`X-P1`** | FN del compuesto **< 0,10** |", 1),
        ("| **`X-P2`** | FN **< 0,10** y FP **= 0** |", 2),
        ("| **`X-P3`** | pares distintos en **clase `[4, 10]`** |", 2),
        ("| **`X-P4`** | los repos nuevos son **≥ 5** |", 1)]
print("\n=== (3) CONTROLES del clasificador de direcciones (`89-D2`)")
ok_ctrl = True
for t, esp in CTRL:
    n, m = direcciones(t)
    bien = n == esp
    ok_ctrl &= bien
    print(f"  {'✅' if bien else '🔴'} esperado {esp}, obtenido {n} ({m}) <- {t[:58]}")
if not ok_ctrl: sys.exit("🔴 ABORTA: el clasificador falla sus propios controles")

# ---- (4) ¿Hay denominador PUNTUABLE (>= 10) para la direccion CONTRARIA en ese sobre? -----
# Se busca en el sobre entero un denominador explicito >= 10 asociado a la direccion opuesta.
RX_DENOM = re.compile(r'(?:de|sobre|/)\s*(\d{1,3}(?:\.\d{3})*)\b')
def contraria_puntuable(idc, dir_actual):
    """Busca en el MISMO sobre una cota hermana que acote la direccion opuesta con den >= 10."""
    pas = idc.split("-")[0]
    txt = open(f"compose/predictions_pasada{pas}.md", encoding="utf-8").read()
    base = idc.rstrip("abcdefgh")           # `105-P1a` -> `105-P1`
    hermanas = [l for l in txt.split("\n")
                if l.strip().startswith("|") and re.search(rf'`{re.escape(base)}[a-h]?`', l)
                and f"`{idc}`" not in l]
    for l in hermanas:
        fn, fp = bool(RX_FN.search(l)), bool(RX_FP.search(l))
        opuesta = (dir_actual == "FP" and fn) or (dir_actual == "FN" and fp)
        if not opuesta: continue
        for m in RX_DENOM.finditer(l):
            if int(m.group(1).replace(".", "")) >= 10:
                return True, f"hermana `{base}` acota la opuesta sobre {m.group(1)}"
    return False, "ninguna hermana acota la direccion opuesta con denominador >= 10"

def cual_direccion(t):
    if RX_FN.search(t or ""): return "FN"
    if RX_FP.search(t or ""): return "FP"
    return "recuento"

print("\n=== (4) CLASIFICACION DE LAS 18, una a una")
filas = []
for i in IDS:
    t = textos[i]
    n, motivo = direcciones(t)
    d = cual_direccion(t)
    if n == 1 and d in ("FN", "FP"):
        punt, por = contraria_puntuable(i, d)
    elif n == 1:
        punt, por = False, "cota de RECUENTO: la direccion contraria no esta definida en el sobre"
    elif n == 2:
        punt, por = None, "acota las DOS: la 137 no aplica"
    else:
        # 🔴 `110-D3`: `n is None` (sin texto) caia en el `else` de "acota las DOS" y se
        # publicaba con el mensaje MAS TRANQUILIZADOR de los tres. Familia de `89-D1`.
        punt, por = None, "🔴 SIN TEXTO EXTRAIDO: no clasificable, NO se cuenta como dos"
    filas.append({"id": i, "direcciones": n, "motivo": motivo, "lado": d,
                  "contraria_puntuable": punt, "por": por, "texto": (t or "")[:200]})
    print(f"  {i:<10} dir={n} lado={d:<8} contraria_puntuable={str(punt):<5} | {motivo}")
    print(f"             -> {por}")

# ---- (5) LAS TRES COTAS SELLADAS ----------------------------------------------------------
N = len(IDS)
una = [f for f in filas if f["direcciones"] == 1]
dos = [f for f in filas if f["direcciones"] == 2]
una_con = [f for f in una if f["contraria_puntuable"]]
P1a = len(una) / N
P1b = (len(una_con) / len(una)) if una else None
P1c = len(dos)

print("\n" + "="*78)
print(f"=== `110-P1a`  una sola direccion: {len(una)}/{N} = {P1a:.4f}   bar >= 0,60  -> "
      f"{'✅ ACIERTO' if P1a >= 0.60 else '🔴 REFUTADA'}")
if P1b is None: sys.exit("🔴 ABORTA: denominador de `110-P1b` vacio; nada que puntuar")
print(f"=== `110-P1b`  de esas, con contraria PUNTUABLE (>= 10): {len(una_con)}/{len(una)} = "
      f"{P1b:.4f}   bar <= 0,25  -> {'✅ ACIERTO' if P1b <= 0.25 else '🔴 REFUTADA'}")
print(f"=== `110-P1c`  acotan las DOS direcciones: {P1c}   bar >= 1  -> "
      f"{'✅ ACIERTO' if P1c >= 1 else '🔴 REFUTADA'}")
print(f"    las que acotan las dos: {[f['id'] for f in dos]}")
print(f"    las que tienen contraria puntuable: {[f['id'] for f in una_con]}")

json.dump({"denominador_heredado": len(heredado), "denominador_rederivado": N,
           "110-D1_filtro_solo_es_fila": len(solo_fila),
           "cuadra": heredado == rederivado,
           "110-P1a": {"una_direccion": len(una), "denominador": N, "fraccion": P1a,
                       "bar": 0.60, "veredicto": "ACIERTO" if P1a >= 0.60 else "REFUTADA"},
           "110-P1b": {"con_contraria_puntuable": len(una_con), "denominador": len(una),
                       "fraccion": P1b, "bar": 0.25,
                       "veredicto": "ACIERTO" if P1b <= 0.25 else "REFUTADA",
                       "lista": [f["id"] for f in una_con]},
           "110-P1c": {"dos_direcciones": P1c, "bar": 1,
                       "veredicto": "ACIERTO" if P1c >= 1 else "REFUTADA",
                       "lista": [f["id"] for f in dos]},
           "filas": filas},
          open("compose/pasada110_cotas137.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada110_cotas137.json")
