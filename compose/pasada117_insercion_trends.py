#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""intel/trends.md -- pasada 117 (travel). APPEND al EOF con la convencion MEDIDA:
`## Added YYYY-MM-DD (pasada NN) -- titular`, subsecciones `### n.` numeradas, y al final
`### NOMINACIONES PARA LA PASADA NN+1`. CERO RED."""
import json, re, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "intel/trends.md")

BLOQUE = """

## Added 2026-12-29 (pasada 117) — existe en Apache-2.0 la capa de reserva y liquidación que esta KB daba por inexistente, el `SSM` que la 116 declaró no implementado está implementado en otra CLASE de artefacto, y el crecimiento de 2026 era de precio y no de viajeros

### 1. 🥇🥇🥇 **La capa del CAMINO DEL DINERO existe, es Apache-2.0, y lleva nueve meses publicándose** — 2026-12-29, pasada 117

[`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) — *Open Travel AI Platform*,
**Apache-2.0 leída de `main/LICENSE` (11 357 B), 50 ★, push del 2026-12-29, TypeScript** — declara
modelar *«búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC»* como
**agentes tipados con contrato de pipeline**, con **77 agentes y 27 adaptadores de distribución**.
🔑 **La tesis central de esta KB —«el agente planifica; el humano todavía paga»— se apoyaba en que la
capa de RESERVA Y LIQUIDACIÓN no existía en abierto. Existe, y con concesión de patente.**
🔴 **Lo verificado y lo no verificado, separado: existencia (`ls-remote`), metadatos
(`search/repositories`) y concesión (fichero leído) SÍ; los 77 agentes, los 27 adaptadores y los
«3643 tests» son AUTODECLARACIÓN de su README y esta pasada no auditó ninguno.** 📌 **Nueve meses de
vida en un camino de dinero no es un camino de dinero probado — y el propio repositorio lo admite
publicando criterios de aptitud en vez de declararse apto.**

### 2. 🥇🥇 **El capítulo 4/5 de SSIM está implementado, y la búsqueda fallaba por CLASE DE ARTEFACTO, no por nombre** — 2026-12-29, pasada 117

`117-P4` selló *«con cinco agujas se halla ≥ 1 repositorio que lea o escriba `SSM`/`ASM` bajo
cualquier licencia»* contra una tasa base de **0** (la 116 midió 0 de 5 parsers; la 115, 0 conversores
en 26 candidatos). ⇒ ✅ **ACIERTO: dos repositorios, MIT los dos, del mismo autor** —
`felixsastre/typeb-reader` (Go, `main/LICENSE` 1069 B) y `felixsastre/typeb-reader-ex` (Elixir).
🔑 **Y el hallazgo que no estaba en la cota: `SSM` no vive en un parser de SSIM, vive en un LECTOR DE
MENSAJES TYPE B DE TELETIPO. La foto del horario es un FICHERO que se carga; el cambio es un MENSAJE
que se recibe, y viajan por canales distintos.** `Patrón 208` sigue siendo cierto y resulta
irrelevante. ⇒ `Patrón 212`.
🔴 **Reserva del propio autor, literal:** *«prueba de concepto… no preparada para producción… no usar
con reservas, tarifas o tráfico reales»*, validada **sólo con mensajes inventados**, 0 ★.
📌 **El hueco no se cierra: se ABARATA. La gramática ya está escrita y es MIT; el entregable pasa de
«implementar SSM» a «endurecer y certificar».**

### 3. 🔴 **`117-P1` REFUTADA (8 de 65 = 12,3 %): el sesgo del lector era de una MUESTRA, no del CORPUS** — 2026-12-29, pasada 117

La nominación 1 de la 116 pedía re-clasificar con el lector corregido y **sellar por encima de los
17,6 puntos**; se selló en **≥ 20 %** y salió **12,3 %**. Conjunto **CERRADO** (no muestreado,
nominación 2 de la 116 cumplida en el sello): los **65 slugs** que una fila de tabla de los ocho
ficheros declara sin concesión, **62 rutas cada uno, 4030 rutas, 0 errores de transporte**.
🔑 **La lectura es la contraria de la que invitaba el 52,9 % de la 116: sobre los `NOASSERTION` el
arreglo valía 17,6 puntos; sobre las ausencias declaradas vale 12,3 %, y 56 de los 65 no tienen
NINGÚN fichero en 62 rutas. Las ausencias de esta KB son, en su gran mayoría, ausencias de verdad.**
🔴 **Y el titular de la 116 no se reproduce: CERO ficheros de parámetros de plantilla en los 65, y el
canal `DESCRIPTION` recuperó CERO.** Los dos únicos canales que produjeron familia son
`package.json` (3) y `pyproject.toml` (2); `pom.xml`, cero. ⇒ `Patrón 210`.
📌 **Lo que sí cuesta un entregable, y son ocho filas con nombre:** siete errores en dirección
**restrictiva** —entre ellos `michaelpersonal/trip-optimizer`, escrito en **cuatro filas** como
*«SIN LICENCIA ⇒ NO IMPORTAR»*, **una de ellas publicada por la 116**, y que declara **MIT en
`master/package.json`**— y dos en la contraria: `mgoberfield/GIFTs` es **GPL-3.0** y
`MobilityData/gbfs` es **CC-BY-3.0** sobre una especificación, las dos archivadas como «sin
concesión». 🔴 **Ninguna regla de «fíate de lo escrito» sirve, igual que ninguna de «fíate de la
API».** **`117-P1b`: los 8 son de 8 DUEÑOS DISTINTOS — no es la convención de un dueño, es dispersa,
y por eso es cara.**

### 4. 🥇 **El cuello de botella nuevo del vertical no es la licencia ni la integración: es la DESCUBRIBILIDAD** — 2026-12-29, pasada 117

Medido en **dos regiones por dos encuestadores independientes**: en EMEA, los hoteles independientes
*«corren el riesgo de ser invisibles en las respuestas de AI antes siquiera de competir por una
reserva»* (Skift); en APAC, *«descubribilidad en buscadores y plataformas de AI»* es la **segunda**
barrera declarada por las empresas del sector (**34 %**, Expedia Group), por delante de la falta de
contenido localizado (33 %) y sólo detrás de los sistemas heredados (35 %).
🔑 **Durante catorce pasadas esta KB midió el vertical por su CÓDIGO y por su LICENCIA. Este cuello de
botella está AGUAS ARRIBA de ambos: no hay integración que arregle no ser citable.**
📌 **Abre una línea de servicio que no estaba en el catálogo: hacer el inventario del proveedor
pequeño legible y citable por un agente** — *feeds* estructurados, disponibilidad y descripciones que
un modelo pueda citar. ⚠️ Prensa sectorial y encuesta de proveedor; las dos marcadas.

### 5. 🥇 **El crecimiento de 2026 era de PRECIO, no de viajeros — y eso descalifica un tipo entero de caso de negocio** — 2026-12-29, pasada 117

El balance de año de Skift concluye que **el viaje creció en 2026 por precios más altos pagados por
viajeros más ricos, no por más viajes**. ⚠️ Prensa sectorial.
🔑 **Junto a la advertencia que esta KB mantiene para LATAM desde la 114 —cerca de la mitad del
crecimiento récord de 2025 vino del TIPO DE CAMBIO— quedan dos regiones con dos multiplicadores que
no son más viajeros: precio en la global, divisa en LATAM.**
📌 **Una capa de agente se cobra por TRANSACCIÓN: a todo caso de negocio que diga «el mercado crece un
X %» hay que preguntarle si crece en transacciones o en ticket medio.**
🔴 **Y explica por qué el suelo del cierre agentic sigue en < 1–2 % por NOVENA pasada consecutiva: el
mercado creció sin que ese suelo se moviera, así que «es pronto» ya no es una lectura disponible.**
**Dónde sí hay margen, con fecha:** la siguiente disrupción se sitúa **en la cabina premium y el
viaje corporativo** (Skift, 17 de diciembre de 2026) — **el mismo comprador cuyo back-office declara
modelar `otaip`. Primera vez en 117 pasadas que una señal de mercado y un sustrato con licencia
verificada señalan al mismo sitio.**

### 6. ✅ **`117-P2` REFUTADA y la nominación 6 CERRADA: el estrato no comercial existe (10 repos) y está bien archivado (12 de 12)** — 2026-12-29, pasada 117

Cota sellada **`≤ 3` slugs distintos** para las **116 menciones** de `PolyForm`; medido **10**
(**11,6 menciones por repositorio**), **12** en unión con `Elastic License`. ⇒ **REFUTADA, y la
refutación es el hallazgo: hay un estrato no comercial que esta KB nombraba sin haber contado.**
✅ **Pero `117-P2a` sale limpio: los 12 están escritos CORRECTAMENTE como no comerciales. CERO como
permisivos, CERO como ausencia.** 🔑 **La nominación 6 preguntaba cuántos estaban mal archivados y la
respuesta medida es NINGUNO: el riesgo de `116-D6` era un defecto de MI LECTOR, no una deuda del
corpus. Se CIERRA.**
🔴 **`117-D4`:** `Jxck-S/plane-notify` (2554 ★) no lleva familia conocida sino una **licencia A
MEDIDA** —*«Plane Notify Source-Available License 1.0»*, 12 453 B, **adaptada de PolyForm Shield
1.0.0 y Elastic License 2.0**—. **Ninguna lista cerrada de familias puede nombrar una licencia que su
autor escribió**, y la mía no conocía ni el término `Source-Available`.

### 7. ⬜ **El canal obligado: decimoséptima pasada con la mitad regional a 0 y la global viva** — 2026-12-29, pasada 117

`117-P3` **NO PUNTUABLE y declarado así en el sobre** (tasa base 16 de 16 ⇒ margen cero): las cuatro
consultas regionales devolvieron **0 repositorios nuevos verificados**, decimoséptima consecutiva.
**Se midió igual, porque un hueco declarado es información.**
✅ **`117-P3a` ACIERTO:** las consultas **globales** devolvieron **cinco** repositorios nuevos
verificados del vertical con la concesión leída del fichero (`otaip`, `wander-agent`,
`context-engineering-ai-agent` y los dos `typeb-reader`). **Segunda pasada consecutiva en que la
mitad regional está agotada y la global no.**
📌 **Y la lección de `retail` 89 aplicada otra vez: las globales también devolvieron agentes de
propósito general con licencia verificada (OpenHands, Browser-Use, MetaGPT). No son de viaje y NO se
escribieron en las tablas.**

### 8. 🔧 **Seis defectos, los seis míos, y dos cambiaron un número que ya estaba escrito** — 2026-12-29, pasada 117

**`117-D1`** 🔴 **el peor y en dirección PERMISIVA:** `UNLICENSED` resuelto a `Unlicense`. **En npm y
Cargo `UNLICENSED` significa NINGUNA CONCESIÓN; `Unlicense` es dominio público: respuestas
OPUESTAS.** Verificado en `contextsprite/plugin-transitous` `main/Cargo.toml:5`. **9 → 8 recuperados;
el veredicto no cambia y se dice que no cambia.** ⇒ `Patrón 209`. · **`117-D2`** **el barrido de 2
ramas duplica el 28,6 % de sus hallazgos de fichero** — `main` y `master` existen las dos y apuntan al
mismo commit en 4 de 8 recuperados, con bytes idénticos. **Control: rama inexistente ⇒ `404`, luego
`raw` no resuelve a la rama por defecto.** Familia de `115-D3` un nivel más abajo. · **`117-D3`** mi
detector de familia permisiva corría sobre la FILA ENTERA y casó **prosa**: *«aparece junto a los MIT
en toda búsqueda»* en la celda de descripción de `MikkoParkkola/trvl`. **Habría acusado FALSAMENTE a
la KB de archivar como permisiva una fila que dice PolyForm en su celda de licencia.** Familia exacta
de `116-D9`. · **`117-D4`** la licencia A MEDIDA que ninguna lista cerrada nombra (ver §6). ·
**`117-D5`** 🔴 **`search/repositories` devuelve HTTP 422 «the resources do not exist» de dos
repositorios que `ls-remote` y `raw` dan por VIVOS** (`yealexchen/flyai`, `danatoku/travelcrm-suite`)
**y de uno que de verdad no existe** (`pydevcasts/travelai`, que una búsqueda web devolvió como
enlace). **El mismo código y el mismo texto para los dos casos opuestos.** ⇒ `Patrón 211`. ·
**`117-D6`** `wander-agent` declara **66** herramientas en GitHub y **75** en su README: **el
repositorio se contradice y los dos números son suyos.**

🔑 **Tres de los seis (`D1`, `D3`, `D5`) son la misma familia: UNA CADENA QUE PARECE OTRA.**
`UNLICENSED`/`Unlicense`, `MIT` en prosa dentro de una fila, `422` como «no existe».
📌 **La regla que esta pasada deja: antes de creer una coincidencia, pregúntate qué OTRA cosa casa
ese mismo patrón — y si la respuesta tiene significado OPUESTO, el operador está mal escrito.**

### 🥇 NOMINACIONES PARA LA PASADA 118

1. 🥇🥇🥇 **AUDITAR `TelivityAI/otaip` CONTRA SU PROPIA AUTODECLARACIÓN.** Es el repositorio más
   consecuente que esta KB ha hallado y **lo único verificado de él es su licencia**.
   *Pregunta falsable: de los 27 adaptadores de distribución declarados, ¿cuántos existen como
   directorio con código en el árbol, y cuántos de los 77 agentes tienen test?* 🔴 **Séllese la cota
   antes de clonar y decláresela NO PUNTUABLE si el repositorio no se puede leer entero.**
   📌 **Es la nominación que termina en una recomendación de adopción o en su negativa, y hoy esta KB
   no puede dar ninguna de las dos.**
2. 🥇🥇🥇 **EL CANAL `package.json` SOBRE EL CORPUS ENTERO, AGRUPADO POR LENGUAJE** (`Patrón 210`).
   `package.json` recuperó 3 de 5 en un censo de 65. *Pregunta: sobre los 1974 slugs, agrupados por
   `language`, ¿cuánto recupera el manifiesto de SU lenguaje, canal por canal?* **Acotado: 2 rutas
   por slug y una sola llamada de metadatos.** 🔴 **Y la cota se sella POR CANAL, no en agregado.**
3. 🥇🥇 **RE-ESCRIBIR LAS OCHO FILAS CORREGIDAS POR `117-P1` EN SUS TABLAS DE ORIGEN.** Esta pasada
   las publicó en un bloque nuevo; **las cuatro filas que llaman «NO IMPORTAR» a
   `michaelpersonal/trip-optimizer` SIGUEN DICIÉNDOLO en `agents/top.md` y `repos/foundations.md`.**
   📌 **Un corpus que publica la corrección al lado del error sigue conteniendo el error, y el lector
   que llega por búsqueda ve el error.** **Zero red: los números ya están medidos
   (`pasada117_p1_corregido.json`) y las líneas localizadas (`pasada117_conjunto.json`).**
4. 🥇 **LA DESCUBRIBILIDAD, CONVERTIDA EN MEDIDA.** Es la tendencia nueva de esta pasada y hoy es
   sólo prensa. *Pregunta: ¿existe repositorio abierto que genere o valide el `feed` estructurado que
   hace citable a un alojamiento pequeño (schema.org/Hotel, JSON-LD, `llms.txt`), y bajo qué
   licencia?* 📌 **Si existe, es la línea de servicio nueva con sustrato; si no, es un hueco con
   nombre.**
5. 🔴 **EL ESTRATO `wallet` (0 de 17) — SEXTA pasada sin medir.** Sigue siendo la mejor nominación sin
   tocar. **Declarada, no prometida.**
6. 🔴 **`ASM` POR SEPARADO.** `117-P4` halló `SSM` y `MVT`; **`ASM` (el mensaje ad-hoc) no apareció en
   ninguna de las cinco agujas.** *Pregunta: ¿lo cubre el `roadmap` de `felixsastre/typeb-reader`, que
   dice que añadir un tipo de mensaje es añadir un fichero de gramática?* **Acotado a un repositorio y
   un directorio.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **vigesimoprimera
   pasada sin medir.** Declarado, no prometido.
8. 🔴 **BLOQUEO DE ENTORNO, NO DE CÓDIGO:** `*.europa.eu` (**decimocuarta pasada**), `camara.leg.br`,
   `senado.leg.br` y `www.phocuswright.com`. **Decisión del dueño.**
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA QUINTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
10. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 116 (re-clasificar el corpus: **medida,
    12,3 %, REFUTADA, y el sesgo era de una muestra**) · la 2 (regla de selección declarada antes de
    elegir: **cumplida en el sello de la 117 con un censo cerrado**) · la 3 (`SSM`/`ASM` como
    entregable: **hallado, MIT, y el error era de CLASE de artefacto**) · la 4 (los cuatro canales de
    empaquetado: **medidos, y sólo dos de cinco rinden**) · la 6 (familia no comercial: **enumerada,
    10 repos, y los 12 bien archivados**). **No re-nominar sin un fichero y un número de línea.**
"""

previo = open(RUTA, encoding="utf-8").read()
assert BLOQUE not in previo, "ABORTA: el bloque ya está"
assert len(re.findall(r'^### .*NOMINACIONES PARA LA PASADA 118', previo, re.M)) == 0
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
rel = open(RUTA, encoding="utf-8").read()
assert rel.startswith(previo), "ABORTA: no es append puro"
nom = len(re.findall(r'^### .*NOMINACIONES PARA LA PASADA 118', rel, re.M))
added = len(re.findall(r'^## Added \d{4}-\d{2}-\d{2} \(pasada \d+\)', rel, re.M))
res = {"lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
       "cabeceras_Added_total": added, "nominaciones_118": nom, "append_puro": True,
       "nominaciones_117_conservadas": len(re.findall(r'^### .*NOMINACIONES PARA LA PASADA 117', rel, re.M))}
assert nom == 1 and res["nominaciones_117_conservadas"] == 1, f"ABORTA: {res}"
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_trends.json"),"w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
