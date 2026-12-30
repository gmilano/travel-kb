## 2026-12-30 — pasada 132: 🥇🥇🥇 **El lector de producción declaraba SIN CONCESIÓN un BSD-3-Clause verbatim, y encima disparaba su negación: el veredicto era el INVERSO del correcto. La causa es un salto de línea, y los 24 textos canónicos NO PUEDEN verlo**

> **Serie de ruido #72.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 71) + 1` —
> **el campo va 48 ids por debajo, decimoctava pasada consecutiva.** 🔴 Y la trampa de esta serie
> se evitó a propósito: `grep` de `#NN` sobre los ocho ficheros devuelve una banda `#198`–`#241`
> que **NO es esta serie** sino la numeración que `94-D3` dejó documentada como **ABANDONADA**.
> Leer el máximo crudo habría publicado `#242` y roto la serie viva.
> **Esta sección se escribió con el sobre `compose/predictions_pasada132.md` ya commiteado
> (`36b9374`) ANTES de la primera búsqueda.**

### El hallazgo, en una línea

**`phpvms/phpvms` (204★, vivo hoy) trae un `LICENSE` que es un BSD-3-Clause VERBATIM de libro.**
El lector de producción `lector_concesion_v4.py` lo leía así:

| canal | lo que devolvía | lo correcto |
|---|---|---|
| `familia()` | `None` | `BSD-3` (por la cláusula de no-endoso) |
| verbos de otorgamiento | **0 de 13** | 1 (el verbo BSD) |
| **`NIEGA`** | 🔴 **dispara: «All rights reserved» sin verbo** | no debe disparar |
| **veredicto** | 🔴 **`SIN_CONCESION_LOCALIZABLE`** | **CONCEDE** |

🔑 **No es que no lo viera: es que lo veía al revés.** Un BSD permisivo quedaba archivado con la
misma etiqueta que un repositorio sin licencia, y la negación que disparaba es precisamente la
frase que **todo** BSD contiene («All rights reserved» va en la cabecera del propio BSD).

### La causa, medida y no supuesta

El patrón del verbo BSD es
`Redistribution and use in source and binary forms.{0,200}?are permitted`.
El fichero de `phpvms` parte la línea así:

```
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:
```

**La distancia entre «forms» y «are permitted» es de 81 caracteres — holgadamente dentro de la
ventana `{0,200}`.** Lo que falla es otra cosa: **`.` no cruza el salto de línea.** Medido:

| prueba | resultado |
|---|---|
| `re.search(patrón, texto, re.M)` | **False** |
| `re.search(patrón, texto, re.M \| re.S)` | **True** |

### 🔴 Y esto es lo que ningún control de esta KB podía detectar

| corpus | ¿casa SIN la bandera? | ¿casa CON la bandera? |
|---|---|---|
| `BSD-2-Clause.txt` canónico (SPDX) | ✅ **sí** | ✅ sí |
| `BSD-3-Clause.txt` canónico (SPDX) | ✅ **sí** | ✅ sí |
| `phpvms/phpvms` **real** | 🔴 **NO** | ✅ sí |

🥇 **Los dos textos canónicos casan CON y SIN la bandera, así que el conjunto de validación de
esta KB es incapaz de revelar el fallo.** La diferencia no está en la licencia: está en **cómo
parte las líneas quien la copia**. SPDX la distribuye con un ancho de línea y `phpvms` con otro.
⇒ `Patrón 265`.

🔑 **Y es el espejo exacto de `131-P1`.** La pasada anterior midió un arreglo *validado sobre los
canónicos* que **el corpus real no ejercitaba** (0 de 63). Ésta encuentra un fallo que **los
canónicos no pueden ver** y que **el corpus real sí ejercita**. **Juntas dicen una sola cosa: el
corpus canónico de SPDX no es un sustituto del corpus real, y no lo es en NINGUNA de las dos
direcciones.**

### El arreglo, y por qué es global

`re.S` en `concede()`, medido sobre **126 ficheros** (24 canónicos + 81 cuerpos de la 128 + 21
cuerpos nuevos de esta pasada):

| alcance del arreglo | veredictos corregidos | regresiones |
|---|---|---|
| sólo el patrón BSD | **1** (`phpvms`) | **0** |
| **`re.S` global en los 14 patrones** | **1** (el mismo) | **0** |

**Sobre este corpus los dos arreglos son indistinguibles.** Se eligió el global **no por una
ganancia medida — no la hay — sino porque elimina la CLASE entera**: cualquier patrón con
`.{0,N}` entre dos palabras es sensible al salto de línea, y hay 6 patrones más con esa forma.
🔴 **La evidencia de que no regresiona son 126 ficheros, y se dice así en vez de decir «es
seguro».** Publicado en `compose/lector_concesion_v5.py`; **autotest: PASAN.**

### Agentes nuevos publicados esta pasada (concesión LEÍDA DEL FICHERO)

**`132-P4` pedía ≥ 2 repositorios de viaje nuevos. Se verificaron 11 y se publican 7.**
Ninguna fila usa el campo `license` de la API.

