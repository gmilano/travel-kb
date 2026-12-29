#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P5a/b` -- NOMINACION 5 de la 110: las dos pasadas sin commit de sello localizable
(103 y 106). CERO RED (el clon ya se profundizo). 

`110-D6`: los mensajes de sello de esta KB NO son uniformes
(`sello: sobre de predicciones de la pasada N`, `... pasada N`, `sello: pasada N`).
UN SOLO patron hallo 0 de 9 y el resultado PARECIA "no hay historia", no "mi grep esta mal".
=> aqui el patron se ENSANCHA y se declara que es shallow si lo es.
"""
import json, re, subprocess, os

def git(*a):
    return subprocess.run(["git"] + list(a), capture_output=True, text=True, timeout=180).stdout

shallow = git("rev-parse","--is-shallow-repository").strip()
n_commits = len(git("rev-list","--count","HEAD").split())
total = git("rev-list","--count","HEAD").strip()
print(f"=== clon: shallow={shallow}  commits alcanzables={total}")

log = git("log","--format=%H%x09%ad%x09%s","--date=short","--all")
lineas = [l.split("\t") for l in log.splitlines() if l.strip()]
print(f"=== commits leidos del log: {len(lineas)}")

# --- el patron ESTRECHO de la 110, re-ejecutado para reproducir su 7 de 9 -------------
RX_ESTRECHO = re.compile(r'^sello: sobre de predicciones de la pasada (\d+)$', re.I)
# --- el patron ENSANCHADO: cualquier mensaje que empiece por `sello` y lleve un numero -
RX_ANCHO = re.compile(r'^\s*(sello|seal)\b.*?(\d{2,3})\s*$', re.I)
RX_ANCHO2 = re.compile(r'\bpasada\s+(\d{2,3})\b', re.I)

estrecho, ancho = {}, {}
for sha, fecha, msg in lineas:
    m = RX_ESTRECHO.match(msg)
    if m: estrecho[int(m.group(1))] = (sha[:9], fecha, msg)
    if re.match(r'^\s*(sello|seal)\b', msg, re.I):
        m2 = RX_ANCHO.match(msg) or RX_ANCHO2.search(msg)
        if m2: ancho[int(m2.group(len(m2.groups())))] = (sha[:9], fecha, msg)

print(f"\n=== patron ESTRECHO (el de la 110): {len(estrecho)} sellos -> pasadas {sorted(estrecho)}")
print(f"=== patron ENSANCHADO:              {len(ancho)} sellos -> pasadas {sorted(ancho)}")
for n in sorted(ancho):
    sha, fecha, msg = ancho[n]
    print(f"    {n:>4}  {sha}  {fecha}  {msg[:80]}")

# --- fichero de sello EN EL ARBOL, que es la otra direccion de la pregunta -------------
en_arbol = sorted(int(re.search(r'(\d+)', f).group(1))
                  for f in os.listdir("compose")
                  if re.match(r'^predictions_pasada\d+\.md$', f))
print(f"\n=== sobres EN EL ARBOL: {len(en_arbol)} -> {en_arbol[0]}..{en_arbol[-1]}")

CLAVE = [103, 106]
ver = {}
for n in CLAVE:
    commit = ancho.get(n) or estrecho.get(n)
    fich = os.path.exists(f"compose/predictions_pasada{n}.md")
    # quien introdujo el fichero, si no hay commit titulado `sello`
    intro = git("log","--format=%H%x09%ad%x09%s","--date=short","--diff-filter=A","--",
                f"compose/predictions_pasada{n}.md").splitlines()
    ver[n] = {"commit_de_sello": commit[0] if commit else None,
              "mensaje": commit[2] if commit else None,
              "fichero_en_arbol": fich,
              "commit_que_introdujo_el_fichero": (intro[0].split("\t") if intro else None)}
    print(f"\n  pasada {n}: commit titulado `sello` = {commit[0] if commit else 'NO HAY'}"
          f"   fichero en arbol = {fich}")
    if intro:
        s, f_, m_ = intro[0].split("\t")
        print(f"            el fichero lo introdujo {s[:9]} {f_}  «{m_[:70]}»")
    else:
        print(f"            NINGUN commit alcanzable introduce el fichero (historia insuficiente o no existe)")

hallados = len(ancho)
p5a = any(ver[n]["commit_de_sello"] or ver[n]["commit_que_introdujo_el_fichero"] for n in CLAVE)
print(f"\n=== `111-P5a` (>=1 de la 103/106 aparece con sello localizable): "
      f"{'ACIERTO' if p5a else 'REFUTADA'}")
print(f"=== `111-P5b` (el patron ensanchado halla >= 9 sellos en total): MEDIDO {hallados} "
      f"=> {'ACIERTO' if hallados >= 9 else 'REFUTADA'}  (la 110 hallo 7 con el estrecho; "
      f"re-ejecutado aqui: {len(estrecho)})")
json.dump({"shallow": shallow, "commits_alcanzables": int(total),
           "patron_estrecho": {str(k): v for k, v in estrecho.items()},
           "patron_ensanchado": {str(k): v for k, v in ancho.items()},
           "sobres_en_arbol": en_arbol, "verificacion_103_106": ver,
           "111-P5a": {"veredicto": "ACIERTO" if p5a else "REFUTADA"},
           "111-P5b": {"hallados": hallados, "bar": 9,
                       "veredicto": "ACIERTO" if hallados >= 9 else "REFUTADA"}},
          open("compose/pasada111_sellos_git.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada111_sellos_git.json")
