#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion al EOF de la pasada 117 (travel): agents/top.md, repos/foundations.md,
verticals/solutions.md. CERO RED (todas las sondas ya corrieron).
Convencion MEDIDA en este clon: estos tres ficheros APPEND al final. La puerta ABORTA si
borra una sola linea."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BLOQUES = {
"agents/top.md": """

## Agentes nuevos — pasada 117 (2026-12-29): la plataforma del CAMINO DEL DINERO, y el lector del mensaje de CAMBIO

> **Toda fila de abajo:** existencia por `git ls-remote` (**nunca** por `https://github.com/<slug>`,
> que da 403 uniforme en este entorno — `114-D5`), estrellas y `pushed_at` por
> `search/repositories`, **y licencia LEÍDA DEL FICHERO en 52 rutas** (26 nombres × 2 ramas), nunca
> del badge ni del campo `license` de la API (`Patrón 173`, `Patrón 204`). **Cero filas de ejemplo.**
> 🔴 **Y lo autodeclarado se marca como autodeclarado:** esta pasada verificó concesión y existencia,
> **no auditó el alcance funcional de ningún repositorio.**

| Agente / plataforma | Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué es, y qué NO se verificó |
|---|---|---|---|---|---|---|
| 🥇🥇🥇 **OTAIP — Open Travel AI Platform** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** (con concesión de patente) | `main/LICENSE` · **11 357 B** | **50** | **2026-12-29** | **El ciclo completo de reserva aérea y hotelera modelado como agentes tipados: búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC.** 🔑 **Es la capa que esta KB daba por inexistente en abierto en 116 pasadas.** 🔴 **«77 agentes · 27 adaptadores · 3643 tests» son AUTODECLARADOS en su README; esta pasada NO los auditó.** Creado 2026-03-30: **nueve meses de vida en un camino de dinero** |
| **Wander Agent** | [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** | `main/LICENSE` · 1069 B | 11 | 2026-10-04 | Servidor **MCP** de viaje en Python, `pip install wander-agent`: vuelos (incl. *hidden-city* y *split-ticket*), hoteles, visados, meteorología, puntos y millas, **sin claves de API**. 🔴 **`117-D6`: declara «66 herramientas» en GitHub y «75» en su README — el repositorio se contradice y los dos números son suyos** |
| Travel Planner de ejemplo (Context Engineering) | [carlyrichmond/context-engineering-ai-agent](https://github.com/carlyrichmond/context-engineering-ai-agent) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 26 | 2026-10-13 | Planificador de viaje de **ejemplo** sobre el AI SDK de Vercel, enseñando *context engineering*. ⚠️ **Proyecto DEMOSTRATIVO, no de producto** — como `zero-to-mastery/travel-guide` en la 116: sirve de UI y de patrón de contexto, **no de motor** |
| 🔴 `flyai` (otro, no el de Fliggy) | [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **SIN concesión en 52 rutas** | — | — | — | Asistente de viaje sobre Fliggy MCP. 🔴 **NO USABLE.** Y además: **`search/repositories` devuelve HTTP 422 «do not exist» mientras `ls-remote` y `raw` lo dan por VIVO** (`117-D5`). **No confundir con [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) (MIT, 1322 ★), que publicó la 116** |

📌 **Y la lección de `retail` 89 aplicada otra vez en vez de citada:** las consultas globales también
devolvieron agentes de propósito general con licencia verificada (OpenHands, Browser-Use, MetaGPT).
**No son de viaje y NO se escriben en esta tabla.** Padding con concesión verificada sigue siendo padding.

### 🔴 Corrección de filas YA PUBLICADAS por esta KB — `117-P1`, y una la publicó la pasada 116

**El conjunto CERRADO de los 65 slugs que los ocho ficheros declaran sin concesión, re-sondeado en 62
rutas cada uno (4030 rutas, 0 errores de transporte), con el lector corregido de la 116 más los cinco
canales de empaquetado.** **Recuperan 8 ⇒ 12,3 % ⇒ `117-P1` REFUTADA contra su cota `≥ 20 %`.**

| Repo | Esta KB lo tenía escrito como | Concesión REAL, y dónde estaba | Dirección del error |
|---|---|---|---|
| 🥇 [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | *«SIN LICENCIA ⇒ NO IMPORTAR»*, en **4 filas**, una de ellas **de la pasada 116** | ✅ **MIT** en `master/package.json` · 1116 B | **restrictiva: se descartó software usable** |
| [Y-66/Traveler](https://github.com/Y-66/Traveler) | sin concesión | ✅ **MIT** en `master/pyproject.toml` · 1505 B (`{ text = "MIT" }`) | restrictiva |
| [amith-vp/indian-railway-mcp](https://github.com/amith-vp/indian-railway-mcp) | sin concesión | ✅ **MIT** en `main/package.json` · 888 B | restrictiva |
| [llathrop/Dive_Service_Management](https://github.com/llathrop/Dive_Service_Management) | sin concesión | ✅ **MIT** en `master/pyproject.toml` · 1343 B | restrictiva |
| [bgyuds72/haji-umroh](https://github.com/bgyuds72/haji-umroh) | sin concesión | ✅ **MIT** en `main/license.txt` · 1114 B (**grafía en minúscula**) | restrictiva |
| [iUltimateLP/ArduinoIBIS](https://github.com/iUltimateLP/ArduinoIBIS) | sin concesión | ✅ **MIT** en `main/LICENSE` · 1073 B | restrictiva |
| 🔴 [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | sin concesión | 🔴 **GPL-3.0** en `master/LICENSE.md` · 711 B **y** `master/COPYING` · 32 473 B | 🔴 **PERMISIVA: se habría embarcado GPL-3.0 creyéndolo sin licencia** |
| 🔴 [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | sin concesión | 🔴 **CC-BY-3.0** en `master/LICENSE` · 19 467 B | **licencia de CONTENIDO sobre una ESPECIFICACIÓN: no es software permisivo** |

🔑 **Siete de los ocho errores van en dirección RESTRICTIVA y dos (`GIFTs`, `gbfs`) en la contraria:
ninguna regla de «fíate de lo escrito» sirve, igual que ninguna de «fíate de la API» (`Patrón 204`).**
📌 **Y `117-P1b` sale en contra de la historia que la 116 contó: los 8 recuperados son de 8 DUEÑOS
DISTINTOS. No es la convención de empaquetado de un dueño — es dispersa, y por eso es cara de cazar.**

🔴 **Lo que NO recuperó, con su cardinal, porque un hueco declarado es información:** **56 de los 65
no tienen NINGÚN fichero en 62 rutas**, y **CERO** traen fichero de parámetros de plantilla — la
clase que la 116 hizo titular **no aparece ni una vez aquí**. **`DESCRIPTION` recuperó 0 y `pom.xml`
recuperó 0**; los únicos canales que produjeron familia son **`package.json` (3)** y
**`pyproject.toml` (2)**. ⇒ `Patrón 210`.

### 🔴 El estrato NO COMERCIAL, enumerado por primera vez — `117-P2`, CERO RED

**Cota sellada `≤ 3` slugs distintos ⇒ medido 10 ⇒ REFUTADA.** Las **116 menciones** de `PolyForm`
en los ocho ficheros son **11,6 menciones por repositorio**, y la unión con `Elastic License` da
**12 slugs**: `Jxck-S/plane-notify`, `MikkoParkkola/trvl`, `SauloCruz/TipPool`,
`cgarza880615/erp-agencia-viajes`, `cotletdev/omio-api-mcp-server`, `ctoldigital/axuse`,
`jeangnc/us-visa-bot`, `majidkabir/Carbonara`, `majidkabir/Sootcase`, `mater1996/travel-planning`,
`sepehr071/iran-insurance-mcp`, `sepehr071/snapptrip-mcp`.

✅ **`117-P2a`, y es la mitad que importa: los 12 están escritos CORRECTAMENTE como no comerciales.
CERO escritos como permisivos. CERO como ausencia.** 🔑 **La nominación 6 de la 116 preguntaba
cuántos estaban mal archivados y la respuesta medida es NINGUNO: el riesgo de `116-D6` era un defecto
de MI LECTOR, no una deuda del corpus. CERRADA.**
🔴 **`117-D4`, mío:** `Jxck-S/plane-notify` (2554 ★, el segundo más estrellado del tema `adsb`) no
lleva una familia conocida sino una **licencia A MEDIDA** — *«Plane Notify Source-Available License
1.0»*, 12 453 B, **adaptada de PolyForm Shield 1.0.0 y Elastic License 2.0**.
**Ninguna lista cerrada de familias puede nombrar una licencia que su autor escribió**, y mi lista no
conocía siquiera el término `Source-Available`.
""",

