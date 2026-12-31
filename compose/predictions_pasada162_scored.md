---
industry: travel
region: Global
updated: 2026-12-31
---

# 🎯 Marcador del sobre — pasada 162 (travel)

**Sobre sellado en `4fe43b5`, antes de la primera `WebSearch` y de la primera edición de celda.
Contenido en `9221b70`.**
**El sobre NO se anotó** (`git diff 4fe43b5 -- compose/predictions_pasada162.md` = vacío).

## Resultado: **7 aciertos y 1 refutación sobre 8 mitades — y el valor de la pasada está en la REFUTADA y en dos aciertos que no valen lo que su marca dice**

| Cota | Veredicto | Medido |
|---|---|---|
| `162-P1` (a) < 5 filas con marca de archivado | ❌ **REFUTADA** | **15 de 73** filas de recomendación (29 de las 178 de tabla) |
| `162-P1` (b) ≥ 20 filas publicaban > 12 meses de parón | ✅ **ACIERTO** | **32 de 73**; 24 más no publican fecha alguna |
| `162-P2` (a) ≥ 10 sucesores con licencia leída de los bytes | ✅ **ACIERTO, justo en la cota** | **10**, y el décimo con reparo (es fork y la API dice `NOASSERTION`) |
| `162-P2` (b) `osmdroid` tendrá sustituto vivo y permisivo | ✅ **ACIERTO** | `maplibre/maplibre-native`, **BSD-2-Clause** (1.374 B), Android confirmado ⇒ **`161-G1` cerrada** |
| `162-P3` saturación regional, 19.ª | ✅ **ACIERTO** (semi-vacuo, declarado) | **0 slugs** de `github.com` en las 4 consultas regionales |
| `162-P4` canal global, 5.º a cero | ✅ **ACIERTO** | **6 repos de viaje devueltos, los 6 ya publicados**; 4 no-travel excluidos por la cláusula |
| `162-P5` la prosa se archiva por encima del 3,6 % | ⚠️ **ACIERTO POR UN REPOSITORIO** | **4,5 %** (4 de 89) contra 3,6 %; esperados 3,2. **Es un empate** |
| `162-P6` ≥ 25 afirmaciones y ≥ 60 % sin fecha | ⚠️ **ACIERTO AL 22× DEL BAR** | **547** afirmaciones, **74 %** sin fecha — y **residual del 66 %** |

## Lo que de verdad enseñó cada una

### `162-P1` (a) — **REFUTADA, y la refutación vale más que el acierto que la acompaña**

Predije que **menos de 5** filas llevarían marca; llevan **15**. **Esta KB ya había empezado a marcar y yo
no lo comprobé antes de sellar.** La causa de que la predicción pareciera razonable es la misma que
produjo el error de denominador de la 161: **mirar el agregado («82 filas») en vez de las líneas.**

🔑 **Y refutarla fue lo que abrió la pasada.** Al ir a ver *dónde* estaban esas 15 marcas apareció que
**86 de las 178 líneas eran las tablas de informe de la propia 161** — incluidas sus tres cabeceras de
censo (`| Slug (en fila de tabla aquí) | …`, 26 filas). **La cota que falló es la que encontró el
`Patrón 396`.**

### `162-P1` (b) — acierto, y es el hallazgo accionable

**32 de 73 filas de recomendación publicaban, en su propia celda, más de 12 meses de parón.**
`google/transitfeed` decía *«último empuje 2022-09-28: histórico, no base»* **y seguía recomendado**.
**El dato no faltaba: estaba impreso y no se leía.**

### `162-P2` — acierto justo en la cota, con el reparo dicho

**10 sucesores exactamente**, no 11. Y el décimo —`MobilityData/gtfs-realtime-validator`— **es un fork y
la API le pone `NOASSERTION`** aunque su `LICENSE` de 620 B sí es Apache. **Se cuenta porque la cota pedía
«licencia leída de los bytes» y los bytes se leyeron, pero se publica con el reparo**, porque un sucesor
que es fork no es lo mismo que un sucesor canónico.

