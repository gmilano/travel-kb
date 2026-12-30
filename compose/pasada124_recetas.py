#!/usr/bin/env python3
"""
pasada 124 (travel) — nominacion 1, CERO RED.
Cuenta la COMPOSICION del conjunto "recetas que recomiendan extender QloApps
con un modulo" ANTES de poner un numero en ninguna cota (leccion de 123-M1).

Unidad = BLOQUE delimitado por cabecera markdown, NO linea: una receta cita
QloApps en una linea y dice "modulo" en otra, asi que un grep por linea
mide la coincidencia tipografica, no la recomendacion.
"""
import json, os, re, sys

FICHEROS = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md", "intel/market.md",
    "intel/trends.md", "compose/patterns.md",
]

RE_CAB = re.compile(r'^(#{2,4})\s+(.*)$')
RE_QLO = re.compile(r'qloapps', re.I)
# sitio de la extension: el modulo
RE_MOD = re.compile(r'm[oó]dulo|modules/|module\b', re.I)
# verbo de extension / recomendacion
RE_EXT = re.compile(r'extend|extien|extens|a[ñn]adir|agregar|construir sobre|'
                    r'build on|personaliza|customiz|encima de|sobre el core', re.I)
# marca de retractacion YA PRESENTE (el bloque ya avisa)
RE_RETR = re.compile(r'EULA|Webkul|prohib|propietar|no concede|derivad|'
                     r'Receta P123-1|Patr[oó]n 233|invalid', re.I)

def bloques(path):
    """Devuelve [(linea_cabecera, titulo, [lineas])] del fichero."""
    with open(path, encoding="utf-8") as fh:
        lineas = fh.read().split("\n")
    out, actual = [], None
    for i, l in enumerate(lineas, 1):
        m = RE_CAB.match(l)
        if m:
            if actual:
                out.append(actual)
            actual = {"linea": i, "titulo": m.group(2).strip(), "cuerpo": [l]}
        elif actual:
            actual["cuerpo"].append(l)
    if actual:
        out.append(actual)
    return out

def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    res = {"ficheros": {}, "clases": {}, "miembros": []}
    for f in FICHEROS:
        p = os.path.join(raiz, f)
        if not os.path.exists(p):
            res["ficheros"][f] = "AUSENTE"
            continue
        bs = bloques(p)
        conq = [b for b in bs if any(RE_QLO.search(x) for x in b["cuerpo"])]
        res["ficheros"][f] = {"bloques": len(bs), "con_qloapps": len(conq)}
        for b in conq:
            cuerpo = "\n".join(b["cuerpo"])
            tiene_mod = bool(RE_MOD.search(cuerpo))
            tiene_ext = bool(RE_EXT.search(cuerpo))
            tiene_retr = bool(RE_RETR.search(cuerpo))
            if tiene_mod and tiene_ext and not tiene_retr:
                clase = "A_RECOMIENDA_MODULO_SIN_AVISO"
            elif tiene_mod and tiene_ext and tiene_retr:
                clase = "B_RECOMIENDA_MODULO_CON_AVISO"
            elif tiene_mod and not tiene_ext:
                clase = "C_NOMBRA_MODULO_SIN_RECOMENDAR"
            elif tiene_ext and not tiene_mod:
                clase = "D_EXTIENDE_SIN_NOMBRAR_MODULO"
            else:
                clase = "E_SOLO_CITA_QLOAPPS"
            res["clases"][clase] = res["clases"].get(clase, 0) + 1
            res["miembros"].append({
                "fichero": f, "linea": b["linea"],
                "titulo": b["titulo"][:120], "clase": clase,
                "mod": tiene_mod, "ext": tiene_ext, "retr": tiene_retr,
            })
    print(json.dumps(res, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
