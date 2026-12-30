## 2026-12-30 — pasada 137: 🥇🥇🥇 **El arreglo que la 136 puntuó ACIERTO con «0 regresiones» dejó la plataforma vertical insignia de esta KB declarada SIN CONCEDER, y la bar no pudo verlo porque medía el campo que el arreglo no tocaba**

> **Serie de ruido #77.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 76) + 1`.
> 🔴 **El campo `travel` de `rotation.json` en `origin/main` dice 23 y el máximo local publicado
> es 76: va 53 ids por debajo, VIGÉSIMA TERCERA pasada consecutiva.**
> 🔑 Comprobado otra vez **antes** de publicar: `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241**
> (`Censo de ruido`, serie distinta con la misma forma tipográfica) y habría saltado la serie viva
> **164 ids**. La serie viva se aísla con `grep -o 'Serie de ruido #[0-9]*'`. `obligación 124`,
> cuarta medición y tercera vez *antes* del daño.

### 1. 🥇🥇🥇 `137-D4` — una bar satisfecha al pie de la letra sobre un instrumento roto

La 136 encendió `re.I` en `concede()` para rescatar nueve licencias source-available. Con `re.I` a
secas las nueve acreditaban el verbo de **OSL/AFL**, que es una licencia aprobada por la OSI, así
que la 136 **estrechó** ese verbo para exigir la palabra `hereby`:

| versión | patrón del verbo OSL/AFL |
|---|---|
| v3 / v4 / v6 | `Licensor (hereby )?grants You` |
| **v8 (pasada 136)** | `Licensor\s+hereby\s+grants\s+You` |

🔴 **El articulado real de OSL-3.0 que guarda este corpus dice «`Licensor grants You a worldwide,
royalty-free`» — SIN `hereby`.** Medido sobre los 419 cuerpos:

| medida | resultado |
|---|---|
| veredictos de `CONCEDE` que cambian entre v6 y v8 | **12** |
| de ellos, **REGRESIONES** (v6 concede, v8 no) | **2 cuerpos, 1 repositorio** |
| el repositorio | 🔴 **`Qloapps/QloApps`** — la plataforma vertical insignia de esta KB, 14.500★, «el Odoo del hotel» |
| familia que v8 le sigue dando | `OSL-3.0`, correcta |
| familia que v8 le da al verbo | **ninguna: `verbos == []`** |

🔑 **Por qué la bar no lo vio.** `136-P1` selló *«**0 regresiones de familia** sobre los cuerpos que
hoy nombran una»*. **El arreglo no tocaba la familia: tocaba el verbo.** La familia siguió siendo
`OSL-3.0` en los dos lectores, así que la bar se cumplió literalmente mientras `CONCEDE` —el campo
del que depende si un estudio puede facturar— se invertía en la fila más prominente del vertical.
⇒ `obligación 130`: **una bar sobre un arreglo nombra el CAMPO QUE EL ARREGLO CAMBIA.** Medir otro
campo no es una bar laxa: es una bar que no mira.

### 2. 🥇🥇 Y el control positivo pasó porque estaba escrito desde la REGLA, no desde el CORPUS

`CTRL_OSL`, la fixtura que validó el arreglo, dice:

```
1) Grant of Copyright License. Licensor hereby grants You a world-wide, royalty-free,
```

y el cuerpo real de `Qloapps/QloApps` dice:

```
1. Grant of Copyright License. Licensor grants You a worldwide, royalty-free,
```

**Son dos variantes distintas del mismo articulado** (`hereby` / sin `hereby`, `world-wide` /
`worldwide`), y la fixtura traía justamente la que la regla nueva exigía. ⇒ **`135-D2` / `136-D1`
por CUARTA vez en esta KB, y la primera que llega a publicarse.** Las tres anteriores las cazó un
control antes de tocar un dato; ésta la cazó **verificar una tabla ya redactada**, que es el canal
que `obligación 129` abrió en la 136.

### 3. 🥇🥇 La causa no era el vocabulario: era la CAJA, y `hereby` fue un parche sobre el síntoma

| familia | cómo escribe su verbo | caja |
|---|---|---|
| OSL-3.0 / AFL-3.0 | «**L**icensor grants **Y**ou» | términos **definidos**, mayúscula |
| PolyForm / Elastic / Sustainable Use | «The **l**icensor grants **y**ou» | minúscula |
| CCPL (`MobilityData/gbfs`) | «THE LICENSOR GRANTS YOU» | versales |

Los tres verbos **se distinguen por la caja**. v8 los hizo indistinguibles al aplicar `re.I` a
**todos** los patrones a la vez y después intentó re-separarlos por una palabra que uno de los dos
textos no siempre trae. **`compose/lector_concesion_v9.py` declara la caja POR PATRÓN**, no
globalmente.

🔴 **Y el primer v9 también estuvo mal, y lo cazó su propio control positivo:** exigía `the` en
minúscula, y los diez cuerpos source-available abren sección (`## Copyright License`) y siguen con
«**The** licensor grants you» — `The` en mayúscula por inicio de frase. **Los discriminantes son
`licensor` y `you`, no `the`.** Tres controles positivos fallaron a la vez con los datos sin tocar.

