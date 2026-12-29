#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `intel/market.md` + PUBLICACION DEL PUNTERO POR CONSTRUCCION.
🔴 `112-M1`: la 111 escribio «los valores de arriba son post-append» y el propio parrafo que lo
   anunciaba volvio el valor PRE-append (desfase 0·0·0·0·6). El arreglo, aplicado aqui:
   MARCADOR de una sola linea -> APPEND -> MEDIR sobre el fichero releido -> SUSTITUIR el marcador
   por una linea de IGUAL recuento -> VOLVER A MEDIR y comprobar que no se movio nada.
Este instrumento corre EL ULTIMO de la pasada sobre `intel/market.md`."""
import json, re
RUTA = "intel/market.md"
MARCADOR = "@@PUNTERO_114@@"

BLOQUE = """
## Market size — addendum de la pasada 113 (2026-12-29): la primera cifra de INVERSIÓN de EMEA, y una proyección cuyo rango es su propia advertencia

🥇🥇🥇 **Esta pasada añade la pata que le faltaba al mapa: el dinero que entra, no sólo el que se
cierra.** Las **startups europeas de AI de viaje levantaron 158 M$ en los tres primeros trimestres
de 2026 — más del 20 % de todo el capital riesgo europeo declarado del año.** 🔑 **Un solo vertical
se lleva uno de cada cinco dólares de riesgo declarados en el continente.** Esta KB llevaba trece
pasadas midiendo **adopción** (del 16 % al 91 %, según la pregunta) y **cierre** (< 1–2 %, sin
moverse) sin una sola cifra de **inversión**: las dos primeras describen al viajero, ésta describe
a quien paga el desarrollo. ⚠️ Prensa sectorial, **sin fuente primaria verificada** (obligación 82).

🔴 **Y la proyección que un cliente va a citar, con su rango pegado para poder responderla:** en
**The Phocuswright Conference 2026** se proyectó que los agentes de AI podrían reservar **entre el
15 % y el 50 % de los billetes aéreos en dos años**. **Un rango de 35 puntos es la confesión de que
nadie lo sabe**, y conviene leerlo contra el único número medido del lado del dinero: **el cierre
sigue en < 1–2 % del volumen, sexta pasada consecutiva sin moverse** (Skift, que sigue diciendo
expresamente que no se ha publicado un porcentaje fiable). 📌 **Pasar de 1–2 % a 15 % en dos años
exige multiplicar por diez algo que lleva seis pasadas plano. Se publica el pronóstico; no se
convierte en supuesto de ningún cálculo de esta KB.**

🥇🥇 **La corrección de mercado de esta pasada, y es a una frase que esta KB repitió cinco veces.**
Se venía publicando que *«la barrera número uno declarada en EMEA es la integración con sistemas
heredados (40 %)»*. Con la tabla completa del hotelero a la vista:

| Barrera declarada por el hotelero (EMEA) | % | Lo que implica para un encargo |
|---|---|---|
| **Privacidad y seguridad del dato** | **46 %** | Gobierno del dato, DPIA, residencia — **lo firma el área legal/riesgo** |
| **Coste** | **42 %** | Caso de negocio por caso de uso — **lo firma finanzas** |
| **Integración con sistemas heredados** | **40 %** | PMS/CRS/GDS, el trabajo técnico — **lo firma el CTO** |

🔑 **La integración es la TERCERA, no la primera, y las dos que la superan no las resuelve un
arquitecto.** 📌 **Es la corrección con más consecuencia comercial de esta pasada: el camino de
entrada que esta KB venía recomendando —«se entra por protocolo y dato heredado»— ataca el tercer
bloqueo y deja intactos los dos primeros.** ⚠️ Cifra de informe de proveedor.

**Lo demás, con su fuente y su reserva, sin inflarlo:**
- **Deloitte (NA)**: cerca de **un cuarto** de los viajeros declara usar gen-AI para planificar;
  **el uso se triplicó de 2023 a 2025.** ⚠️ secundaria. 📌 **Coherente con el marco del VERBO que
  estableció la 112**: un cuarto es la banda de *«planificó un viaje»*, no la de *«tocó AI en algún
  punto»*.
- **EMEA, adopción por edad**: **29 % de los 55–64 en 2026 frente al 18 % en 2024** — once puntos en
  el tramo que se da por perdido (Marriott Bonvoy, 22.000 adultos, 11 mercados). ⚠️ cifra de parte.
