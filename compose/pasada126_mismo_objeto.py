#!/usr/bin/env python3 -I
# -*- coding: utf-8 -*-
"""pasada 126 (travel) -- 126-P1 y 126-P2. CERO RED.

Adjudica cuales de los 39 reclamos de `126-M1` son REALMENTE comparables, con una
regla EXPLICITA de MISMO OBJETO, y solo despues compara cardinalidades.

REGLA DE MISMO OBJETO (mecanica y auditable, no a ojo):
  Un reclamo "<N> <sustantivo>" que cita el fichero F es COMPARABLE si y solo si
   (a) F existe en el repo,
   (b) F NO es un fichero de CONTENIDO .md  -- ahi el numero cuenta filas publicadas,
       no una lista transcrita, y la "cardinalidad" del .md (miles de filas de tabla)
       no es lo que el comentario afirma;
   (c) F rinde una lista literal comparable, y
   (d) 🔑 EL SUSTANTIVO DECLARADO APARECE DENTRO DE F. Si un comentario dice haber
       leido "21 grafias" de F, F tiene que hablar de "grafias". Este es el test que
       convierte "hay un numero y hay un fichero" en "los dos cuentan LO MISMO".

Para .json se calculan DOS cardinalidades (nivel superior y la mayor lista anidada) y
solo se acusa MISMATCH si el valor declarado no coincide con NINGUNA. Es deliberadamente
CONSERVADOR: esta pasada intenta no FABRICAR desajustes, que es el modo de mentir que
`126-M1` ya detecto dos veces en mi propio detector.
"""
import json, os, re, sys, unicodedata

R = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
RE_FICH = re.compile(r"[\w./-]+\.(?:py|sh|json|tsv|md)", re.I)
RE_CARD = re.compile(r"\b(\d{1,4})\s+([a-záéíóúñ][a-záéíóúñ_]{3,})s\b", re.I)
NO_SON_CARD = {'pasada','pasadas','obligacion','obligaciones','linea','lineas','bytes','veces'}
CONTENIDO_MD = ('agents/', 'repos/', 'intel/', 'verticals/', 'compose/patterns.md')


def sin_tilde(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn").lower()


def cardinalidades(rel):
    """Devuelve (lista_de_cardinalidades_plausibles, metodo)."""
    abs_ = os.path.join(KB, rel)
    if not os.path.exists(abs_):
        return [], "NO_EXISTE"
    txt = open(abs_, encoding="utf-8", errors="replace").read()
    ext = rel.rsplit(".", 1)[-1].lower()
    if ext == "json":
        try:
            d = json.loads(txt)
        except ValueError:
            return [], "JSON_INVALIDO"
        out = []
        if isinstance(d, (list, dict)):
            out.append(len(d))
        if isinstance(d, dict):                      # lista anidada mayor
            may = 0
            for v in d.values():
                if isinstance(v, (list, dict)):
                    may = max(may, len(v))
            if may:
                out.append(may)
        return sorted(set(out)), "json: nivel superior + mayor lista anidada"
    if ext in ("py", "sh"):
        mejor = -1
        for m in re.finditer(r"[\[\(]([^][()]{0,4000})[\]\)]", txt, re.DOTALL):
            n = len(re.findall(r"""["']([^"']+)["']""", m.group(1)))
            mejor = max(mejor, n)
        # en .sh las listas suelen ser heredoc/variable: se cuentan lineas no vacias
        # de la mayor asignacion multilinea
        for m in re.finditer(r"=\s*['\"]([^'\"]{20,4000})['\"]", txt, re.DOTALL):
            n = len([l for l in m.group(1).split("\n") if l.strip()])
            mejor = max(mejor, n)
        return ([mejor] if mejor > 0 else []), "mayor lista literal / mayor asignacion multilinea"
    return [], "TIPO_NO_COMPARABLE"


def main():
    d = json.load(open(os.path.join(R, "pasada126_transcripciones.json"), encoding="utf-8"))
    testables, descartados = [], []
    for c in d["censo_con_fichero"]:
        if c["instrumento"].endswith("pasada126_transcripciones.py"):
            continue
        limpio = RE_FICH.sub(" ", c["extracto"])
        limpio = re.sub(r"pasada\s*\d+", " ", limpio, flags=re.I)
        limpio = re.sub(r"[Oo]bligacion\s*\d+", " ", limpio)
        limpio = re.sub(r"coding[:=]\s*utf-?8", " ", limpio, flags=re.I)
        reclamos = [(int(m.group(1)), m.group(2) + "s") for m in RE_CARD.finditer(limpio)
                    if m.group(2).lower() not in NO_SON_CARD
                    and not (1900 <= int(m.group(1)) <= 2100)]
        if not reclamos:
            continue
        for rec in c.get("resolucion", []):
            F = rec["resuelto"]
            if not os.path.exists(os.path.join(KB, F)):
                descartados.append((c["instrumento"], F, "b:NO_EXISTE")); continue
            if F.endswith(".md") and F.startswith(CONTENIDO_MD):
                descartados.append((c["instrumento"], F, "b:FICHERO_DE_CONTENIDO")); continue
            cards, metodo = cardinalidades(F)
            if not cards:
                descartados.append((c["instrumento"], F, "c:%s" % metodo)); continue
            cuerpo_F = sin_tilde(open(os.path.join(KB, F), encoding="utf-8",
                                      errors="replace").read())
            for (n, sust) in reclamos:
                raiz = sin_tilde(sust)[:-1][:7]          # "grafias" -> "grafia"
                if raiz not in cuerpo_F:
                    descartados.append((c["instrumento"], F,
                                        "d:'%s' NO APARECE en el citado" % sust)); continue
                testables.append({
                    "instrumento": c["instrumento"], "linea": c["linea"],
                    "declara": "%d %s" % (n, sust), "n_declarado": n,
                    "fichero_citado": F, "cardinalidades_reales": cards,
                    "metodo": metodo,
                    "VEREDICTO": "COINCIDE" if n in cards else "DESAJUSTE",
                })

    desaj = [t for t in testables if t["VEREDICTO"] == "DESAJUSTE"]
    out = {"pasada": 126, "red": "CERO",
           "poblacion_de_126_M1": 39,
           "TESTABLES_tras_regla_mismo_objeto": len(testables),
           "COINCIDEN": len(testables) - len(desaj),
           "DESAJUSTES": len(desaj),
           "testables": testables,
           "descartados_por_la_regla": [{"instrumento": a, "fichero": b, "motivo": c}
                                        for a, b, c in descartados]}
    json.dump(out, open(os.path.join(R, "pasada126_mismo_objeto.json"), "w",
                        encoding="utf-8"), ensure_ascii=False, indent=1)
    print("poblacion de 126-M1 .............................. 39")
    print("TESTABLES tras la regla de MISMO OBJETO .......... %d   (126-P1: bar <= 8)" % len(testables))
    print("  de esos, COINCIDEN ............................. %d" % (len(testables) - len(desaj)))
    print("  de esos, DESAJUSTE ............................. %d   (126-P2: bar >= 2)" % len(desaj))
    print()
    for t in testables:
        print("  [%s] %s:%s" % (t["VEREDICTO"], t["instrumento"], t["linea"]))
        print("      declara '%s'  vs  %s reales en %s" %
              (t["declara"], t["cardinalidades_reales"], t["fichero_citado"]))
    print()
    from collections import Counter
    print("descartes por clausula:", Counter(c.split(":")[0] for _a, _b, c in descartados))
    return 0


if __name__ == "__main__":
    sys.exit(main())
