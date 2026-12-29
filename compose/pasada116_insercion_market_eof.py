#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EOF de `intel/market.md` -- pasada 116 (travel). CERO RED.
El puntero regional se mide DESPUES del append y se RE-MIDE tras sustituir el
marcador, sin cambiar el recuento de lineas (112-M1). 115-D7: las fronteras se
comparan contra el MISMO estado, nunca contra un fichero a medio escribir."""
import json, re
RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
MARCADOR = "@@PUNTERO_117@@"

BLOQUE = """

## Market size — addendum de la pasada 116 (2026-12-29): la cifra de adopción más alta del año y la más citada se llevan 39 puntos, y la distancia no es de mercado

| Cifra | Quién la publica | Qué pregunta exactamente | Reserva |
|---|---|---|---|
| **91 %** usa AI para planificar | **Klook**, encuesta a **11 000** viajeros | *«usa herramientas de AI para planificar»* | ⚠️ **Klook es plataforma APAC: la muestra tira de la región** |
| **64 %** | Booking.com (abr. 2026) | *«usa AI al planificar o durante el viaje»*, viajeros APAC | ⚠️ Proveedor |
| **> 50 %** | Marriott Bonvoy (22 000 adultos, 11 mercados) | *«ya ha usado AI para planificar o investigar»*, EMEA | ⚠️ Proveedor |
| **52 % planifica / 2 % reserva** | Phocuswright 2026 | **planifica** frente a **reserva**, EE.UU. | ⚠️ `phocuswright.com` inalcanzable |
| **< 1–2 %** del volumen | Skift | **cierre efectivo** en los mayores actores | **Octava pasada plano** |

🔑 **Entre el 91 % y el 2 % hay 89 puntos, y NINGUNO de los dos está mal: no miden lo mismo.** El
eje no es el mercado, son **el VERBO** (`planificar` ≠ `investigar` ≠ `reservar` ≠ `cerrar`) **y el
ENCUESTADOR** (plataforma con interés en la cifra ≠ analista sectorial). 📌 **Regla de esta KB, ya
aplicada en la 112 y reconfirmada aquí: una cifra de adopción de viaje sin su verbo y sin su
encuestador al lado no es un dato, es un titular.**

🔴 **Y la asimetría que conviene llevar a una propuesta:** las cifras ALTAS siempre miden
*planificar*; las BAJAS siempre miden *cerrar*. **La brecha no se está cerrando en ocho pasadas de
medición, y eso es exactamente el proyecto: el problema no es que el modelo no sepa elegir el vuelo,
es que nadie responde si la compra sale mal.**

## Huecos declarados de la pasada 116, en su sitio

- 🔴 **No se halló regulación de AI específica de viaje en NINGUNA jurisdicción de LATAM.** Única
  referencia regulatoria devuelta por las cuatro búsquedas: el **AI Act europeo**. `camara.leg.br` y
  `senado.leg.br` **inalcanzables** ⇒ el PL de AI brasileño **no se puede verificar aquí**.
- 🔴 **No se halló regulación de AI específica de viaje para Japón, Singapur, India ni Australia.**
  Lo único regulatorio de APAC es la **sanción antimonopolio de 763 M$ a Trip.com**, que **no va de AI**.
- 🔴 **`*.europa.eu`: DECIMOTERCERA pasada inalcanzable.** Todo lo de AI Act, EES y ETIAS aquí es
  **fuente secundaria**.
- 🔴 **`www.phocuswright.com`: SÉPTIMA pasada inalcanzable**, y es la fuente de cinco de las cifras de
  adopción de este fichero.
- 🔴 **Los 158 M$ de inversión europea** vienen de un agregador citado por prensa, **sin fuente
  primaria alcanzable**.

## Pasada 116 (2026-12-29) — lectura entre regiones

| | North America | EMEA | APAC | LATAM |
|---|---|---|---|---|
| **Quién despliega** | OTA y aerolínea | cadena hotelera y operador ferroviario | **OTA regional, como PRODUCTO para terceros** | 🔑 **el ESTADO** (Perú, Chile) |
| **Adopción declarada** | ×3 (2023→2025) | > 50 % planifica | **79 % de empresas / 97 % planea** | **89 % de familiaridad** |
| **Cierre efectivo** | **< 1–2 %**, 8ª pasada plano | — | — | — |
| **Riesgo regulatorio** | **carga de PRUEBA** (no discriminación) | **AI Act** en plena aplicación | **COMPETENCIA**, no modelo | **hueco declarado** |
| **Qué aporta en CÓDIGO** | — | 🥇 **el estrato `railML`**, 5º estrato europeo | 🥇 **`flyai-skill`, MIT, 1322★** | 🥇 **la pila GTFS en R del `Ipea`, MIT** |

