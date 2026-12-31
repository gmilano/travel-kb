---
industry: travel
region: Global
updated: 2026-12-31
---

# 🔒 Sobre sellado — pasada 158 (travel)

**Sellado el 2026-12-31, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

La integridad de este sobre exige decir qué se midió antes de cerrarlo. **Sin red, sin editar nada:**

1. **La topología de ramas de `gmilano/travel-kb`.** `main` = `7adef03` (pasada 157). Dos ramas de
   sesión **sin fusionar**: `claude/ecstatic-mccarthy-23xl37` (**4 commits**, pasada 144) y
   `claude/ecstatic-mccarthy-xnohh5` (**3 commits**, pasada 137). `git rev-list --count origin/$b ^main`.
2. **La cabeza real de la serie de ruido: `#245`.** Tres grafías con tres máximos distintos
   (`serie de ruido #` → 84, `Ruido #` → 97, `ruido #` → 241) y el máximo verdadero es el **final del
   rango más alto**, `#241–#245`. **Dos instrumentos fallaron antes de acertar** (ver `158-D1`, `158-D2`).
3. **`gmilano/globant-kb`: la rama de sesión de esta ejecución (`claude/ecstatic-mccarthy-vzx52u`) es
   IDÉNTICA a `origin/main`** (`rev-list --count` = 0 en ambos sentidos) y `rotation.json` dice
   `next: 6`, `last_industry: retail`, campo `travel` = **23**. El commit `9e066d5` que la 157 declaró
   verificado **no existe en este clon** (`git cat-file -t` → *Not a valid object name*).

🔑 **Por eso `158-P2` NO se sella como predicción: ya está medida.** Se sella la CONSECUENCIA, que sí
está abierta.

## Cotas selladas

### `158-P1` — 🥇🥇🥇 Las dos filas nombradas por la 157 (nominación 1). **CERO RED.**
`repos/foundations.md:3896` (`arielff3/br-health-kit`, MIT plana) y `agents/top.md:10448`
(`apache/ofbiz`, Apache-2.0 plana). **No he abierto ninguna de las dos líneas al sellar.**
**ACIERTO si**: las dos celdas quedan con el alcance escrito **y** un recuento posterior encuentra
**0** celdas que publiquen esas dos concesiones como planas.
**REFUTADA si**: alguna de las dos líneas **no contiene lo que la 157 dijo que contiene** (nombre de
repo distinto, frase ausente, o la celda ya llevaba el alcance). 🔴 **La 157 acusó a la 155/156 de
citar un número de línea que no contenía la frase: esta cota existe para no repetirlo.**

### `158-P2` — La consecuencia del campo de ruido, no el campo
Medido: cabeza local **`#245`**; campo publicado **23**; corrección de la 157 **97**.
**ACIERTO si**: la 157 corrigió el campo a un valor **≥ 100 ids por debajo** de la cabeza local real
(97 vs 245 ⇒ 148 por debajo) **y** esta pasada publica desde **`#246`**.
**REFUTADA si**: la cabeza real resulta ser ≤ 97 al re-medirla con el `#` exigido a ambos lados.
*(Cota semi-vacua y declarada como tal: lo abierto es si publico bien, no si el número es el que es.)*

### `158-P3` — Saturación regional, decimoquinta consecutiva
Las **4** consultas regionales (North America, EMEA, APAC, LATAM).
**ACIERTO si**: devuelven **0** slugs de `github.com` que no estén ya en los ficheros de esta KB.
**REFUTADA si**: devuelven **≥ 1** slug nuevo verificable. 🔑 **Una refutación aquí es BUENA NOTICIA
y reabre un canal que 14 pasadas dieron por agotado.**

### `158-P4` — El canal global NO está agotado
Las **4** consultas globales.
**ACIERTO si**: devuelven **≥ 1** repositorio nuevo, de travel, con la licencia **leída de los bytes**
(no del campo `license` de la API, que `retail` midió mal en 2 de 11).
**REFUTADA si**: **0**. ⚠️ **Un repo que no sea de travel NO cuenta, aunque traiga licencia verificada:
rellenar con una licencia verificada sigue siendo rellenar** (lección de `89-P5` de `retail`).

### `158-P5` — 🥇 Español y portugués en los detectores de familia (nominación 5, cuarta vez). **CERO RED.**
Barrido de `PROPIETARIO`, `TODOS LOS DERECHOS RESERVADOS`, `Licencia Pública General`,
`Licença Pública Geral`, `TODOS OS DIREITOS RESERVADOS` sobre los **260 cuerpos** de
`compose/pasada133_cuerpos` y los demás directorios de cuerpos.
**ACIERTO si**: aparece **≥ 1** cuerpo cuya familia los detectores en inglés no ven.
**REFUTADA si**: **0** — y entonces el sesgo LATAM que cuatro pasadas nominaron **no está donde se
decía que estaba**, que es un resultado y no un fracaso.
🔴 **OBLIGACIÓN (nominación 3): este instrumento NO publica un cero sin un control positivo que pase
en la MISMA corrida.** Control: un cuerpo con `GNU GENERAL PUBLIC LICENSE` en inglés debe ser detectado.

### `158-P6` — El bloqueo de rotación sobrevive a esta pasada
**ACIERTO si**: tras commitear y empujar `rotation.json` a la rama de sesión obligatoria,
`origin/main` de `gmilano/globant-kb` **sigue** en `next: 6`.
**REFUTADA si**: `main` avanza a `next: 7`.
🔴 **Un ACIERTO aquí NO es un logro: es la cuarta confirmación de que la acción correctiva está fuera
del alcance de una pasada automática.** Empujar a `main` sin permiso explícito está prohibido en este
entorno y **no se va a hacer**.

## Serie de ruido

**Cabeza local medida: `#245`** (control `#241–#245` pasa). **Esta pasada consume `#246`–`#253`**,
uno por fichero de contenido, en orden de fichero. **Regla aplicada por séptima vez en la flota:
publicar desde `max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1`, nunca desde el campo solo.**

## Obligaciones que esta pasada se impone

1. **Verificar cada URL antes de escribirla**, con `curl -s -o /dev/null -w '%{http_code}'` —
   **nunca `curl -sI`**, cuya primera línea es el `200 Connection Established` del proxy (`Patrón 305`).
2. **Leer la licencia de los BYTES**, resolviendo antes la rama por defecto con `ls-remote --symref`
   (`Receta P123-2`).
3. **Ningún cero publicado sin control positivo en la misma corrida** (nominación 3).
4. **Ninguna fila de cabecera ni de ejemplo como dato.** Si hay tres hallazgos reales, van tres filas.
5. **La región va en el `frontmatter` y el país en la prosa**; vocabulario cerrado de cinco valores.
