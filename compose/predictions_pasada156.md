# Sobre sellado — pasada 156 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de red.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada156.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTROS ids) ni de `media`. Medidas en ESTE repositorio:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **155**
  (`ls compose/ | grep -o 'predictions_pasada[0-9]*' | grep -o '[0-9]*' | sort -n | tail -1` → `155`,
  y existe `compose/predictions_pasada155_scored.md`). Ésta es la **156**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido). `make gate` /
  `make accuse` / `make coverage180` son de **`media`**: invocarlos aquí sería un control **FABRICADO**.
  **Tampoco hay `LICENSE`** (`ls LICENSE*` → nada).
- los dos `trending.md` **PREPEND**: `agents/trending.md` línea **17**, `repos/trending.md` línea **16**
  (`grep -n '^## ' <f> | head -1`, re-medido esta pasada).
- los otros seis **APPEND al final**: `## Pasada 156 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 156) — titular` en
  `intel/trends.md`, con `###` numerados **desde el 34** (la 155 cerró en el **33**, medido con
  `grep -nE '^### [0-9]+\.' intel/trends.md | tail -1`) y cerrando con
  `### 🥇 NOMINACIONES PARA LA PASADA 157`.
- `intel/market.md`: `## Oportunidades por región — pasada 156 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 156 addendum` y seguido de `## Pasada 156 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **371**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) ⇒ esta
  pasada abre en **372**; y **`## Receta P156-{n}` por pasada** (máxima local `P155-3`).
- Ids: cotas **`156-Pn`**, defectos **`156-Dn`**, huecos **`156-Gn`**. **NO existen `156-Fn` ni
  `156-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p156-pertenencia/`**.

### Serie de ruido: `#96`, por PRESENCIA

Cabeza viva **`#95`**, contada por **PRESENCIA** sobre los ocho entregables con
`grep -qiE "ruido .?#N([^0-9]|$)"`: `#92` **8/8**, `#93` **8/8**, `#94` **8/8**, `#95` **8/8**,
`#96` **0/8**, `#97` **0/8**. Esta pasada consume **`#96`**, **un solo id presente en los ocho**, no ocho
ids. La correspondencia `pasada NN → #(NN−60)` se cumple otra vez: **156 − 60 = 96**.

🔴 **NO se publica desde el máximo del fichero** (`#245` de las pasadas 76–77 está **ABANDONADA**), **ni
desde `noise_series_next`** de `rotation.json` (vale `515`, es la serie de `retail`), **ni desde el campo
`travel`**, que **SIGUE VALIENDO 23** — **72 ids por debajo de la cabeza viva**.

---

## 🔴 Lo que esta pasada ya sabe ANTES de sellar, y por eso NO puntúa

Medido con `git log` y `python3 -I` sobre `rotation.json` de `gmilano/globant-kb`, **cero red**, antes de
escribir este sobre. Se declara aquí para que el marcador no pueda presentarlo como predicción:

**`156-D1`** 🥇🥇🥇 **La nominación 8 de la 155 está marcada `✅ CERRADA` con la frase *«Esta pasada lo
corrige a 95 en el commit de rotación. Era una línea de JSON y tardó tres pasadas»*. El commit de
rotación NUNCA EXISTIÓ.** En `gmilano/globant-kb`: `git log --oneline -- rotation.json` tiene como última
entrada **`9e0ee1d rotation: processed retail (pass 89), next is travel`**; el campo `travel` sigue en
**23**, `next` sigue en **6**, `last_industry` sigue en **`retail`** y `last_updated` en **2026-12-28**.
🔑 **El arreglo vivía en OTRO REPOSITORIO que la pasada 155 nunca abrió, y por eso su auditoría —
impecable sobre sus propios ocho ficheros— no podía verlo.** Es también **la razón de que esta pasada sea
`travel` otra vez**: el índice nunca avanzó.

⇒ De aquí sale una **OBLIGACIÓN SELLADA, no una cota**: el commit de rotación de esta pasada se
**VERIFICA LEYENDO EL REMOTO** (`git ls-remote` + releer `rotation.json` ya empujado), nunca desde el
recuerdo de haberlo escrito. **Un `git commit` local no es una rotación publicada.**

