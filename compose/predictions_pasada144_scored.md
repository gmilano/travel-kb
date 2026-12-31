# Marcador — pasada 144 (`travel`) — 2026-12-31

**Sobre sellado en `4ddae0e`, ANTES de la primera sonda y de la primera búsqueda.**
**Comprobación de no-anotación: `git diff 4ddae0e -- compose/predictions_pasada144.md` = VACÍO**,
verificada antes y después del commit de contenido `66267b6`.

## Resultado: **3 ACIERTO — 4 REFUTADA**

🔑 **Y 3-de-7 es un resultado MEJOR que el 6-de-6 de la 143.** El marcador de la 143 lo escribió él
mismo: *«6 de 6 significa que los bares eran anchos»*. Aquí las cuatro refutaciones son donde está
todo el valor de la pasada, y las tres que aciertan no enseñan casi nada: dos son saturaciones de
canal por octava vez y la tercera (`144-P4`) vale por el `0` que la acompaña, no por el `103`.

| cota | sellado | ACIERTO si | medido | veredicto |
|---|---|---|---|---|
| **`144-P1`** pertenencia de la población de ausencia | **258** de 300 | `[240,276]` | **200** | 🔴 **REFUTADA** |
| **`144-P2`** retirar las celdas de clase B en su sitio | **15** de 19 | `[12,18]` | **1** | 🔴 **REFUTADA** |
| **`144-P3`** capa de datos invisible al vocabulario | **162** de 449 | `[120,205]` | **331** de 450 | 🔴 **REFUTADA** |
| **`144-P4`** filas con obligación de producto | **114** | `[80,150]` | **103** | ✅ **ACIERTO** |
| **`144-P5`** el par (ausencia, propietario) en la misma fila | **23** | `[8,45]` | **6** | 🔴 **REFUTADA** |
| **`144-P6`** canal REGIONAL | **0** | `[0,1]` | **0** | ✅ **ACIERTO** |
| **`144-P7`** canal GLOBAL | **1** | `[0,3]` | **0** | ✅ **ACIERTO** |

**Cobertura de la recta:** comprobada cota a cota en el sobre; **ningún resultado cayó en un hueco**
(la regla de `141-D1`, cuarta pasada aplicándola sin fallo).

## Controles

| cota | controles | resultado |
|---|---|---|
| `144-P1` | 2 POS (`verticals/solutions.md:3481` entra · `trip-optimizer` entra) + 2 NEG (`agents/top.md:8090` sale por R2 · fila sintética sale por R3) | **4/4** |
| `144-P3` | 2 POS (celda sólo-`CC0` · variante `CC BY` con espacio) + 2 NEG (celda con `MIT`+`CC-BY` no está vacía · celda sin capa de datos no casa) | **4/4** |
| `144-P4` | 2 POS (`CC-BY-4.0` · `ODbL-1.0`) + 2 NEG (`CC0-1.0` · **`MIT-0`**) | **4/4** |
| `144-P2` | 2 POS + 2 NEG sobre los detectores `AUDIT` y `CORREC` | **4/4** |

🔴 **Y los controles no cazaron lo que importaba.** Los 16 pasaron, y aun así **`144-D1` y `144-D2`
—los dos defectos de verdad— los encontró ABRIR LAS DIEZ LÍNEAS antes de editarlas.** Un control
atraviesa la ruta que produce el número (`Patrón 304`) y **sigue sin poder decir si la celda que el
número señala significa lo que el instrumento cree.**

## Lo que cada refutación enseñó

- **`144-P1` (258 → 200).** Predije que la población estaba inflada y **la subestimé en un 23 %**.
  **77 de 238 slugs (32,4 %) no tienen ni una celda que afirme su ausencia.** El denominador correcto
  es **161 slugs / 200 celdas**, y las tasas de las pasadas 142 y 143 siguen publicadas sobre el viejo.
- **`144-P2` (15 → 1).** La refutación más grande y la más útil: **18 de 19 celdas eran el acta de la
  corrección, no la afirmación.** La nominación pedía un trabajo que habría dejado la KB peor.
  ⇒ `Patrón 307`.
- **`144-P3` (162 → 331).** Refutada **por encima** y por casi el doble del borde: **73,6 %**, con
  `Unlicense` y `UPL-1.0` invisibles **el 100 %** de las veces.
- **`144-P5` (23 → 6).** El número no importa —el bar se declaró ancho en el sobre— y la lectura sí:
  **6 de 6 celdas convergen en «no se puede usar»**, así que `travel` y `retail` tenían razón los dos
  sobre ejes distintos. ⇒ `Receta P144-3`.

## Obligaciones selladas, cumplidas

- ✅ **`144-P1`: residuo desglosado por causa, cada una con ejemplo citado por fichero y línea, y
  SIN clase residual** — 200 + 85 + 11 + 4 = 300, comprobado con `assert`.
- ✅ **`144-P2`: se publica qué celda no se pudo retirar y por qué**, una por una, las nueve.
- ✅ **`144-P3`: control de reproducción impreso antes del veredicto** (450, no 449) **y la cota
  puntuada contra el denominador reproducido**, como sella el sobre, no contra uno ajustado después.
- ✅ **`144-P4`: el `0` de filas que nombran la obligación se declaró esperado EN EL SOBRE**, para que
  no pudiera venderse como hallazgo. Salió 0.
- ✅ **`144-P6`: las cuatro regiones escritas, las cuatro, aunque las cuatro devolvieran 0 repos.**
- ✅ **`144-P7`: la trampa de `89-P5` declarada y disparada** — `OpenHands`, `browser-use` y `MetaGPT`
  son MIT verificables y **no son de travel**: nombrados en `trending`, **no escritos en el entregable**.
- ✅ **`curl -sI` desobedecido a propósito** (`Patrón 305`): las tres sondas usaron `%{http_code}`.
- ✅ **Patrones 307, 308 y 309 numerados sólo tras medir que el canal no estaba publicado**
  (`Patrón 300`), y **el hallazgo de la deriva de denominador NO se numeró: es `Patrón 174`.**

## Lo que esta pasada NO corrió, dicho en el sobre antes de empezar

Nominación 6 de la 143 (cabecera SPDX con población explícita) — **sigue ABIERTA**.
Nominación 3 de la 142 (ancla con alcance de encabezado) — **ABIERTA, cuarta pasada**.
Nominación 1 de la 140 (canal de negación sobre la flota) — **INEJECUTABLE**, `gh api repos/{slug}`
→ **403**, sexta pasada. Nominación 8 (español/portugués en `FAM`) — **corrida como higiene, no como
cota**, y re-nominada **con el prerrequisito de población delante**.

## Tokens inutilizables que esta pasada añade al registro

- **Un reproche a pasadas anteriores («cuatro la describieron y ninguna la arregló») como evidencia de
  que había trabajo pendiente.** Medido: no lo había.
- **Un `lookahead` de frontera como garantía de que una cadena significa ausencia** — `SIN concesión
  de patente` es alcance, no ausencia.
- **Contar sujetos por URL como garantía de un solo sujeto** — un repositorio puede ir en prosa.
- **Un denominador citado de un JSON de otra pasada como si nombrara un estado reproducible.**
- **Una huella (`sha12`, `md5`) sin la función nombrada al lado.**
- **Un control en verde como evidencia de que el instrumento entendió la celda.**
- **El máximo `#N` tipográfico del corpus como serie de ruido en `travel`** — daría `#1903`, saltando
  1.820 ids, porque `#1901`/`#1902` son numeraciones ajenas. **Se ancla a la ETIQUETA.**
