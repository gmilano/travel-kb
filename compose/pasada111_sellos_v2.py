#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-M1` -- el ARREGLO del arreglo. CERO RED.

`110-D6` dijo: "los mensajes de sello no son uniformes; un solo patron hallo 0 de 9".
La 111 ENSANCHO el patron y hallo 31 ... y SIGUIO fallando en la pasada 96, cuyo mensaje es
`pasada 96: SELLO -- ...` (el sustantivo en MEDIO y en mayuscula, no al principio).
🔑 La leccion no es "ensanchar mas el patron": es que la pregunta por el MENSAJE es la
pregunta equivocada. La pregunta sin patron es **que commit INTRODUJO el fichero del sobre**,
y esa no depende de como se redacto el titulo.
"""
import json, os, re, subprocess

def git(*a):
    return subprocess.run(["git"] + list(a), capture_output=True, text=True, timeout=300).stdout

sobres = sorted(int(re.search(r'(\d+)', f).group(1)) for f in os.listdir("compose")
                if re.match(r'^predictions_pasada\d+\.md$', f))
print(f"=== sobres en el arbol: {len(sobres)} ({sobres[0]}..{sobres[-1]})")
print(f"=== commit mas antiguo alcanzable: {git('log','--format=%ad','--date=short').splitlines()[-1]}")

filas, sin = [], []
for n in sobres:
    ruta = f"compose/predictions_pasada{n}.md"
    out = git("log","--format=%H%x09%ad%x09%s","--date=short","--diff-filter=A","--",ruta).splitlines()
    if out:
        sha, fecha, msg = out[0].split("\t", 2)
        # ¿el commit que lo introdujo contiene SOLO el sobre? (sello en commit PROPIO)
        ficheros = [x for x in git("show","--name-only","--format=",sha).splitlines() if x.strip()]
        filas.append({"pasada": n, "sha": sha[:9], "fecha": fecha, "mensaje": msg,
                      "ficheros_en_el_commit": len(ficheros),
                      "commit_propio": len(ficheros) == 1,
                      "dice_sello": bool(re.search(r'\b(sello|seal)\b', msg, re.I))})
    else:
        sin.append(n)

print(f"\n=== sobres CON commit introductor alcanzable: {len(filas)} / {len(sobres)}")
print(f"=== sobres SIN commit alcanzable (historia): {len(sin)} -> {sin}")
propios = [f for f in filas if f["commit_propio"]]
dicen  = [f for f in filas if f["dice_sello"]]
no_dicen = [f for f in filas if not f["dice_sello"]]
print(f"=== de los {len(filas)}: {len(propios)} en COMMIT PROPIO (solo el sobre) · "
      f"{len(dicen)} cuyo mensaje dice sello/seal · {len(no_dicen)} que NO lo dicen")
if no_dicen:
    print("\n  🔴 los que NINGUN patron sobre el MENSAJE encontraria:")
    for f in no_dicen:
        print(f"    pasada {f['pasada']:>4}  {f['sha']}  {f['fecha']}  «{f['mensaje'][:78]}»")

# formas de mensaje, contadas
formas = {}
for f in dicen:
    m = f["mensaje"]
    if re.match(r'^sello:', m, 0):      k = "`sello:` (es, al principio)"
    elif re.match(r'^seal:', m, 0):     k = "`seal:` (en, al principio)"
    else:                               k = "el sustantivo NO va al principio"
    formas[k] = formas.get(k, 0) + 1
print(f"\n=== FORMAS de mensaje entre los {len(dicen)} que lo dicen:")
for k, v in sorted(formas.items(), key=lambda x: -x[1]):
    print(f"    {v:>3}  {k}")

json.dump({"sobres_en_arbol": sobres, "con_commit": len(filas), "sin_commit_alcanzable": sin,
           "en_commit_propio": len(propios), "mensaje_dice_sello": len(dicen),
           "mensaje_NO_dice_sello": [f["pasada"] for f in no_dicen],
           "formas_de_mensaje": formas, "filas": filas},
          open("compose/pasada111_sellos_v2.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada111_sellos_v2.json")