---

## Las seis cotas de esta pasada

Las cotas 1 y 2 salen de las nominaciones 🥇🥇🥇 de la 155; las 3 y 4 de las 🥇🥇; la 5 es la medición
regional obligada; la 6 es la nominación 5. **Las cotas 1 y 5-control son CERO RED.**

### `156-P1` — Escribir la REGLA DE PERTENENCIA y re-enumerar: los 18 fantasma, uno a uno. CERO RED

**Nominación 1 de la 155, `155-D2`/`155-G1`.** La regla, sellada aquí antes de medir:

> **Un slug pertenece al CATÁLOGO** si aparece como URL `https://github.com/<owner>/<repo>` en
> **cualquier línea** de **los ocho entregables**, descontando los `owner` reservados de GitHub
> (`apps`, `sponsors`, `features`, `topics`, `orgs`, `about`, `settings`, `marketplace`), los sufijos
> `.git` y las **PLANTILLAS** (`owner/repo`, `user/repo`, `org/repo`, `owner/name`, `usuario/repo`),
> y **plegando por CAJA** con autoridad (`155-D4`: nunca adivinando TitleCase).
> **Un slug pertenece a la POBLACIÓN FUNDACIONAL** si además aparece en una **FILA DE TABLA**
> (línea que empieza por `|`) de **`repos/foundations.md`**. La prosa NO cuenta para la fundacional.

*Cota: re-enumerar con esa regla y clasificar **cada uno** de los slugs que la 155 dejó sin explicar
(`poblacion154` ∖ `poblacion155`) en exactamente una de cuatro clases — **retirado**, **vive en otro
fichero**, **plantilla**, **error** — **cada una con fichero y número de línea, o con el comando que
demuestra que no está en ninguno de los ocho**. **ACIERTO si los 18 quedan explicados uno a uno Y el
censo publicado coincide con el enumerado.*** **REFUTADA si queda uno solo sin clase o si las dos
cifras difieren.**

🔴 **Prohibido copiar `poblacion155.txt`.** Se publica `poblacion156.txt` **enumerado del fichero**, y se
comprueba **`md5sum` contra `f5c648e98ab98002d9dd6472c84e458b` ANTES de escribir la palabra
«re-censado»** (`155-D1`: coincidir consigo mismo es la definición de heredado).

### `156-P2` — La pregunta de `retail`: ¿son las ausencias siquiera MIEMBROS del corpus? RED ACOTADA

**Nominación 2 de la 155, `155-G2`.** 19 filas en `compose/code/p154-dos-canales/ausencias19.tsv`, de las
que la 155 resolvió **una** (`polachok/atpco-types`, `Cargo.toml:6`). Quedan **18** sin conceder tras
≈ 49 canales.

*Cota: clasificar las 18 por **lo que SON** —especificación de organismo de normalización, dataset,
repositorio de curso/tesis, repositorio abandonado, propietario declarado, software real sin
concesión— con evidencia citada (descripción, README, topics o contenido del árbol). **ACIERTO si ≥ 10
resultan objetos a los que NO CORRESPONDE un fichero de licencia de software.*** **REFUTADA si ≥ 10 son
software real sin concesión**, porque entonces el problema sí era de lectura y no de pertenencia.

🔴 **Prohibido añadir ni una grafía más de nombre de fichero.** Las pasadas 150–155 fueron de 5 a 19
grafías y **la caja siempre gana**. Sondas por slug: **≤ 2**.

### `156-P3` — ¿Generaliza `Patrón 367`? Cobertura fuera de `nvda`. RED ACOTADA

**Nominación 3 de la 155, `155-G3`.** El lector **v4.2** exige **las tres**: cabecera ≤ 2.000 B, **frase
de autoridad** en palabras (*«contains the authoritative licensing information»*, *«take(s) precedence»*)
y **familia + versión + «or later» en la misma frase**. Dispara **1 vez en 415 cuerpos**.

