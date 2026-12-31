# Marcador — pasada 149 (`travel`) — 2026-12-31

**Sobre sellado:** `0f92f4c`, commiteado **antes** de la primera búsqueda y de la primera sonda de
población. **Comprobación de no-anotación:** `git diff 0f92f4c -- compose/predictions_pasada149.md` →
**vacío**, verificado antes y después del commit de contenido (`951bf95`).

## Resultado: **2 ACIERTO — 5 REFUTADA**

🔑 **Y el reparto no mide la pasada: mide la anchura de los bares.** La cota más cara (`149-P1`, ~1.600
sondas) **no enseñó nada sobre lo que fue a medir**, y las cinco refutaciones enseñaron todo. **El 100 %
del valor de `149-P1` salió del paso que no costaba red: abrir las diez discrepancias una por una.**

| cota | bar sellado | medido | veredicto |
|---|---|---|---|
| **`149-P1`** | las **dos** columnas de **celdas publicadas** mal (permisiva / restrictiva) **no vacías** | instrumento: **7 y 3**; **adjudicado: 0 y 0** (6 defectos del lector, 3 del censo, 1 alcance) | ❌ **REFUTADA** |
| **`149-P2`** | techo `updated` **< 10**★ **Y** mediana `stars` **≥ 2 años** más vieja | **10★** (falla por 1) **y 727 días** (falla por 3) | ❌ **REFUTADA** |
| **`149-P3`** | **≥ 10 %** del residuo como `SIN-CONCESION` **leída** | **4 de 45 = 8,9 %**; **0 % tras adjudicación** | ❌ **REFUTADA** |
| **`149-P4`** | **≥ 3 de 6** países con WhatsApp reportado del asistente nacional | **1 de 6** (sólo `ColombIA`) | ❌ **REFUTADA** |
| **`149-P5`** | **≥ 1** concesión recuperada por las 3 grafías podadas | **8 de 30 = 26,7 %** | ✅ **ACIERTO** |
| **`149-P6`** | las 4 consultas regionales devuelven **0** slugs nuevos | **0** (ni nuevos ni viejos) | ✅ **ACIERTO** |
| **`149-P7`** | las 4 consultas globales devuelven **≥ 1** repo nuevo **en dominio** | **0** de 9 candidatos | ❌ **REFUTADA** |

## Controles

| control | exigido en el sobre | resultado |
|---|---|---|
| positivo `caiofelipe04/Roteiro-de-Viagem` | debe leer familia MIT | ✅ `main/LICENSE`, 1.082 B, **MIT License** |
| negativo `inventado/no-existe-9999` | 404 en 3 grafías × 2 ramas | ✅ **404 en 6 de 6** |
| negativo-con-positivo-al-lado `ticiacruzcosta/planejador-viagem` | debe seguir sin concesión | ✅ **sin concesión** al 2026-12-31 |
| control de novedad de la 148 | `grep -rlF` debe dar 0 | 🔴 **DIO 3 — `149-D1`**, ver abajo |
| control de novedad **fresco** | generado en el momento, nunca publicado | ✅ **0**, con dos positivos al lado (**5 ficheros** cada uno) |

🔑 **`89-D2` de `retail` respetado:** ninguna aserción negativa se leyó sin un positivo al lado — y es
precisamente el positivo al lado lo que convirtió `149-D1` en hallazgo en vez de en cero silencioso.

## Lo que cada refutación dejó

- **`149-P1`** → **el trabajo útil no era correr el lector, era auditarlo.** Cuatro modos de fallo nuevos
  (BSD sin token `BSD`; el **orden** del bucle de nombres decidiendo sobre la concesión; el lector leyendo
  la licencia **retirada** de un fichero que narra su versionado; `EPL-2.0` fuera del vocabulario) ⇒
  `Patrón 330`, `Patrón 332`. **Y el defecto que me corrigió a mí** ⇒ `Patrón 329`.
- **`149-P2`** → refutada por **1 estrella y 3 días**. **El bar no se mueve después de ver los datos**; se
  publica el margen y la 150 lo re-sella (techo ≤ 10★, ≥ 600 días). **El fenómeno está clarísimo igual:
  10★ contra 340★, 2026-only contra 2018–2026, 1 slug común de 30.**
- **`149-P3`** → la clase existe (la 148 la probó con `raabesmps/mes-certo`) **pero no domina el residuo y
  su detector tuvo 100 % de falsos positivos**. Lo que domina es el **cuerpo sin nombre**: 5 MIT de 11.
