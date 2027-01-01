# `183-P1` — censo de re-descubrimiento de los sobres 178–182

**Unidad sellada:** item numerado del § *«Lo que YA estaba medido antes de sellar»* **marcado con
🔴** — la forma exacta que tenía `182-D1` (*«presentó como hallazgo nuevo, con 🔴🔴🔴»*).
**Población medida antes de sellar: 8 items** (178→1, 179→1, 180→1, 181→3, 182→2) sobre 24 totales.
**Corpus contra el que se cruzan: los `## Patrón` publicados.**

## Resultado: **1 de 8**. La cota pedía ≥ 2 ⇒ **`183-P1` REFUTADA.**

| veredicto | n |
|---|---:|
| **RE-DESCUBRIMIENTO** | **1** |
| PARCIAL (la regla estaba, el mecanismo no) | 1 |
| CITA EXPLÍCITA (no se presenta como nuevo) | 1 |
| REPETICIÓN AUTODECLARADA (*«N.ª pasada»*) | 5 |

## Lo que la refutación enseña, que es más que lo que habría enseñado el acierto

🔑 **`182-D1` estaba más cerca de ser un caso aislado que de ser un «orden de trabajo
equivocado».** **5 de los 8 items son la rotación, y la rotación SE AUTODECLARA** (*«23.ª / 25.ª /
26.ª / 27.ª / 28.ª pasada»*, y además *«medido antes de sellar ⇒ no se puntúa»*). Un item que
anuncia ser la 28.ª repetición **no está presentando nada como nuevo**. Y 1 de los 8 **cita el
patrón por su número**. **La nominación 1 apuntó el instrumento a la población equivocada.**

## Dónde SÍ vive la duplicación: en el corpus de patrones, no en los sobres

**`Patrón 443` (pasada 181) re-publica la regla de `Patrón 436` (pasada 180), una pasada después:**

- `436`, cuerpo: *«Una cota cuya `n` no existe **no es ciega: es inválida**»*
- `443`, **título**: *«…porque una cota con `n` inalcanzable **no es ciega: es inválida**»*
- `436`, regla: *«Antes de sellar una cota con umbral de `n`, **contar la población y escribir el
  recuento en el sobre**»*
- `443`, regla: *«Antes de sellar: **contar la población con el mismo predicado que usa la cota**,
  y escribir el número en el sobre»*

**Misma regla, palabras distintas, y la cláusula del título es casi literal.** `443` aporta
**evidencia nueva** (la tabla de nominaciones de la 181), así que no es ruido — pero **la regla ya
estaba**, y nada en `443` remite a `436`. ⇒ `Patrón 450`.

🔴 **Esto NO cuenta para la cota**: la cota sellada censaba los **8 items de los sobres**, y
`Patrón 443` es un **patrón**, no un item. Se publica como hallazgo **no sellado**, que es lo que es.

## Defectos de esta medición, ambos míos

- **`183-D4` — mi propio censo del corpus difiere en 10 según el separador que exija el regex.**
  `grep -cE '^## Patrón [0-9]+'` da **422**; exigir el guión largo del título (`^## Patrón (\d+) — `)
  da **412**. El § 1 del sobre escribió **422**. **10 títulos no llevan `— `** y un barrido que lo
  exija los pierde en silencio.
- **`183-D5` — casi publico una duplicación verbatim que no existe.** Un `awk` con
  `$0 ~ "^## Patrón "p" —"{f=1}` **y sin terminador de bloque** deja `f=1` para siempre, así que el
  primer `**Regla**` que imprime puede ser de un patrón MUY posterior. Imprimió el MISMO párrafo
  para `166` y `204` y estuve a punto de escribir *«comparten su Regla palabra por palabra, 8
  pasadas aparte»*. **Medido de verdad: ni `166` ni `204` tienen párrafo `**Regla**`, y la
  similitud de sus bloques es 0,082.** Lo detectó **extraer el bloque con terminador**, no releer
  la prosa. ⇒ `Patrón 451`.