### 4. Criterio de aceptación de v9 — el que `136-P1` debió tener

| criterio | medido |
|---|---|
| **0 regresiones** de `CONCEDE` frente a v6, sobre los 419 cuerpos | **0** ✅ |
| las **10** ganancias de v8 (source-available) se conservan | **10 de 10** ✅ |
| `Qloapps/QloApps` vuelve a conceder | ✅ por `OSL/AFL: «Licensor (hereby) grants You» [CON CAJA]` |
| controles sobre **cuerpos reales del corpus**, no fixturas | **9**, de ellos **7 positivos** (`89-D2`) |

🔑 **Las 10 ganancias de v8 son 10, no 9.** La 136 publicó nueve; el décimo es
`cgarza880615/erp-agencia-viajes` (`PolyForm-Noncommercial-1.0.0`). Reparto real:
**6 PolyForm-Noncommercial · 3 Elastic-2.0 · 1 Sustainable-Use.**

### 5. 🥇🥇 `137-P5` **REFUTADA**: el canal de descubrimiento NO está saturado, y llevaba tres pasadas declarado agotado

La 134 lo declaró *«agotado y que no se rellena»*, la 135 midió **0** y la 136 midió **0**. Esta
pasada selló la misma predicción de saturación y midió **5 repositorios de viaje nuevos con su
fichero de concesión LEÍDO**:

| repo | licencia (LEÍDA del fichero) | ★ | último push | qué es |
|------|------------------------------|---|-------------|--------|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (`LICENSE`, 1070B, título) | 1322 | 2026-11-30 | Skill de agente de viaje de Fliggy/Alibaba: reserva embebida en un agente sin integración propia |
| [JourniOne-ai/JourniOne-Planning-Skills](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **MIT** (`LICENSE`, 1066B, título) | 1218 | 2026-11-25 | Skill de planificación: inspiración → ruta día a día → *travel journal* compartible, con enganche a hotel y vuelo |
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (`LICENSE`, 11357B, cabecera) | 50 | 2026-12-29 | **Open Travel AI Platform**: orquestación de agentes por etapas del ciclo de transacción de viaje (NDC/GDS/directo). Hermano de `TelivityAI/haip`, que esta KB ya publica |
| [gondola-ai/gondola-mcp](https://github.com/gondola-ai/gondola-mcp) | **MIT** (`LICENSE`, 1067B, título) | 13 | 2026-11-24 | MCP de búsqueda **efectivo-vs-millas** con valoración en céntimos por punto y seguimiento de programas de fidelidad |
| [negm17111995/mcp-server](https://github.com/negm17111995/mcp-server) | **MIT** (`LICENSE`, 1080B, título) | 2 | 2026-10-17 | MAQAMI: MCP remoto de búsqueda de hotel y vuelo que entrega un **enlace de checkout** en vez de cobrar |

🔴 **Por qué la saturación se midió tres veces y era falsa.** Las tres pasadas corrieron las cuatro
consultas globales mandadas. Las cinco filas de arriba **no salieron de ahí**: salieron del canal de
**agregadores de tendencia** (Trendshift) y de **directorios de MCP**, que las consultas mandadas no
tocan. ⇒ `obligación 131`: **«el canal está saturado» sólo es afirmable del canal que se corrió.**

### 6. Lo que el canal devolvió y NO se publica como fila

🔑 **Padding con licencia verificada sigue siendo padding** (`retail`, pasada 89).

- **`zero-to-mastery/travel-guide`** (MIT leída, 120★, push 2026-12-24): el agregador lo lista como
  *«an AI travel planning skill»*. **No lo es**: es una web de sugerencia de actividades con
  `Copyright (c) 2019`. **La descripción del agregador no casa con el repositorio** y la fila no se
  escribe.
- **Sin concesión en 15 grafías sobre la rama por defecto** — existen y no se pueden usar:
  `michaelpersonal/trip-optimizer` (36★), `OrbisAPI/travel-mcp` (3★),
  `gs-ysingh/travel-mcp-server` (16★), `OAI/sig-travel` (10★, último push **2021**).
- **No existen**: `pydevcasts/travelai`, `ben4mn/amadeus-mcp` (los dos citados por búsquedas).