"repos/foundations.md": """

## Camino del dinero y mensajería de cambio — pasada 117 (2026-12-29)

> Dos estratos que esta KB tenía declarados como huecos estructurales y que esta pasada cierra **con
> la concesión leída del fichero**, uno con reserva de madurez y el otro con reserva del propio autor.

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué hace | ¿Base para AI? |
|---|---|---|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** | `main/LICENSE` · 11 357 B | 50 | 2026-12-29 | **Orquestación de agentes de dominio para el ciclo completo de reserva**: búsqueda → tarificación → reserva → emisión → cambio/reembolso → **liquidación BSP/ARC**. 27 adaptadores de distribución | **Sí, y es la base que faltaba** — con patente. 🔴 **Alcance AUTODECLARADO; 9 meses de vida** |
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-11 | Lector Go de **mensajes Type B de IATA**: envelope, **`SSM` (cap. 4 de SSIM)**, `MVT`. Gramáticas en ficheros HCL ⇒ añadir un tipo de mensaje es añadir un fichero | **Sí para la gramática**; 🔴 **prueba de concepto declarada, datos sintéticos, NO para producción** |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | El mismo alcance en Elixir | ídem |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** | `main/LICENSE` · 1069 B | 11 | 2026-10-04 | Servidor MCP con herramientas de vuelo, hotel, visado, meteorología y puntos, **sin claves de API** | Sí — capa de herramientas lista para enchufar a cualquier agente |

### 🔧 Higiene del barrido de concesiones, medida esta pasada (`117-D2`)

**El barrido de 52 rutas (26 nombres × 2 ramas) DUPLICA el 28,6 % de sus hallazgos de fichero.** En
4 de los 8 slugs recuperados por `117-P1`, el mismo nombre resuelve bajo `main` **y** bajo `master`
con **bytes idénticos**. **Control corrido: una rama inexistente devuelve `404`** (`rama-que-no-existe-117`,
`zzz`), luego `raw` **no** resuelve a la rama por defecto — **las dos ramas existen y apuntan al mismo
commit**.
🔑 **No afecta al recuento de SLUGS, que se deduplica por nombre (`115-D3`), pero sí a todo recuento
de FICHEROS HALLADOS, y esta KB publica recuentos de ficheros hallados** (p. ej. *«33×404 en 17
grafías × 2 ramas»*). 📌 **La corrección es barata: deduplicar por NOMBRE DE FICHERO + bytes antes de
contar, no por ruta.**

### 🔴 `search/repositories` dice «no existe» de repositorios que existen (`117-D5`, `Patrón 211`)

| Slug | `search/repositories` | `ls-remote` | `raw` | Concesión en 52 rutas |
|---|---|---|---|---|
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | 🔴 **ninguna ⇒ no incorporable** |
| [danatoku/travelcrm-suite](https://github.com/danatoku/travelcrm-suite) | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | 🔴 **ninguna ⇒ no incorporable** |
| `pydevcasts/travelai` | 🔴 **422** | 🔴 **falla** | — | **no existe** |

**Control del operador, corrido ANTES del juicio:** slug fabricado ⇒ `ls-remote` falla; slug conocido
⇒ pasa. 🔑 **El mismo código 422 cubre «existe pero no está indexado» y «no existe»; `ls-remote` los
separa y `search/repositories` no.**
""",

