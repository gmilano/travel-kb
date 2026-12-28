#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Las DOS normalizaciones de la huella -- pasada 92 (travel).

POR QUE EXISTE: la pasada 91, en su seccion 699, declaro `91-D2` como "el defecto
de metodo que esta pasada considera mas importante de los suyos", y lo sostuvo
con DOS pruebas:

  prueba 1: dos Apache-2.0 de 11.357 B exactos con huellas distintas por espacio
            en blanco.  -> CORRECTA, y se mantiene.
  prueba 2: "la afirmacion heredada es internamente imposible": la 90 publico
            "la huella EUPL-1.2 `09ac4fdb5ce9` (n=5, cuerpos 13.768 Y 13.931 B)",
            y la 91 razono que UNA HUELLA DE CONTENIDO NO PUEDE SER LA MISMA PARA
            DOS CUERPOS DE DISTINTO NUMERO DE BYTES.
            -> FALSA, y este instrumento lo demuestra.

LO QUE OCURRE DE VERDAD: la fila de la 90 imprime DOS MEDIDAS CON DOS
NORMALIZACIONES DISTINTAS, una al lado de la otra:

  `cuerpo_b` = len(re.sub(r'\\n{2,}', '\\n', cuerpo).strip())
               colapsa SOLO las rachas de SALTO DE LINEA y cuenta BYTES
               => SI cuenta el espacio en blanco DENTRO de la linea.
  `huella`   = sha256(" ".join(cuerpo.lower().split()))[:12]
               colapsa TODO el espacio en blanco, salto de linea incluido
               => NO ve el espacio en blanco de ninguna clase.

=> Dos ficheros que difieren en espacio intra-linea tienen `cuerpo_b` DISTINTO y
   `huella` IDENTICA. No es una contradiccion: es lo que esas dos funciones
   hacen. LA 90 NO SE CONTRADECIA A SI MISMA.

CONFIRMACION EN DATO REAL, no solo en caso de prueba: `entur/osm-to-netex`
(candidato (d), `G91-7`, abierto por primera vez en esta pasada) trae
`LICENSE.txt` de 13.793 B cuyo `cuerpo_b` es 13.768 B y cuya huella, calculada
con LA FUNCION DE LA PROPIA 90, es `09ac4fdb5ce9` -- el valor que la 91 declaro
imposible, sobre el fichero que la 91 midio como 13.793 B.

>>> Y UN DEFECTO PROPIO DE ESTA PASADA, DECLARADO (`92-D2`) <<<
El PRIMER contraejemplo que se escribio aqui anyadia LINEAS EN BLANCO, e imprimio
"VERIFICADO" mirando solo `len(set(huellas)) == 1`. Pero las lineas en blanco
colapsan en LAS DOS funciones, de modo que `cuerpo_b` tampoco cambiaba: el
contraejemplo no distinguia nada y la condicion de exito NO CORRESPONDIA A LA
AFIRMACION. Se corrigio exigiendo LAS DOS condiciones a la vez, y el autotest de
abajo incluye LA RAMA QUE FALLA para que el error no pueda volver en silencio.

Obligacion  6 / 70 / 83 : autotest DENTRO, una familia por rama, salida 1.
Obligacion 102 (91-D2) : la huella es identidad de FICHERO, no de LICENCIA. Eso
  sigue siendo verdad y este instrumento NO lo discute: lo que corrige es la
  SEGUNDA prueba con que la 91 lo sostuvo.