| Agente / herramienta | Repo | Licencia (leída) | ★ | Creado | Último push |
|---|---|---|---|---|---|
| mini-macau — visualización 3D trilingüe del transporte público y la aviación de Macao | [`asdfghj1237890/mini-macau`](https://github.com/asdfghj1237890/mini-macau) | **MIT** ✅ leída | 647 | 2026-04-16 | 2026-12-30 |
| flyprint — todos tus vuelos sobre un globo; reproduce cualquier trayecto | [`billpwchan/flyprint`](https://github.com/billpwchan/flyprint) | **MIT** ✅ leída | 54 | 2026-11-22 | 2026-12-29 |
| huitravel-mcp — servidor MCP remoto de búsqueda B2B de hotel y entradas de atracciones | [`huizhi2026new/huitravel-mcp`](https://github.com/huizhi2026new/huitravel-mcp) | **MIT** ✅ leída | 32 | 2026-11-20 | 🔴 2026-11-20 |
| ha-flight-prices — integración Home Assistant: vuelo ida y vuelta más barato | [`flaviorighi/ha-flight-prices`](https://github.com/flaviorighi/ha-flight-prices) | **MIT** ✅ leída | 22 | 2026-11-04 | 2026-12-28 |
| partiu — rastreador de vuelos autoalojado; alternativa a TripIt, parsea correos de aerolínea | [`thiagodsti/partiu`](https://github.com/thiagodsti/partiu) | **MIT** ✅ leída | 15 | 2026-03-16 | 2026-12-30 |
| thebookingkit — primitiva de reserva *headless*: esquema, scheduling, disponibilidad | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ leída | 15 | 2026-03-08 | 2026-12-27 |
| konaklamaflow — operación de reservas hoteleras con privacidad primero | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ leída | 15 | 2026-11-12 | 2026-11-20 |

🔴 **`huitravel-mcp` se publica CON su defecto a la vista: creado y empujado el MISMO día
(2026-11-20) y sin un solo commit desde entonces, con 32★.** Un repositorio de un día con
estrellas y sin mantenimiento **no es una base**; se publica porque su concesión es real y
verificada, y se marca para que nadie lo tome por un proyecto vivo. **`konaklamaflow` tiene el
mismo perfil, ocho días de vida.**

### Lo que NO se publicó, y por qué

Las consultas obligadas devolvieron, con licencia permisiva verificable, repositorios que **no son
de viaje**: `renefichtmueller/adaptive-llm-gateway` (21★, Apache-2.0, pasarela de LLM),
`icyberdeveloper/tbank-mcp` (69★, MIT, MCP de un banco),
`100yenadmin/hermes-personal-assistant` (406★, Apache-2.0, agente genérico de formularios).
🔴 **Se nombran aquí y NO se escriben como fila: rellenar con una licencia verificada sigue siendo
rellenar** (condición sellada antes de buscar, heredada de `retail` `89-P5`).

### 🔴 La colisión de vocabulario que contamina toda búsqueda de este vertical

Medido esta pasada sobre las consultas del canal de API. **Las palabras del dominio de viaje son
homónimas de otros dominios enteros**, y el ruido no es marginal:

| término | lo que devuelve de verdad | ejemplo medido |
|---|---|---|
| **airport** | 🔴 listas de proxys/VPN en chino («机场» = aeropuerto = proxy) | `everett7623/airport-recommendations-2026` (**2.131★**), `dongchengjie/airport` (868★) |
| **travel** | depuradores de *time-travel* | `NVlabs/TimeTravelContainer`, `HullaBrian/ida-ttd`, `GasYt/GasChronoDAG` |
| **hotel** | videojuegos | `Zexyen/Hotel-Luigi` (264★), `tools81/hotel-mario-static-recomp` |
| **transit** | audio y astronomía | `transit-audio/transit` (95★), `jdeast/EXOFASTv2`, `3fon3fonov/exostriker` |

🔑 **`everett7623/airport-recommendations-2026` tiene 2.131★ y encabeza la consulta de
«airline OR airport»: es, con diferencia, el repositorio más estrellado que devuelve este canal, y
no tiene NADA que ver con aviación.** Un pipeline que ordene por estrellas sin filtro de dominio
publicaría eso como el hallazgo del mes. ⇒ `Patrón 266`.

**Y hay una capa peor: spam de SEO con forma de viaje.** Tres repositorios distintos, con el mismo
nombre de 88 caracteres y 76–95★, creados en días consecutivos:
`…/coregold-usdt-vcc-ai-hiking-route-warning-verified-travel-outdoor-gear-guide` (76★ y 77★) y
`…/coregold-usdt-vcc-overseas-travel-flights-hotels-shopping-guide` (95★). **Mezclan cripto
(`usdt`, `vcc`) con palabras de viaje y citan un suceso real fechado (excursionistas atrapados el
13-12-2026) para darse verosimilitud.** 🔴 **Ninguno declara licencia. Ninguno se publica.**

---
