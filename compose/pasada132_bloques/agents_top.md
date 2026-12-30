
## Pasada 132 (2026-12-30) — siete agentes nuevos con la concesión LEÍDA, y un lector que archivaba un BSD permisivo como si no tuviera licencia

> Sobre sellado en `36b9374` **antes de la primera búsqueda**. Las filas de abajo se verificaron
> con `compose/pasada132_concesiones.py`: existencia por `git ls-remote`, estrellas y fechas por
> `gh api search/repositories`, y **licencia leyendo el fichero** con
> `compose/lector_concesion_v5.py`. 🔴 **Ninguna fila usa el campo `license` de la API.**

### Las siete filas nuevas

Las ocho búsquedas obligadas se corrieron **globalmente y una vez por región**. Se verificaron
**11 candidatos nuevos**; 7 conceden con el fichero leído y se publican; 4 no y se publican como
ausencia medida (ver `repos/trending.md`).

| Agente / herramienta | Repo | Licencia (leída del fichero) | ★ | Último push | Para qué sirve en un encargo |
|---|---|---|---|---|---|
| mini-macau | [`asdfghj1237890/mini-macau`](https://github.com/asdfghj1237890/mini-macau) | **MIT** ✅ | 647 | 2026-12-30 | visualización 3D trilingüe de transporte público y aviación; base de **visor de destino** |
| flyprint | [`billpwchan/flyprint`](https://github.com/billpwchan/flyprint) | **MIT** ✅ | 54 | 2026-12-29 | historial de vuelos sobre un globo; base de **perfil de viajero** |
| huitravel-mcp | [`huizhi2026new/huitravel-mcp`](https://github.com/huizhi2026new/huitravel-mcp) | **MIT** ✅ | 32 | 🔴 2026-11-20 | **MCP remoto B2B** de hotel y entradas de atracciones |
| ha-flight-prices | [`flaviorighi/ha-flight-prices`](https://github.com/flaviorighi/ha-flight-prices) | **MIT** ✅ | 22 | 2026-12-28 | vigilancia de precio de vuelo ida/vuelta como integración domótica |
| partiu | [`thiagodsti/partiu`](https://github.com/thiagodsti/partiu) | **MIT** ✅ | 15 | 2026-12-30 | **parsea correos de aerolínea**; alternativa autoalojada a TripIt |
| thebookingkit | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ | 15 | 2026-12-27 | primitiva de reserva *headless*: esquema, scheduling, disponibilidad |
| konaklamaflow | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ | 15 | 🔴 2026-11-20 | revisión de operación de reservas hoteleras, privacidad primero |

🔴 **Dos filas llevan marca roja en su propia fecha de push, y es deliberado.**
`huitravel-mcp` fue **creado y empujado el mismo día (2026-11-20)** y no ha vuelto a cambiar;
`konaklamaflow` vivió **ocho días** (2026-11-12 → 2026-11-20). **Con 32★ y 15★ respectivamente,
son repositorios con estrellas y sin mantenimiento.** Se publican porque su concesión es real y
leída, **y se marcan para que nadie los confunda con una base viva.** 🔑 **Una licencia verificada
dice que PUEDES usarlo; no dice que alguien lo esté manteniendo.**

### 🔴 Corrección que afecta a cómo esta KB ha leído TODAS sus licencias BSD

`phpvms/phpvms` (204★, push de hoy) trae un **BSD-3-Clause verbatim** y el lector de producción
`v4` devolvía **`SIN_CONCESION_LOCALIZABLE`** — con su patrón de negación **disparando** sobre el
«All rights reserved» que **todo BSD lleva en la cabecera**. Causa medida: **`.` no cruza el salto
de línea**, y `phpvms` parte la suya entre *«forms, with or without»* y *«modification, are
permitted»* (81 caracteres, dentro de la ventana `{0,200}`).

**Los dos textos canónicos de SPDX casan CON y SIN la bandera**, así que el conjunto de validación
de esta KB **no puede revelar el fallo**: la diferencia está en cómo parte las líneas quien copia
la licencia, no en la licencia. Arreglado en `compose/lector_concesion_v5.py` (`re.S` global,
medido en **126 ficheros: 1 veredicto corregido, 0 regresiones**; **autotest PASAN**).
Ver `Patrón 265` y `132-D1`.

### `ODbL-1.0` ya no es invisible, y la diferencia era una preposición

La nominación 1 preguntaba por el verbo operativo de `ODbL-1.0`, **la licencia del dato de
OpenStreetMap, sobre la que se apoya la capa geoespacial entera de `repos/foundations.md`**.
Medido antes de sellar: `familia()` la reconocía por el título, pero **0 de 13 verbos, 0 punteros
y 0 negaciones** disparaban — **silencio en los tres canales**.

Su §3.1 dice: *«the Licensor **grants to You a worldwide, royalty-free, non-exclusive**,
terminable … license to Use the Database»*. **El sobre predijo que un patrón para esto colisionaría
con la familia Creative Commons. Falló la predicción, y la razón es de dos letras:**

| licencia | cómo dice el verbo |
|---|---|
| CC-BY-4.0 / CC-BY-SA-4.0 | «Licensor hereby grants **You** a worldwide, royalty-free…» |
| **ODbL-1.0** | «the Licensor grants **to You** a worldwide, royalty-free…» |

🔑 **La preposición «to» es el discriminante, y por eso el patrón nuevo dispara sobre `ODbL-1.0` y
sobre 0 de los otros 23 textos canónicos.** Predije una colisión y no la hubo; **lo que el sobre
acertó fue el sitio donde mirar, no el resultado.**