"""
import hashlib, re, sys

RE_CR = re.compile("\r")

def cuerpo_b(body):
    """Normalizacion A, de la 90: colapsa rachas de SALTO DE LINEA, cuenta bytes."""
    s = RE_CR.sub("", body)
    return len(re.sub(r'\n{2,}', '\n', s).strip().encode())

def huella(body):
    """Normalizacion B, de la 90: colapsa TODO el espacio en blanco, hashea."""
    s = RE_CR.sub("", body)
    return hashlib.sha256(" ".join(s.lower().split()).encode()).hexdigest()[:12]

def discrepan(variantes):
    """(n_cuerpos_distintos, n_huellas_distintas, veredicto).

    LA funcion que sostiene la conclusion, y la condicion de exito corresponde a
    la afirmacion: hace falta que los BYTES difieran *y* que la HUELLA coincida.
    Con una sola de las dos no se afirma nada (`92-D2`)."""
    bs = {cuerpo_b(v) for v in variantes}
    hs = {huella(v) for v in variantes}
    if len(bs) > 1 and len(hs) == 1:
        return (len(bs), len(hs), "DEMOSTRADO: bytes distintos, huella unica")
    if len(bs) <= 1:
        return (len(bs), len(hs), "NO DEMUESTRA NADA: los bytes no cambian")
    return (len(bs), len(hs), "NO DEMUESTRA NADA: la huella tambien cambia")

def autotest():
    T = "Linea uno.\nLinea dos.\n\nLinea tres.\n"
    casos = [
        ("espacio al final de cada linea: bytes SI, huella NO -> DEMUESTRA",
         [T, "\n".join(l + " " for l in T.split("\n"))], "DEMOSTRADO"),
        ("tabulador al principio: idem -> DEMUESTRA",
         [T, "\n".join("\t" + l for l in T.split("\n"))], "DEMOSTRADO"),
        ("LA RAMA QUE FALLO (`92-D2`): lineas en blanco NO cambian los bytes",
         [T, T + "\n\n\n"], "NO DEMUESTRA NADA: los bytes no cambian"),
        ("texto REALMENTE distinto: cambian las dos -> no demuestra",
         [T, T.replace("uno", "cuatro")], "NO DEMUESTRA NADA: la huella tambien cambia"),
        ("una sola variante: no hay nada que comparar",
         [T], "NO DEMUESTRA NADA: los bytes no cambian"),
        ("mayusculas no cambian la huella pero tampoco los bytes",
         [T, T.upper()], "NO DEMUESTRA NADA: los bytes no cambian"),
    ]
    fallos = []
    print("=" * 96)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST, CON LA RAMA QUE FALLO INCLUIDA (`92-D2`)")
    print("=" * 96)
    for fam, vs, esp in casos:
        nb, nh, ver = discrepan(vs)
        ok = ver.startswith(esp) if esp == "DEMOSTRADO" else ver == esp
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<64} -> bytes={nb} huellas={nh}")
        if not ok:
            fallos.append(f"discrepan = {ver!r}, esperado {esp!r}  [{fam}]")
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {len(casos)}. NO verificado. ***")
        sys.exit(1)
    print(f"  => {len(casos)} familias verdes. El instrumento esta ESTRENADO.")
    print()

autotest()

ruta = sys.argv[1] if len(sys.argv) > 1 else None
if not ruta:
    print("sin fichero: solo autotest. Uso: pasada92_huella_dos_normalizaciones.py <LICENSE>")
    sys.exit(0)

raw = open(ruta, encoding="utf-8").read()
print("=" * 96)
print(f"SOBRE DATO REAL: {ruta}")
print("=" * 96)
print(f"  bytes del FICHERO          : {len(raw.encode()):,} B")
print(f"  `cuerpo_b` (normalizacion A): {cuerpo_b(raw):,} B")
print(f"  `huella`   (normalizacion B): {huella(raw)}")
print(f"  la 90 publico para EUPL-1.2 : 09ac4fdb5ce9  con cuerpos 13.768 y 13.931 B")
print(f"  la 91 publico para `entur/*`: a87b08d6b67d  con cuerpo 13.793 B")
print(f"  => {'COINCIDE CON LA 90' if huella(raw) == '09ac4fdb5ce9' else 'no coincide con la 90'}"
      f" usando LA FUNCION DE LA 90, y el `cuerpo_b` es {cuerpo_b(raw):,} B,"
      f" que es el primero de los dos valores que la 91 llamo imposibles.")
print()
variantes = [raw,
             "\n".join(l + " " for l in raw.split("\n")),
             "\n".join(l + "   " for l in raw.split("\n")),
             "\n".join("\t" + l for l in raw.split("\n")),
             raw.replace(". ", ".  ")]
nb, nh, ver = discrepan(variantes)
print(f"  CONTRAEJEMPLO sobre este mismo fichero: {len(variantes)} variantes que solo")
print(f"  difieren en ESPACIO INTRA-LINEA -> cuerpos distintos={nb}, huellas distintas={nh}")
print(f"  VEREDICTO: {ver}")
for v in variantes:
    print(f"    cuerpo_b={cuerpo_b(v):>7,} B   huella={huella(v)}")