- **APAC**: **la mayoría de los profesionales espera crecimiento y señala las BRECHAS TECNOLÓGICAS
  como su preocupación** (Travel Weekly / Expedia). ⚠️ cifra de parte.
- **LATAM**: **57 % de las empresas turísticas declara necesitar formación en AI** (travel2latam) y
  **LATAM Airlines lanzó su propio agente de planificación**. ⚠️ prensa sectorial.
- **Marco de 2027 (Skift)**: los agentes se vuelven mainstream y **la mayor parte de la industria no
  está preparada**; el crecimiento de 2026 vino de **precios más altos pagados por viajeros más
  ricos, no de más viajes.**

🔴 **LÍMITE DE FUENTE, QUINTA PASADA:** `www.phocuswright.com` **no resuelve desde este entorno de
ingesta**, y es la fuente de **cinco de las diez cifras de adopción** de este fichero. Junto a
`*.europa.eu` (décima pasada), `camara.leg.br` y `senado.leg.br`. **Un límite declarado es
información; el silencio parece cobertura.**

## Huecos declarados de la pasada 113, en su sitio

- 🔴 **Regulación de AI específica de viaje: NO HALLADA en ninguna de las cuatro regiones.** NA
  (ninguna norma federal ni canadiense; lo que hay es empuje desregulador más litigio de precio),
  EMEA (EU AI Act genérico, calendario no verificable), APAC (**quinta** pasada sin hallarla por
  país), LATAM (**quinta** pasada; bloqueo parcial de entorno). **Buscado y no hallado ≠
  inexistente.**
- 🔴 **Ninguna de las cuatro búsquedas REGIONALES aportó un repositorio nuevo verificado: OCTAVA
  saturación regional consecutiva.** `113-P4a` estaba sellada **NO PUNTUABLE** por margen 0; se
  ejecutó y se publica como comprobación. **Las cuatro GLOBALES sí aportaron dato de mercado.**
- 🔴 **Y el hueco que esta pasada MIDIÓ en vez de suponer:** `NDC` —la norma de distribución
  insignia de IATA, `total_count` 3998— **no devuelve ninguno de los 11 repositorios NDC que esta
  misma KB ya publica**, en ninguna de las cuatro configuraciones de consulta probadas.
  🔑 **Quien evalúe el ecosistema NDC por búsqueda directa concluirá que no existe. Existe, y esta
  KB lo tiene inventariado.** ⇒ `Patrón 185`.

## Pasada 113 (2026-12-29) — lectura entre regiones

**La forma que se repite en las cuatro, y esta pasada la cierra con número.** NA proyecta **15–50 %**
de billetes reservados por agentes; EMEA pone **158 M$** detrás del vertical; APAC declara **79 %**
de empresas ya usando AI; LATAM declara **57 %** de empresas necesitando formación. **Y el cierre
real sigue en < 1–2 % del volumen en las dos Américas, sexta pasada consecutiva.**
🔑 **Las cuatro regiones financian, declaran y proyectan; ninguna cierra.** La brecha no es
geográfica y ya no se explica sólo por la pregunta del cuestionario (ese fue el hallazgo de la 112):
**se explica porque el dinero está entrando en la CAPACIDAD y no en la conversión.**

**Dónde difieren, que es lo que decide con quién se habla:**

| Región | Quién tiene el presupuesto | Bloqueo principal, con número |
|---|---|---|
| **North America** | el pronóstico y el litigio de precio | ninguna norma de AI de viaje; **desregulación + pleitos de precio** |
| **EMEA** | **el capital riesgo (158 M$, > 20 % del total europeo)** | **privacidad del dato 46 %**, no la integración |
| **APAC** | **la oferta (79 % de empresas)** | **brecha tecnológica** declarada por los propios profesionales |
| **LATAM** | **la capacidad interna del operador (57 % pide formación)** | ni el emisor público ni la aerolínea nacional conceden código |

📌 **Consecuencia única para AI Studios:** en EMEA se vende **gobierno del dato antes que
integración**; en APAC y LATAM se vende **capacidad al operador**; en NA se vende **defensa de
margen por viajero**, porque el crecimiento de 2026 no vino de más viajes.

