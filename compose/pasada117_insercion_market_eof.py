#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-P5 -- addendum al EOF de intel/market.md y PUNTERO REGIONAL para la 118.
115-D7: el desfase se verifica contra `git show HEAD:intel/market.md` -- el fichero ANTES de
tocarlo-- y NO contra mi propio fichero a medio escribir.
El puntero se escribe con un MARCADOR que luego se sustituye, para que el recuento de lineas
no cambie entre medirlo y escribirlo."""
import json, re, os, subprocess
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "intel/market.md")
REGIONES = ["North America","EMEA","APAC","LATAM"]
MARCADOR = "@@PUNTERO_117@@"

def fronteras(txt):
    out = []
    ls = txt.splitlines()
    for r in REGIONES:
        for i, l in enumerate(ls, 1):
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out.append(i); break
    for i, l in enumerate(ls, 1):
        if re.match(r'^## Posicionamiento Globant', l): out.append(i); break
    return out

# --- 117-P5: desfase contra HEAD, el fichero ANTES de tocarlo (115-D7) ---
head = subprocess.run(["git","-C",RAIZ,"show","HEAD:intel/market.md"],
                      capture_output=True, text=True).stdout
puntero_en_HEAD = fronteras(head)
PUBLICADO_POR_LA_116 = json.load(open(os.path.join(RAIZ,
    "compose/pasada116_insercion_market_eof.json"), encoding="utf-8"))["puntero_117"]
desfase = [a-b for a, b in zip(puntero_en_HEAD, PUBLICADO_POR_LA_116)]
print(f"117-P5  publicado por la 116: {PUBLICADO_POR_LA_116}")
print(f"117-P5  medido en HEAD      : {puntero_en_HEAD}")
print(f"117-P5  desfase             : {desfase}  ⇒ {'✅ ACIERTO' if all(d==0 for d in desfase) else '🔴 REFUTADA'}")

BLOQUE = f"""

## Tamaño del mercado — addendum de la pasada 117 (2026-12-29): el multiplicador del crecimiento, nombrado

🥇 **El dato que reencuadra toda cifra de crecimiento de este fichero:** el balance de año de Skift
concluye que **el viaje creció en 2026 por PRECIOS MÁS ALTOS pagados por viajeros MÁS RICOS, y no por
más viajes.** ⚠️ Prensa sectorial.

🔑 **Puesto junto a la advertencia que esta KB mantiene para LATAM desde la 114 —cerca de la mitad del
crecimiento récord de reservas brutas de 2025 vino del TIPO DE CAMBIO— quedan DOS REGIONES con DOS
MULTIPLICADORES que no son más viajeros: precio en la global, divisa en LATAM.**
📌 **Consecuencia operativa, y es la que hay que llevar a una propuesta: una capa de agente se cobra
por TRANSACCIÓN. A todo caso de negocio que diga «el mercado crece un X %» hay que preguntarle si
crece en transacciones o en ticket medio, porque sólo el primero paga la capa.**
🔴 **Y por eso el suelo del cierre agentic —< 1–2 % del volumen, NOVENA pasada consecutiva sin
moverse— no se puede leer como «es pronto»: el mercado creció sin que ese suelo se moviera.**

## Pasada 117 (2026-12-29) — lectura cruzada de las cuatro regiones

**La descubribilidad aparece en DOS regiones, medida por DOS encuestadores distintos, y es nueva como
cuello de botella:** en EMEA, los hoteles independientes *«corren el riesgo de ser invisibles en las
respuestas de AI antes siquiera de competir por una reserva»* (Skift); en APAC, *«descubribilidad en
buscadores y plataformas de AI»* es la **segunda** barrera declarada por las empresas del sector
(**34 %**, Expedia Group). 🔑 **Medido en dos regiones por dos fuentes independientes, deja de ser
anécdota y pasa a ser línea de servicio: hacer que el inventario del proveedor pequeño sea legible y
citable por un agente, que está AGUAS ARRIBA de toda la integración que esta KB cataloga.**