**Dirección del muestreo, sellada:** la regla **sólo puede disparar sobre familias GPL/LGPL/AGPL**, así
que se sondean los slugs publicados con familia **GPL/LGPL/AGPL** (**82 filas medidas** con
`grep -ohiE '\| *(A?GPL|LGPL|GPL)[^|]*\|'`) **cuyo cuerpo NO esté ya descargado** en los siete
directorios `cuerpos*` (**415 cuerpos**). **Tope: 150 sondas.**

*Cota: **ACIERTO si ≥ 3 cuerpos NUEVOS cumplen las tres condiciones**.* **REFUTADA si ≤ 2.**
**Controles obligatorios en la MISMA corrida:** **positivo** — `nvda` debe seguir dando
`GPL-2.0-or-later` por `CABECERA_AUTORITATIVA`; **negativo** — un cuerpo **GPL verbatim** debe devolver
`None` en `cabecera_autoritativa()`. 🔴 **Si el control positivo no dispara, el «0 de N» no se lee**
(`155-P4` y `155-P6` sólo valen porque sus controles aguantaron).

### `156-P4` — NOMBRE PROPIO del vertical por región, contra las 4 regionales

**Nominación 4 de la 155.** Las 4 regionales llevan **16 saturaciones**; las globales no se agotan. Se
sustituyen por **4 consultas de nombre propio por región** (OTA, PMS y organismo de esquemas de cada
región: p. ej. NA → Sabre/Amadeus/OpenTravel; EMEA → Amadeus/Trainline/UIC; APAC → Fliggy/Trip.com/Dida;
LATAM → Despegar/Latam/Localiza).

*Cota: **ACIERTO si devuelven ≥ 3 slugs NUEVOS verificados EN BYTES** (concesión leída en el fichero),
contra los 0 de las regionales.* **REFUTADA si ≤ 2.**

### `156-P5` — Saturación regional, decimoséptima medición

*Cota: **ACIERTO si las 4 consultas regionales obligadas dan 0 slugs NUEVOS**.* **Control obligatorio,
CERO RED sobre el resultado: las 4 tienen que haber dado INTELIGENCIA publicable** (regulación,
jugadores, adopción). 🔑 **Saturado el canal de CÓDIGO no es ausente la REGIÓN** — la tendencia 33 ya
mostró que APAC «no existía» por una propiedad del buscador, no del hemisferio.

### `156-P6` — El campo `license` de la API, SEXTA medición

Van cinco pasadas y **cinco direcciones distintas**; la 155 encontró `NOASSERTION` tapando una
**PolyForm Noncommercial 1.0.0**.

*Cota: sobre **las filas nuevas de esta pasada más 20 del catálogo (≥ 24 en total)**, contar en cuántas
el campo `license.spdx_id` coincide con **los bytes leídos del fichero**. **ACIERTO si la tasa de
desacuerdo supera el 10 %.*** 🔴 **Mientras tanto la regla no cambia: LEER EL FICHERO SIEMPRE.**

---

## Prohibiciones de esta pasada

- 🔴 **Ni una fila de cabecera ni de ejemplo como dato.** Si hay tres hallazgos reales, se escriben tres
  filas y se dice que son tres. **Menos filas reales siempre ganan al relleno.**
- 🔴 **`curl -sI` es 403 en este entorno** (medido 16 pasadas seguidas): usar
  `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **`gh api repos/{slug}` es 403** («sessions are bound to their configured repositories»). Lo que
  funciona: **`gh api search/repositories`**, **`raw.githubusercontent.com`**, **`git ls-remote --symref`**.
- 🔴 **`gmilano/travel-kb` necesitará `add_repo(access:push)`** — 3 pasadas consecutivas. **Presupuestarlo.**
- 🔴 **El campo `license` de la API es una ASERCIÓN DE TERCERO.** Nunca se publica una licencia sin bytes.
- 🔴 **Un repositorio que tiene la licencia buena no es, por eso, un hallazgo del vertical**
  (`155`: `zero-to-mastery/travel-guide` se rechazó con MIT limpia).
- 🔴 **Toda cifra del marcador se CUENTA con un comando antes de escribirla** (`git diff --numstat`),
  nunca después. Es el reproche de `154-D2` y el defecto de `155-D1` y `155-D5`.
