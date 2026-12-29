#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND fechado en los dos `trending.md` -- pasada 107. APPEND-ONLY: la historia queda debajo.
🔴 Obligacion 113: anclaje con CONTEO de coincidencias, aborta si no es 1.
"""
import io, sys, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def prepend(f, ancla, bloque):
    t = io.open(f, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  {f}: ancla -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA obligacion 113: {n} coincidencias en {f}")
    io.open(f, "w", encoding="utf-8").write(t.replace(ancla, ancla + bloque, 1))
    print(f"  ✅ PREPEND {f} (+{bloque.count(chr(10))} lineas)")

A_AG = "> (hasta hoy los dos archivos eran copias idénticas; desde este ciclo son distintos).\n\n\n"
prepend("agents/trending.md", A_AG, """
## 2026-12-29 — pasada 107: 🥇🥇🥇 **las OCHO consultas obligadas devolvieron CERO repositorios nuevos, y UNA aguja rotada devolvió OCHO que esta KB no había visto**

> **Serie de ruido #47** (`compose/pasada107_serie_ruido.py`), **obligación 124**:
> `compose/pasada106_ruido_resultado.json` campo `serie` = **46** ⇒ **#47**. **No del campo `travel: 23`**
> (**24 ids por debajo**; séptima pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** ⚠️ **Y eso no lo valida: `#47` ES prefijo de `#470`–`#479`, así que un
> positivo crudo habría sido esperable y probablemente falso.** Slugs ya en la KB: **1.788**.

### 🔴 El cero de los agentes, dicho con los cinco nombres para que sea auditable

`107-P5b` subió el bar de la 105 y la 106 —de `≥ 1` a **`≥ 2` repositorios nuevos, de dominio, con la licencia
leída del FICHERO**— precisamente porque `≥ 1` ya se había cumplido dos pasadas seguidas. **Midió 0.**
**Los cinco candidatos que la prensa global devolvió (`flyai-skill` 1.322★, `Yuntu` 54★, `trip-optimizer` 36★,
`ai_travel_agent` 7★, y `pydevcasts/travelai` que da HTTP 422) estaban YA PUBLICADOS aquí, los cuatro vivos.**

🔑 **La saturación regional lleva ocho pasadas. Ésta es la primera en que el canal GLOBAL también da cero.
Las ocho consultas obligadas, juntas, han dejado de producir inventario a esta formulación.**
🔴 **Y la prueba de que eso NO es agotamiento del dominio está en la misma ejecución, a minutos de distancia:**

| Canal | Repos de dominio devueltos | **Nuevos para la KB** |
|---|---|---|
| **Las 8 consultas obligadas** (4 globales + 4 regionales) | 4 | **0** |
| **Las agujas de la serie de ruido** (`TransXChange`, `IATA NDC`) | 36 | **34** |

**`TransXChange`: 28 resultados, 8 de dominio, CERO en la KB.** Esta KB agotó `GTFS`, `NeTEx` y `GBFS` en
pasadas anteriores y **nunca preguntó por la norma británica**. **`IATA NDC`: 32 resultados, 28 de dominio,
sólo 2 en la KB** — y esta KB **documenta el plano NDC desde la pasada 50 sin haber barrido nunca su
inventario**. 📌 **Un plano documentado no es un plano inventariado, y 24 pasadas no notaron la diferencia.**

### 🔴 Y tres defectos míos de lectura de licencias, los tres en la misma dirección

`107-D5`: mi lector resolvía la familia **por nombre sin atar la versión**, y **un texto que NOMBRA a otra
familia lo derrota**: la MPL-2.0 (que cita la GNU GPL) salió `GPL-3.0`; una GPL-2.0 salió `GPL-3.0`; y una
**GPL-3.0 salió `AGPL-3.0` porque el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public
License»**. 🔑 **Las tres veces el campo `license` de la API —que esta KB trata como aserción de tercero—
ACERTÓ, y el instrumento propio falló.**
`107-D6`: y el **arreglo fue peor que lo arreglado en un modo nuevo** — el re-lector quitó la comprobación de
`%{http_code}` y **leyó «404: Not Found», 14 bytes, como si fuera un fichero de concesión**. Familia de
`106-D1` y de `89-D8` de `retail`. ⇒ lector v3 con versión atada, `http_code` obligatorio y contraste de huella.
""")

A_RP = "> ciclo tienen contenido distinto.\n\n\n"
prepend("repos/trending.md", A_RP, """
## 2026-12-29 — pasada 107: **dos estratos de norma de transporte que veinticuatro pasadas no inventariaron, y la plataforma más real entró marcada como FUERA DE DOMINIO**

### 🥇🥇🥇 `TransXChange` — 8 repositorios de dominio, **cero** en la KB

La aguja rotada de esta pasada devolvió **28 resultados, 8 de dominio y NINGUNO ya publicado aquí**. Todos
verificados con el lector v3 (versión atada, `http_code` 200, contraste de huella):

| Repo | Licencia **de los bytes** | Bytes · sha | ★ |
|---|---|---|---|
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | **GPL-3.0** | 35.147 B · `8ceb4b9ee5ad` ✅huella | 61 |
| [`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) | **MIT** | 1.074 B · `29293eef6f7b` | 13 |
| [`Transporter-Project/transxchange-to-gtfs`](https://github.com/Transporter-Project/transxchange-to-gtfs) | **MIT** | 1.104 B · `ac19b70870ad` | 3 |
| [`aclong/docker_for_transx_to_gtfs_conversion`](https://github.com/aclong/docker_for_transx_to_gtfs_conversion) | **MIT** | 1.067 B · `5fe02029671d` | 0 |
| [`schurch/ferry-timetable-parser`](https://github.com/schurch/ferry-timetable-parser) | **BSD-3-Clause** ⚠️ titular sin rellenar | 1.528 B · `b316b52e2f6b` | 1 |
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** | 16.725 B · `1f256ecad192` | 149 |
| [`planarnetwork/transxchange2gtfs`](https://github.com/planarnetwork/transxchange2gtfs) | 🔴 **NINGUNA** (13 grafías × 2 ramas) | — | 30 |
| [`danbillingsley/TransXChange2GTFS`](https://github.com/danbillingsley/TransXChange2GTFS) | 🔴 **NINGUNA** | — | 21 |

🔴 **El hallazgo de método, y pesa más que la tabla:** `bustimes/bustimes.org` —**149★, plataforma nacional de
transporte público EN OPERACIÓN**— **lo rechazó el filtro de dominio de esta KB**, porque su descripción
(*«Every bus stop, route and timetable, using (Geo)Django and things»*) **no contiene ni una palabra del
vocabulario del vertical**. 🔑 **`Patrón 154` predijo exactamente esto y aquí se cumple sobre el mejor
candidato del barrido: la capa base no se nombra con las palabras del vertical.**

### 🥇🥇 `IATA NDC` — 28 de dominio, sólo 2 en la KB, sobre un plano que esta KB documenta desde la pasada 50

| Repo | Licencia **de los bytes** | Bytes · sha | ★ |
|---|---|---|---|
| [`airtechzone/ndc-xml-172`](https://github.com/airtechzone/ndc-xml-172) | **MIT** | 1.109 B · `9233b48ab55f` | 13 |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | **GPL-2.0** | 18.047 B · `c03cea027b4b` | 7 |
| [`airtechzone/ndc-json-172`](https://github.com/airtechzone/ndc-json-172) | **MIT** (**sha idéntico al xml-172**) | 1.109 B · `9233b48ab55f` | 6 |
| [`jinahya/iata-ndc-bind-2133-javax`](https://github.com/jinahya/iata-ndc-bind-2133-javax) | **Apache-2.0** | 11.357 B · `c71d239df917` ✅huella | 4 |
| [`chrisstina/ndc-json2xml`](https://github.com/chrisstina/ndc-json2xml) | **MIT** | 1.062 B · `6e2e6b7375fb` | 4 |
| [`damadov/iata-ndc-java-api`](https://github.com/damadov/iata-ndc-java-api) | 🔴 **NINGUNA** — y la API **afirma `GPL-3.0`** | — | 5 |
| [`fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator`](https://github.com/fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator) | 🔴 **NINGUNA** | — | 7 |
| [`mbarrera00/RosettaAir`](https://github.com/mbarrera00/RosettaAir) | 🔴 **NINGUNA** | — | 3 |

📌 **Lo utilizable para un estudio: `ndc-xml-172` + `ndc-json-172` son los *fixtures* oficiales de mensajes NDC
v17.2 bajo MIT.** **Un integrador NDC deja de ser inauditable en cuanto tiene mensajes de muestra
licenciados** — y esta KB llevaba 57 pasadas nombrando el plano NDC sin tenerlos.

### 🔴 Una corrección real en una fila ya publicada

[`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav) se publicaba como *«AGPL-3.0 + datos CC-BY-SA-4.0»*.
**Su `main/LICENSE-DATA` existe y es la ODC Open Database License (ODbL), 25.278 B, `607680718977`: 0
menciones de Creative Commons, 8 de ODbL.** La KB sabía que el dato viene de OpenStreetMap y **escribió la
licencia que suele acompañar a ese origen en vez de la que el repositorio declara.** ⇒ corregida y tachada.
""")
