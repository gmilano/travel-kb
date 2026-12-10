#!/usr/bin/env python3
"""Pasada 50 / Receta 161 — censo y diff de releases NDC desde los XSD, sin credenciales.
Ejecutar: python3 -I ndc_release_diff.py <dir_release_A> <dir_release_B>"""
import sys,glob,os
from lxml import etree
XS="{http://www.w3.org/2001/XMLSchema}"
def messages(d):
    """Elementos globales declarados: el conjunto de MENSAJES que la release expone."""
    out={}
    for f in sorted(glob.glob(os.path.join(d,"*.xsd"))):
        try: root=etree.parse(f).getroot()
        except Exception as e: out.setdefault("__PARSE_ERROR__",[]).append((os.path.basename(f),str(e)[:60])); continue
        for el in root.findall(XS+"element"):
            n=el.get("name")
            if n: out.setdefault(n,[]).append(os.path.basename(f))
    return out
def compile_check(d):
    """Intenta compilar cada XSD con lxml: prueba que el grafo de includes RESUELVE."""
    ok=bad=0; errs=[]
    for f in sorted(glob.glob(os.path.join(d,"*.xsd"))):
        try: etree.XMLSchema(etree.parse(f)); ok+=1
        except Exception as e:
            bad+=1
            if len(errs)<4: errs.append((os.path.basename(f),str(e).split("\n")[0][:95]))
    return ok,bad,errs
A,B=sys.argv[1],sys.argv[2]
for d in (A,B):
    m=messages(d); pe=m.pop("__PARSE_ERROR__",[])
    ok,bad,errs=compile_check(d)
    print(f"=== {d}")
    print(f"  ficheros XSD: {len(glob.glob(os.path.join(d,'*.xsd')))} | elementos globales: {len(m)} | errores de parseo: {len(pe)}")
    print(f"  compilan con lxml: {ok} OK / {bad} FALLAN")
    for n,e in errs: print(f"     - {n}: {e}")
ma,mb=messages(A),messages(B); ma.pop("__PARSE_ERROR__",None); mb.pop("__PARSE_ERROR__",None)
sa,sb=set(ma),set(mb)
print(f"\n=== DIFF {os.path.basename(A)} -> {os.path.basename(B)}")
print(f"  comunes: {len(sa&sb)} | sólo en A: {len(sa-sb)} | sólo en B: {len(sb-sa)}")
print(f"  sólo en A (primeros 12): {sorted(sa-sb)[:12]}")
print(f"  sólo en B (primeros 12): {sorted(sb-sa)[:12]}")