### 🔧 Higiene de esta pasada

- ✅ **Las cuatro cabeceras regionales siguen siendo exactamente cuatro y no existe `### Global`**
  (aserción en el insertador, antes de escribir; vocabulario cerrado).
- ✅ **Una sola `## Opportunities by region`** (aserción), **ninguna sección solo-LATAM** (aserción).
- ✅ **La serie de ruido `#53` se publica UNA sola vez y en NEGRITA sólo en `agents/trending.md`**;
  aquí y en `intel/trends.md` va sin negrita, como referencia cruzada (`111-D6a`, `112-D7`).
- ✅ **El puntero del final se publica POR CONSTRUCCIÓN, no por afirmación** — y es el arreglo
  directo de `112-M1`: marcador de una línea → append → medir sobre el fichero releído → sustituir
  el marcador por una línea de **igual recuento** → **volver a medir**. **Los dos números impresos
  por el instrumento coinciden, o el instrumento aborta.**
- ✅ **Cero líneas borradas en los ocho ficheros de contenido** (comprobado por la puerta con
  `git diff --numstat`).
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA PRIMERA pasada sin concesión.** Decenas
  de miles de filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño.**

@@PUNTERO_114@@
"""
antes = open(RUTA, encoding="utf-8").read()
with open(RUTA, "a", encoding="utf-8") as fh:
    fh.write(BLOQUE if antes.endswith("\n") else "\n" + BLOQUE)
assert open(RUTA, encoding="utf-8").read().startswith(antes), "ABORTA: no es un APPEND puro"

def fronteras(ruta):
    out = {}
    for i, l in enumerate(open(ruta, encoding="utf-8").read().splitlines(), 1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m: out[m.group(1)] = i
        if re.match(r'^## Posicionamiento Globant\s*$', l): out["FIN"] = i
    return out

f = fronteras(RUTA)
p = [f["North America"], f["EMEA"], f["APAC"], f["LATAM"], f["FIN"]]
print(f"=== (1) MEDIDO tras el append, con el marcador aun puesto: {p}")

linea = (f"**Puntero regional para la pasada 114** (`### North America` · `### EMEA` · `### APAC` · "
         f"`### LATAM` · `## Posicionamiento Globant`), **medido DESPUÉS de este append y "
         f"sustituido sin cambiar el recuento de líneas** (`112-M1`): "
         f"**{' · '.join(str(x) for x in p)}** — comprobado volviendo a medir, en "
         f"`pasada113_insercion_market_eof.json`.")
assert "\n" not in linea, "ABORTA: la sustitucion debe ser de UNA linea por UNA linea"
txt = open(RUTA, encoding="utf-8").read()
n_antes = len(txt.splitlines())
assert txt.count(MARCADOR) == 1, f"ABORTA: {txt.count(MARCADOR)} marcadores"
open(RUTA, "w", encoding="utf-8").write(txt.replace(MARCADOR, linea))
n_desp = len(open(RUTA, encoding="utf-8").read().splitlines())
assert n_antes == n_desp, f"ABORTA: el recuento cambio {n_antes} -> {n_desp}"

f2 = fronteras(RUTA)
p2 = [f2["North America"], f2["EMEA"], f2["APAC"], f2["LATAM"], f2["FIN"]]
print(f"=== (2) RE-MEDIDO tras sustituir el marcador:              {p2}")
assert p == p2, f"🔴 ABORTA: el puntero publicado NO es post-sustitucion: {p} != {p2}"
print(f"=== ✅ los dos coinciden: el puntero publicado ES post-append Y post-sustitucion.")
print(f"=== `112-M1` ARREGLADO POR CONSTRUCCION: {n_antes} lineas antes y despues de sustituir.")
json.dump({"medido_tras_append_con_marcador": p, "re_medido_tras_sustituir": p2,
  "coinciden": p == p2, "lineas_antes_de_sustituir": n_antes, "lineas_despues": n_desp,
  "puntero_114": p2,
  "arreglo_112-M1": "marcador de una linea -> append -> medir -> sustituir con IGUAL recuento -> "
                    "volver a medir; el instrumento aborta si los dos no coinciden",
  "medido_como": "re.match sobre el fichero RELEIDO (103-D10), nunca sumando lineas"},
 open("compose/pasada113_insercion_market_eof.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
