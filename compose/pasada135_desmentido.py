#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- cota `135-P3` (nominacion 3 de la 134). CERO RED.

Publica la TABLA DE DESMENTIDO de las 102 celdas que la 134 nombro con fichero y linea:
lo que la celda publica y la familia LEIDA del fichero del repositorio.

🔑 Es la forma de ejecutar la nominacion 4 de la 133 sin chocar con la regla de CERO BORRADOS:
**no se corrige la celda, se publica el desmentido.** Un lector que caiga en la celda original la
encuentra; un lector que lea la tabla encuentra la correccion.

🔴 Las lineas de la 134 se midieron ANTES de los prepends de esta pasada en los dos `trending.md`.
Este instrumento **RE-VERIFICA cada linea contra el fichero vivo** y, si el contenido se ha
desplazado, lo busca de nuevo por el texto de la celda. Una linea que no se re-encuentra se
publica como `??` y se CUENTA, nunca se calla.
"""
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
MARCADOR = re.compile(r'NOASSERTION|SIN CONCESI[OÓ]N|SIN_CONCESION_LOCALIZABLE|'
                      r'sin concesi[oó]n localizable', re.I)

def marcador_de(linea):
    m = MARCADOR.search(linea)
    return m.group(0) if m else None

if __name__ == "__main__":
    filas = json.load(open(os.path.join(AQUI, "pasada134_filas.json")))["detalle"]
    assert len(filas) == 102, "el denominador sellado es 102, no %d" % len(filas)
    cache, salida, movidas, perdidas = {}, [], 0, 0
    for f in filas:
        ruta = os.path.join(RAIZ, f["fichero"])
        if ruta not in cache:
            cache[ruta] = open(ruta, encoding="utf-8").read().split("\n")
        ls = cache[ruta]
        n, frag = f["linea"], f["celda"][:70]
        vivo = ls[n - 1] if 0 < n <= len(ls) else ""
        if frag and frag in vivo:
            estado = "ok"
        else:
            cand = [i + 1 for i, l in enumerate(ls) if frag and frag in l]
            if len(cand) == 1:
                n, estado, movidas = cand[0], "movida", movidas + 1
            elif len(cand) > 1:
                # 🔑 El texto de la celda aparece VARIAS veces en el mismo fichero: es lo normal
                # en un fichero append-only, donde la misma fila se republica en dos secciones
                # fechadas. No es ambiguedad de verdad mientras el NUMERO de candidatos coincida
                # con el numero de celdas que la 134 cito para ese mismo (fichero, texto): se
                # emparejan EN ORDEN, que es el unico emparejamiento que conserva el desplazamiento.
                hermanas = sorted(g["linea"] for g in filas
                                  if g["fichero"] == f["fichero"] and g["celda"][:70] == frag)
                if len(hermanas) == len(cand):
                    n = cand[hermanas.index(f["linea"])]
                    estado, movidas = "movida", movidas + 1
                else:
                    estado, perdidas = "??", perdidas + 1
            else:
                estado, perdidas = "??", perdidas + 1
        vivo = ls[n - 1] if 0 < n <= len(ls) else ""
        salida.append({**f, "linea_verificada": n, "estado": estado,
                       "marcador": marcador_de(vivo) or marcador_de(f["celda"]) or "—"})
    print("celdas: %d   ·   linea confirmada: %d   ·   re-localizada: %d   ·   no localizada: %d"
          % (len(salida), sum(s["estado"] == "ok" for s in salida), movidas, perdidas))
    por_fich = {}
    for s in salida: por_fich[s["fichero"]] = por_fich.get(s["fichero"], 0) + 1
    print("por fichero:", por_fich)
    fams = {}
    for s in salida: fams[s["familia_leida"]] = fams.get(s["familia_leida"], 0) + 1
    print("familias leidas:", dict(sorted(fams.items(), key=lambda x: -x[1])))

    # --- la tabla markdown, ordenada por fichero y linea
    out = []
    for s in sorted(salida, key=lambda x: (x["fichero"], x["linea_verificada"])):
        celda = s["celda"].strip().replace("|", "\\|")
        celda = (celda[:96] + "…") if len(celda) > 96 else celda
        out.append("| `%s:%d`%s | [`%s`](https://github.com/%s) | `%s` | **%s** | `%s` |" % (
            s["fichero"], s["linea_verificada"], "" if s["estado"] == "ok" else " ⚠`%s`" % s["estado"],
            s["slug"], s["slug"], s["marcador"], s["familia_leida"], s["en"]))
    open(os.path.join(AQUI, "pasada135_desmentido.md"), "w", encoding="utf-8").write("\n".join(out))
    json.dump({"n": len(salida), "confirmadas": sum(s["estado"] == "ok" for s in salida),
               "movidas": movidas, "no_localizadas": perdidas, "por_fichero": por_fich,
               "familias": fams, "detalle": salida},
              open(os.path.join(AQUI, "pasada135_desmentido.json"), "w"),
              ensure_ascii=False, indent=1)
    print("\nfilas markdown escritas:", len(out))