- **`149-P4`** → **la arquitectura estaba al revés**: WhatsApp es **subnacional y de evento** (Xoli, Balam,
  MarIA, Carnaval de Río), no nacional. Y apareció la clase que no estaba en la pregunta: **WhatsApp
  atendido por HUMANOS junto a un asistente AI web** (iPerú, Turismo Atiende) ⇒ `Receta P149-2`, **la
  única línea de venta que esta KB ha sacado de una refutación.**
- **`149-P7`** → **quinta pasada de doble cero**: el canal obligado no está vacío, está **agotado**.

## 🔴 Y el acierto barato que valió más que la cota cara

**`149-P5` costó ~90 sondas y encontró la única celda realmente falsa de la pasada**
(`songyouwei/ABSA-PyTorch`, publicada como *«NO HAY ARCHIVO»*, sirve **MIT** en `master/`**`LICENCE`**).
**`149-P1` costó ~1.600 y encontró cero.** 🔑 **La cota que se selló como falsador de un defecto ajeno
(`148-D7`) rindió más que la que se selló como nominación 🥇🥇🥇.**

## Defectos declarados: **seis**

**`149-D1`** 🥇 **un control negativo publicado se convierte en dato y se invierte**: el centinela de la
148 debía dar `0` y hoy da `3`, porque **la 148 lo escribió en tres entregables al documentarlo**.
⇒ `Patrón 331`, **afecta a las doce industrias**. · **`149-D2`** 🥇 **mi censo cosechó las CORRECCIONES de
esta KB y las reportó como sus errores** — tres de diez discrepancias, **una leída de una celda marcada
`❌` por la propia KB**. ⇒ `Patrón 329`. · **`149-D3`** **sellé una poda de grafías cuyo coste sólo medí en
sondas**; el falsador que puse al lado la retiró en la misma pasada. **La poda era evitable: la KB ya
publicaba la respuesta correcta para 4 de las 8**. · **`149-D4`** **verifiqué diez discrepancias escribiendo
las ramas A MANO** en vez de leer las que el instrumento había registrado: **cinco 404 que parecían
hallazgos y eran mi error de transcripción.** 🔑 **Nada lo delató salvo que un `404` de 14 bytes no se
parece a una licencia.** · **`149-D5`** **mi escalera de permisividad mapeó `Creative Commons` a rango 2
sin distinguir `CC-BY` de `CC-BY-**NC**`**: `tbsalling/aismessages` es **NonCommercial** —inutilizable en
un encargo— y mi matriz lo colocó en la columna *restrictiva* como si fuera un exceso de celo.
**La escalera infravaloró el único caso que de verdad bloquea un encargo.** · **`149-D6`** **corrí el gate
de URL contra `github.com` y obtuve 403 en 28 de 28**; de haberlo leído sin cuidado, habría declarado
rotas todas las filas de la pasada. **Es la política de red, no un 404** — la verificación va contra `raw`.

## Presupuesto de esta pasada

**≈ 1.750 sondas** (1.626 de `149-P1` sobre 271 slugs × hasta 6 combinaciones · ~90 de `149-P5` · 6 de
controles · ~30 de adjudicación y re-lectura), **8 consultas obligadas** (4 globales en modo estándar, 4
regionales en modo extendido) + **6 consultas de `149-P4`** + **2 de `149-P2`**,
**0 sondas de rama** (`default_branch` viene en la respuesta de la API, `Patrón 320`),
**0 red** en el censo pre-sello y en toda la adjudicación.

## Fe de erratas de esta pasada, por si la 150 la hereda

**Ninguna cifra publicada se derivó dividiendo objetos distintos** (`Patrón 315`) — **y el aviso se aplicó
además a fuentes ajenas**: 91 % (planificación), ~50 % (uso declarado) y ~2 % (reserva) se publican las
tres y **no se deriva ninguna tasa de ellas**. **Las dos cifras contradictorias sobre República Dominicana
(43 % y 27 %) siguen publicadas las dos y sin usar.** **Ninguna referencia nueva va en forma
`fichero:línea`** (`Patrón 319`): todas como **slug + contenido**. **Todas las celdas de ausencia llevan
fecha de lectura 2026-12-31** (`Receta P142-2`). **Las 28 URL nuevas están verificadas contra
`raw.githubusercontent.com`, con grafía y bytes, no contra `github.com`** (`149-D6`). 🔴 **La cifra de «31
slugs con más de una familia registrada» se publica CON el aviso de que una parte son pares
corrección-corregido y no contradicciones, y no se usa para nada** (`149-D2`).