"verticals/solutions.md": """

## Plataformas verticales — pasada 117 (2026-12-29): el hueco del BACK-OFFICE deja de ser un hueco

> **Las cuatro consultas REGIONALES volvieron a devolver 0 repositorios nuevos verificados:
> DECIMOSÉPTIMA pasada consecutiva** (`117-P3`, declarada NO PUNTUABLE en el sello por margen cero
> sobre una tasa base de 16 de 16). **Se midió igual, porque un hueco declarado es información y el
> silencio se parece demasiado a la cobertura.** Lo que sigue viene de la mitad **GLOBAL** del canal,
> que por segunda pasada consecutiva **no** está agotada.

| Plataforma | Repo | Licencia (**verificada en fichero**) | ★ | Stack | Caso de uso |
|---|---|---|---|---|---|
| 🥇🥇🥇 **OTAIP** | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · `main/LICENSE` · 11 357 B | **50** | TypeScript estricto, monorepo de paquetes (`@otaip/core`, `@otaip/agents-booking`, `@otaip/connect`) | **Construir una OTA, un back-office de TMC o un mid-office**: búsqueda y reserva multi-proveedor con *fallback* de canal, cumplimiento de política corporativa, *duty of care*, y **liquidación BSP/ARC**. 🔑 **Es a la distribución de viaje lo que Odoo es al ERP: el sistema que ya modela el proceso, listo para ponerle una capa agentic encima.** 🔴 **Pero con NUEVE MESES de vida y alcance autodeclarado — se evalúa, no se adopta a ciegas** |

🔴 **Lo que esta pasada NO encontró, y se declara para que no parezca cobertura:** la consulta
`open source platform travel ERP CRM MIT Apache` devolvió sobre todo **producto comercial que se
describe a sí mismo como open source** (PHPTRAVELS), **directorios sin licencia publicada** (Travilo,
Rezgo) y **GPL-2.0** (Icaro, CRM/contabilidad en PHP). 📌 **El patrón se repite por quinta pasada: en
el vertical de viaje, «open source» en la portada de un proveedor significa con frecuencia «código
visible», no «concesión».** **Verificar siempre el fichero antes de la portada.**

🔴 **Y una candidata que no se puede recomendar:**
[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) —CRM de viaje, **VIVO** por
`ls-remote` y `raw` pese al **HTTP 422** de `search/repositories`— **no concede nada en 52 rutas.**
**Se publica la fila con su ausencia al lado para que nadie la vuelva a buscar.**
""",
}

res = {}
for ruta, bloque in BLOQUES.items():
    p = os.path.join(RAIZ, ruta)
    previo = open(p, encoding="utf-8").read()
    assert bloque not in previo, f"ABORTA: {ruta} ya tiene el bloque"
    open(p, "a", encoding="utf-8").write(bloque)
    rel = open(p, encoding="utf-8").read()
    assert rel.startswith(previo), f"ABORTA: {ruta} NO es un append puro"
    assert rel.count(bloque) == 1
    res[ruta] = {"lineas_antes": len(previo.splitlines()),
                 "lineas_despues": len(rel.splitlines()),
                 "append_puro_el_contenido_previo_es_PREFIJO": True,
                 "bytes_antes": len(previo.encode()), "bytes_despues": len(rel.encode())}
    print(f"✅ {ruta}: {res[ruta]['lineas_antes']} → {res[ruta]['lineas_despues']} líneas "
          f"(append puro verificado: el contenido previo es prefijo exacto)")
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_eof.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