**No cuenta** `alibaba-flyai/flyai`: destino probado, pero **cero ficheros de concesión en 14 grafías × 2
ramas**. **Un README no es un grant, y contarlo habría sido cumplir la cota con la trampa que la cota
existe para impedir.**

### `162-P5` — **acierto que se publica como empate**

4,5 % contra 3,6 % son **4 repositorios observados contra 3,2 esperados**. **La diferencia es un
repositorio** y no sostiene la hipótesis de que la prosa acumule más muertos que las tablas.
🔑 **La cota estaba mal diseñada: una tasa sobre n=89 con una diferencia esperada de 0,9 puntos no es
falsable en la práctica.** Se declara aquí para no cobrarla como hallazgo.

### `162-P6` — **acierto al 22× del bar, que es el error de `retail` p89 cometido otra vez**

Pedí **≥ 25** afirmaciones y hay **547**. **Un bar que se cumple 22 veces no midió nada**, exactamente
como `89-P1` en `retail` — y lo irónico es que el propio sobre citaba esa lección para aplicarla «por
adelantado» **a la clase residual, y no al tamaño del bar**.

**Lo que sí se respetó:** el residual se publicó **con su tamaño (2.193, el 66 %)** en vez de esconderse
en el denominador, y por eso se puede decir con honestidad que **la tasa del 74 % no es defendible y el
suelo sí**.

## Seis defectos — cuatro impresos por un control antes de tocar un dato

| Id | Qué pasó | Qué lo cazó |
|---|---|---|
| **`162-D1`** | `gh api` escribe el cuerpo del **422 en STDOUT**; `[ -n "$r" ]` contó 41 errores como resultados y los archivó como `CANON` | inspeccionar la salida en vez de confiar en el recuento. **Familia de `89-D8`** |
| **`162-D2`** | Escribí *«33 vivos AL NOMBRE PUBLICADO, no renombrados»*. **Falso:** `ls-remote` sigue la redirección de renombre en silencio | el **control positivo `All-Hands-AI/OpenHands`**, corrido antes de publicar |
| **`162-D3`** | Primer barrido de superlativos: **3.676**, contando subcadenas sin acotar sintagma | acotar a superlativo + 1–2 palabras ⇒ 3.330, y aun así 66 % residual |
| **`162-D4`** | `curl -s -o /dev/null -w '%{http_code}'`, el remedio que la rotación manda, **devuelve 403 para todo** sobre `github.com` | re-verificado **antes de sellar**, 18.ª pasada |
| **`162-D5`** | `column` no existe en este entorno | se llevó una tabla de salida |
| **`162-D6`** | El campo `license` de la API mintió **2 veces, ambas hacia lo permisivo** | leer el fichero |

🔑 **`162-D2` es el que hay que llevarse.** Una conclusión falsa, ya redactada, **murió porque el control
se corrió antes de publicar y no después**. Es la diferencia exacta entre esta pasada y las que esta KB
pasó cinco ciclos corrigiendo.

## Lo que el sobre dijo que no podría decidir, y no decidió

- **`159-G1` (`11.041 B / 6fd8d5f09ee1`): NO resuelta**, cuarta pasada. **El sobre declaró por adelantado
  que entonces se retira la nominación y con ella las 25 celdas. La 163 retira o nombra la fuente.**
- **El nombre canónico de los 24 renombrados:** no es legible desde este entorno (`162-G1`). La prueba de
  HEAD **verifica** candidatos; no los **encuentra**.
- **La licencia de `gmilano/travel-kb`** y **los 8 dominios de regulador**: decisión del dueño.
- **Si las 4 consultas regionales mandadas deben sustituirse:** 19 pasadas a cero. **La evidencia está
  completa; el cambio de canal mandado no es mío.**