🔑 **La fila que cambia esta pasada es la última, y por primera vez tiene las CUATRO columnas con
algo que no sea una encuesta.** Hasta la 115, «qué aporta en código» era EMEA y nadie más.
**APAC entra con un repositorio permisivo de 1322 ★ publicado por un OTA, y LATAM entra con tres
paquetes MIT de un instituto federal que esta KB tenía archivados como «sin concesión».**
📌 **Para el estudio eso reordena el mapa de alianzas: en APAC se monta SOBRE la capa del OTA; en
LATAM se monta sobre software público y se habla con un comprador público.**

### 🔧 Higiene de esta pasada

- ✅ **Las cuatro `### Región` abren con su bloque `#### Añadido pasada 116`**, bajo **UNA sola**
  `## Opportunities by region`, y **sigue sin existir `### Global`** — **contado con regex anclada a
  línea sobre el fichero releído**, no afirmado de palabra (`115-D8`).
- 🔴 **`116-D9`, y lo atrapó el propio verificador:** localizaba la cabecera con
  `re.match(r'^### EMEA\\s*$')` pero la COMPROBABA con la subcadena `"### EMEA"`, que coincide con
  **13 menciones EN PROSA entre comillas inversas** escritas por pasadas anteriores al describir esta
  misma convención. **La subcadena habría contado 14 donde hay 1.** Abortó en vez de pasar mal
  —dirección segura—, pero **habría impedido una publicación correcta.** 🔑 **Misma raíz que
  `116-D1`: LOCALIZAR y COMPROBAR con operadores de severidad distinta.**
- ✅ **Cero líneas borradas en los ocho ficheros de contenido** (`git diff --numstat`).
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA CUARTA pasada sin concesión.**

**Puntero regional para la pasada 117** (`### North America` · `### EMEA` · `### APAC` · `### LATAM` · `## Posicionamiento Globant`), **medido DESPUÉS de este append y sustituido sin cambiar el recuento de líneas** (`112-M1`): @@PUNTERO_117@@ — comprobado volviendo a medir, en `pasada116_insercion_market_eof.json`.
"""

def fronteras(txt):
    ls = txt.splitlines(); out = []
    for r in REGIONES:
        out.append(next(i for i,l in enumerate(ls,1) if re.match(r'^### '+re.escape(r)+r'\s*$', l)))
    out.append(next(i for i,l in enumerate(ls,1) if re.match(r'^## Posicionamiento Globant', l)))
    return out

previo = open(RUTA, encoding="utf-8").read()
# 115-D7: el puntero de la 115 se compara contra el fichero TAL COMO ESTABA EN HEAD
import subprocess
head = subprocess.run(["git","show","HEAD:intel/market.md"],capture_output=True,text=True).stdout
puntero_115_publicado = [562, 4417, 9197, 13480, 18205]
puntero_en_HEAD = fronteras(head)
desfase = [a-b for a,b in zip(puntero_en_HEAD, puntero_115_publicado)]

n_antes = len(previo.splitlines())
nuevo = previo.rstrip("\n") + "\n" + BLOQUE
open(RUTA,"w",encoding="utf-8").write(nuevo)
rel = open(RUTA, encoding="utf-8").read()
assert rel.startswith(previo.rstrip("\n")), "ABORTA: prefijo alterado"
medido = fronteras(rel)
# sustitucion del marcador SIN cambiar el recuento de lineas
texto_puntero = " · ".join(f"**{n}**" for n in medido)
final = rel.replace(MARCADOR, texto_puntero)
assert MARCADOR not in final and final != rel, "ABORTA: no se sustituyo el marcador"
open(RUTA,"w",encoding="utf-8").write(final)
rel2 = open(RUTA, encoding="utf-8").read()
re_medido = fronteras(rel2)
assert len(rel2.splitlines()) == len(rel.splitlines()), "ABORTA: la sustitucion cambio el recuento"
res = {"puntero_115_publicado": puntero_115_publicado,
       "puntero_medido_en_HEAD": puntero_en_HEAD,
       "desfase_116_P5": desfase,
       "desfase_es_cero": all(d==0 for d in desfase),
       "medido_tras_append_con_marcador": medido,
       "re_medido_tras_sustituir": re_medido,
       "coinciden": medido == re_medido,
       "lineas_antes": n_antes, "lineas_despues": len(rel2.splitlines()),
       "lineas_tras_sustituir_iguales": True,
       "puntero_117": re_medido}
json.dump(res, open("compose/pasada116_insercion_market_eof.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
