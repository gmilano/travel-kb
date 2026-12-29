#!/usr/bin/env python3 -I
"""Puntuacion de `115-P1c`, `115-P2a/b`, `115-P3a/b`. CERO RED.
Obligacion 141: se imprimen los CARDINALES INTERMEDIOS de cada clase, no solo el resultado.
115-D3: 'mas de un FICHERO' != 'mas de una RUTA' (main/X y master/X son el mismo fichero)."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = json.load(open("compose/pasada115_concesiones.json", encoding="utf-8"))["hallazgos"]
O = json.load(open("compose/pasada115_objetivos.json", encoding="utf-8"))
censo = json.load(open("compose/pasada115_censo_puentes_crudo.json", encoding="utf-8"))["por_norma"]

def resuelve(f): return bool(f["familia"]) and not any(
    k in f["familia"].upper() for k in ("DESCONOC","NO CONCEDE","AVISO"))

# ---------------- 115-P1c : filas nuevas con la concesion LEIDA ----------------
nuevos = O["nuevos"]
con_concesion = [s for s in nuevos if s in C and any(resuelve(f) for f in C[s]["ficheros"])]
sin_fichero  = [s for s in nuevos if s not in C]
sin_resolver = [s for s in nuevos if s in C and not any(resuelve(f) for f in C[s]["ficheros"])]
print("="*100)
print(f"115-P1c  slugs NUEVOS de la sonda          : {len(nuevos)}")
print(f"         con concesion LEIDA del fichero   : {len(con_concesion)}")
print(f"         con fichero pero SIN resolver     : {len(sin_resolver)} {sin_resolver}")
print(f"         SIN fichero en 52 rutas           : {len(sin_fichero)} {sin_fichero}")
print(f"         🔴 COTA SELLADA (obligacion 142)  : >= 45  ⇒ "
      f"{'ACIERTO' if len(con_concesion) >= 45 else 'REFUTADA'}")

# ---------------- 115-P2 : el censo de puentes ----------------
# un puente CUENTA si emite la norma GLOBAL de su plano y su concesion se LEYO del fichero
PUENTE_OK = {
 "NeTEx":        ["entur/netex-gtfs-converter-java","entur/damu",
                  "theoremus-urban-solutions/netex-gtfs-converter"],
 "TransXChange": ["itsleeds/UK2GTFS","HTenkanen/transx2gtfs",
                  "Transporter-Project/transxchange-to-gtfs"],
 "VDV":          ["OpenDataVBB/gtfs-rt-feed","sebastianknopf/vdv736gtfsrt","patrickbr/vdv4522gtfs"],
 "SIRI":         ["entur/kishar","OneBusAway/onebusaway-gtfs-realtime-from-siri-cli",
                  "catenarytransit/siri-gtfs_rt"],
 "TRIAS/OJP":    [],   # medido: `trias gtfs converter` y `ojp gtfs converter` ⇒ total_count 0
 "DATEX II":     [],   # plano VIAL, no de transito: ningun conversor emite GTFS
 "SSIM":         [],   # medido: `ssim ndc` ⇒ total_count 0. Lo que existe son PARSERS a JSON
 "EDIFACT/PADIS":[],   # medido: `padis ndc converter` ⇒ total_count 0
}
p2, huecos = {}, []
for norma, cands in PUENTE_OK.items():
    leidos = [(s, [f for f in C.get(s, {}).get("ficheros", []) if resuelve(f)]) for s in cands]
    ok = [(s, fs[0]["familia"], fs[0]["ruta"], fs[0]["bytes"]) for s, fs in leidos if fs]
    examinados = censo[norma]["candidatos_examinados"]
    p2[norma] = {"norma_global": censo[norma]["norma_global"], "candidatos_examinados": examinados,
                 "puentes_con_concesion_LEIDA": ok, "tiene_puente": bool(ok)}
    if not ok: huecos.append(norma)
    print(f"\n  {norma:<14} -> {censo[norma]['norma_global']:<8} candidatos={examinados:>2}  "
          f"puentes con concesion LEIDA={len(ok)}")
    for s, fam, ruta, b in ok: print(f"       ✅ {s:<52} {fam:<14} {ruta} ({b} B)")
    if not ok: print(f"       🔴 HUECO: 0 puentes con concesion leida sobre {examinados} candidatos examinados")
con_puente = [n for n, v in p2.items() if v["tiene_puente"]]
print(f"\n115-P2a  normas con puente y concesion LEIDA : {len(con_puente)} de 8  {con_puente}")
print(f"         🔴 COTA SELLADA: >= 5 de 8 ⇒ {'ACIERTO' if len(con_puente) >= 5 else 'REFUTADA'}")
print(f"115-P2b  huecos nombrados                    : {len(huecos)}  {huecos}")
print(f"         COTA SELLADA: >= 1 hueco ⇒ {'ACIERTO' if huecos else 'REFUTADA'}")

# ---------------- 115-P3a : CONCESION POR REFERENCIA ----------------
muestra = O["muestra_corpus"]
leidos_m   = [s for s in muestra if s in C]
norsvl     = [s for s in leidos_m if not any(resuelve(f) for f in C[s]["ficheros"])]
remiten    = [(s, f["ruta"], f["bytes"], f["fragmento"])
              for s in norsvl for f in C[s]["ficheros"] if f["REMITE"]]
slugs_rem  = sorted({s for s, *_ in remiten})
print("\n" + "="*100)
print(f"115-P3a  muestra del corpus (semilla 115)       : {len(muestra)}")
print(f"         con algun fichero de concesion leido   : {len(leidos_m)}")
print(f"         🔴 DENOMINADOR: fichero existe, NO resuelve a familia : {len(norsvl)}")
for s in norsvl:
    for f in C[s]["ficheros"]:
        print(f"           {s:<46} {f['ruta']:<22} {f['bytes']:>6}B  REMITE={f['REMITE']}")
if len(norsvl) >= 30:
    frac = len(slugs_rem)/len(norsvl)
    ver3a = "ACIERTO" if frac >= 0.10 else "REFUTADA"
    print(f"         REMITEN a otro proyecto: {len(slugs_rem)} de {len(norsvl)} = {frac:.1%}  "
          f"⇒ cota >= 10 % ⇒ {ver3a}")
else:
    frac, ver3a = (len(slugs_rem)/len(norsvl) if norsvl else None), "NO MEDIBLE"
    print(f"         🔴 EL DENOMINADOR NO LLEGA A 30 (es {len(norsvl)}): la cota se sello sobre "
          f"'una muestra de >= 30 slugs cuyo fichero existe pero no resuelve' ⇒ NO MEDIBLE.")
    print(f"         Lo medido SI se publica: {len(slugs_rem)} de {len(norsvl)} remiten"
          + (f" = {frac:.1%}" if frac is not None else ""))

# ---------------- 115-P3b : nucleo no comercial (115-D3 aplicado) ----------------
NOCOM = {"LICENSE-PROSPERITY.md","LICENSE-PROSPERITY","LICENSE-NC","LICENSE-NC.md",
         "LICENSE-COMMERCIAL","LICENSE-COMMERCIAL.md","LICENSE-NONCOMMERCIAL"}
multi_nombre = [s for s, v in C.items() if v["nombres_distintos"] > 1]
multi_ruta   = [s for s, v in C.items() if v["rutas_totales"] > 1]
con_nocom    = [(s, [f["nombre"] for f in C[s]["ficheros"] if f["nombre"] in NOCOM])
                for s in C if any(f["nombre"] in NOCOM for f in C[s]["ficheros"])]
print("\n" + "="*100)
print(f"115-P3b  slugs con mas de una RUTA   : {len(multi_ruta)}")
print(f"         slugs con mas de un FICHERO : {len(multi_nombre)}  {multi_nombre}")
print(f"         🔴 115-D3: la diferencia ({len(multi_ruta)-len(multi_nombre)}) son `main/X` y "
      f"`master/X`, EL MISMO FICHERO contado dos veces. Usar rutas habria inflado el denominador "
      f"{len(multi_ruta)/max(len(multi_nombre),1):.1f}x.")
print(f"         con nombre NO COMERCIAL     : {len(con_nocom)}  {con_nocom}")
ver3b = "ACIERTO" if con_nocom else "REFUTADA"
print(f"         COTA SELLADA: >= 1 ⇒ {ver3b}   (tasa base declarada: Patron 196, 0 de 85)")

out = {"115-P1c": {"nuevos": len(nuevos), "con_concesion_leida": len(con_concesion),
        "sin_fichero": sin_fichero, "sin_resolver": sin_resolver, "cota": ">= 45",
        "veredicto": "ACIERTO" if len(con_concesion) >= 45 else "REFUTADA",
        "slugs": con_concesion},
 "115-P2": {"por_norma": p2, "con_puente": con_puente, "huecos": huecos,
        "115-P2a": {"cota": ">= 5 de 8", "medido": f"{len(con_puente)} de 8",
                    "veredicto": "ACIERTO" if len(con_puente) >= 5 else "REFUTADA"},
        "115-P2b": {"cota": ">= 1 hueco nombrado", "medido": f"{len(huecos)}",
                    "veredicto": "ACIERTO" if huecos else "REFUTADA"}},
 "115-P3a": {"muestra": len(muestra), "con_fichero_leido": len(leidos_m),
        "denominador_no_resuelve": len(norsvl), "remiten": len(slugs_rem),
        "slugs_que_remiten": remiten, "cota": ">= 10 % de >= 30", "veredicto": ver3a},
 "115-P3b": {"multi_ruta": len(multi_ruta), "multi_fichero": len(multi_nombre),
        "multi_fichero_slugs": multi_nombre, "con_nombre_no_comercial": con_nocom,
        "cota": ">= 1", "veredicto": ver3b,
        "115-D3": "main/X y master/X son EL MISMO FICHERO: deduplicar por NOMBRE, no por ruta"}}
json.dump(out, open("compose/pasada115_puntuacion.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada115_puntuacion.json")