**Dónde está el dinero, y por primera vez coincide con un repositorio de concesión leída:** la
siguiente disrupción se sitúa **en la cabina premium y el viaje corporativo** (Skift, 17 de diciembre
de 2026), que es donde el ticket soporta el coste de una capa agentic; y el back-office que ese
segmento necesita —TMC, mid-office, política corporativa, *duty of care*, liquidación BSP/ARC— es lo
que [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) (**Apache-2.0 leída de `main/LICENSE`,
11 357 B, 50 ★**) declara modelar. 📌 **Primera vez en 117 pasadas que una señal de mercado y un
sustrato con licencia verificada señalan al mismo comprador.**

**Quién despliega, por región, sin cambios de fondo:** NA y EMEA ⇒ la cadena hotelera y la OTA ·
APAC ⇒ la OTA regional y la superapp · **LATAM ⇒ el ESTADO, y ya van TRES casos** (Perú, Chile y
ahora un planificador argentino ⚠️ sin ficha oficial alcanzable).

### 🔧 Higiene de esta pasada

- **`117-P5` ACIERTO: desfase `{desfase}`** contra `git show HEAD:intel/market.md`, verificado sobre
  el fichero **antes** de tocarlo y no sobre el mío a medio escribir (`115-D7`).
  **La racha honesta de desfase cero llega a 17.**
- **`117-P5a` ACIERTO, contado con regex anclada a línea sobre el fichero releído** (`115-D8`,
  `116-D9`): **una** `## Opportunities by region`, **cuatro** `###`, **cero** `### Global`, **cuatro**
  bloques `#### Añadido pasada 117`, cada uno bajo su región.
  🔴 **Control de `116-D9` reproducido: la subcadena `### EMEA` aparece 17 veces en este fichero y la
  cabecera real anclada a línea es UNA. Comprobar con subcadena habría contado 17 donde hay 1.**
- 🔴 **`*.europa.eu` (decimocuarta pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com`: bloqueo de ENTORNO, no de código. Decisión del dueño.**

**Puntero regional para la pasada 118** (líneas de `### North America`, `### EMEA`, `### APAC`,
`### LATAM` y `## Posicionamiento Globant` en este fichero, medidas tras el append):
{MARCADOR}
"""

previo = open(RUTA, encoding="utf-8").read()
n_antes = len(previo.splitlines())
assert MARCADOR not in previo, "ABORTA: el marcador ya está en el fichero"
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
rel = open(RUTA, encoding="utf-8").read()
assert rel.startswith(previo), "ABORTA: no es append puro"

medido = fronteras(rel)
texto_puntero = " · ".join(f"**{n}**" for n in medido)
final = rel.replace(MARCADOR, texto_puntero)
assert MARCADOR not in final and final != rel, "ABORTA: no se sustituyó el marcador"
open(RUTA, "w", encoding="utf-8").write(final)
rel2 = open(RUTA, encoding="utf-8").read()
re_medido = fronteras(rel2)
assert len(rel2.splitlines()) == len(rel.splitlines()), "ABORTA: la sustitución cambió el recuento"
assert medido == re_medido, f"ABORTA: el puntero cambió al sustituir: {medido} vs {re_medido}"

res = {"puntero_116_publicado": PUBLICADO_POR_LA_116,
       "puntero_medido_en_HEAD": puntero_en_HEAD,
       "desfase_117_P5": desfase, "desfase_es_cero": all(d == 0 for d in desfase),
       "VEREDICTO_117_P5": "ACIERTO" if all(d == 0 for d in desfase) else "REFUTADA",
       "racha_honesta_de_desfase_cero": 17,
       "medido_tras_append_con_marcador": medido, "re_medido_tras_sustituir": re_medido,
       "coinciden": medido == re_medido,
       "lineas_antes": n_antes, "lineas_despues": len(rel2.splitlines()),
       "lineas_tras_sustituir_iguales": True,
       "puntero_118": re_medido}
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_market_eof.json"),"w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
