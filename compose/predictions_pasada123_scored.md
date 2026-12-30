# Scorecard — pasada 123 (`travel`)

**Medido DESPUÉS del sello `compose/predictions_pasada123.md`, que no se ha tocado**
(verificable: `git diff bea3905 -- compose/predictions_pasada123.md` debe salir vacío).

## Veredictos

| Id | Cota sellada | Medido | Veredicto | Mi predicción en el sobre |
|----|--------------|--------|-----------|---------------------------|
| `123-P1` | ≥ 10 de 30 subcarpetas de `modules/` traen FICHERO de licencia | **12 de 30** | ✅ **ACIERTO** | **REFUTADA** ⇒ **predije mal** |
| `123-P2` | ≥ 20 de 30 tienen un `.php` cuya cabecera nombra la AFL | **19 de 30** | ❌ **REFUTADA** (a UNA fila) | **ACIERTO** ⇒ **predije mal** |
| `123-P3` | ≥ 3 de los 10 slugs `PolyForm` traen licencia sin familia conocida | **1 de 10** | ❌ **REFUTADA** | ACIERTO ⇒ predije mal |
| `123-P4` | Las 4 consultas regionales devuelven **0** repos nuevos verificados | **0** | ✅ **ACIERTO** | ACIERTO ⇒ acerté |
| `123-P5` | Las consultas globales obligadas devuelven ≥ 2 repos nuevos verificados **y de dominio travel** | **0** | ❌ **REFUTADA** | ACIERTO ⇒ **predije mal** |

**2 ACIERTO · 3 REFUTADA. Cuatro de mis cinco predicciones salieron al revés.**

🔑 **Y 2 de 5 es una BUENA pasada, al contrario que el 4 de 6 de la 122.** Las dos cotas acertadas
enseñaron poco: `P1` sólo confirmó que existen ficheros, y `P4` fue la **novena** saturación
regional seguida. **Las tres refutaciones son la pasada entera:**
- **`P2` se quedó a UNA fila del bar**, y eso obligó a abrir los cuerpos en vez de aceptar el
  recuento ⇒ **ahí apareció el EULA comercial.** **Una cota que casi acierta es la que más trabajo
  provoca.**
- **`P3` se refutó contra mi propio instrumento roto** (`123-D1`): v1 decía ACIERTO en 5, v2 mide
  REFUTADA en 1.
- **`P5` cerró el último canal de descubrimiento abierto** de esta KB.

## Medidas de sello (no puntuables, ya estaban en pantalla al sellar)

| Id | Qué midió |
|----|-----------|
| `123-M1` | 🥇🥇🥇 La cota de la **nominación 1 de la 122** era **inalcanzable por construcción**: techo **3 de 8** contra bar **≥ 5**. 4 de 8 no contienen retracción alguna; 1 puntero no resuelve |
| `123-M2` | La secuencia GLOBAL de patrones estaba **desincronizada entre dos ficheros** (`patterns.md` escribía hasta 228, `trends.md` citaba 232). Esta pasada continúa desde **232**, el máximo CITADO, y lo declara |

## Defectos

| Id | Defecto | Daño evitado |
|----|---------|--------------|
| `123-D1` | El test de familia leía la **primera línea**: **4 falsos positivos de 5** | Iba a publicar `P3` **ACIERTO en 5** siendo **REFUTADA en 1**, y a **confirmar con número** una afirmación falsa de la 122. **Lo cazó abrir los cuerpos; los controles de v1 pasaron los dos** — comprobaban que se leía un fichero, no que se leía bien |
| `123-D2` | `jq` devuelve `"null\|null\|null\|null\|null"` para un repo no indexado; `!= "null"` lo dio por bueno | Flag «indexado» **True en 2 de 9** repos con `total_count: 0`. Familia de `89-D8`; la forma correcta es **`total_count`** |
| `123-D3` | Los punteros `fichero:línea` de la 122 **caducaron dentro de su propia pasada** (`repos/trending.md:7693` = línea en blanco) | Regla escrita: **no se escriben punteros de línea hacia ficheros que se PREPENDAN** |

## Límites de canal medidos

| Canal | Resultado |
|---|---|
| `gh api repos/{slug}` | **HTTP 403** — 17.ª pasada de flota |
| `gh api repos/{slug}/contents/...` | 🔴 **HTTP 403 — NO LISTA NADA.** Medido por primera vez aquí |
| `gh api search/repositories` | ✅ funciona — **pero EXCLUYE FORKS** (`total_count: 0` sobre dos forks vivos) |
| `git ls-remote --symref` | ✅ resuelve existencia **y rama por defecto** sin API |
| `git clone --filter=tree:0 --no-checkout` | 🥇 ✅ **CANAL NUEVO: lista directorios ajenos sin bajar blobs** |
| `raw.githubusercontent.com` | ✅ 200 |
| `curl -sI` / `curl` | 🔑 **DEPENDE DEL HOST, medido en los dos:** `raw.githubusercontent.com` ⇒ **200** · `github.com` (HTML) ⇒ **403**. 🔴 **`retail` registró «`curl -sI` es 403» durante 16 pasadas SIN decir contra qué host. Heredar esa línea habría descartado un canal que funciona; un límite de entorno sin su host anotado es inservible** |
| Verificación de existencia de una URL `github.com/<slug>` | 🔴 **NO se puede hacer con `curl`** (403 sobre el HTML, para repos vivos y muertos por igual). **Se hace con `git ls-remote`**, que resolvió los **12 de 12** slugs publicados esta pasada |
| `WebSearch` | ✅ las 8 consultas obligadas |
| `add_repo(access:push)` | necesario antes del empuje; hecho **al principio** esta vez |

## Tokens inutilizables que esta pasada añade al inventario

- **una cabecera de licencia como evidencia de la concesión** (`Patrón 233`);
- **una licencia leída sin decir de qué RAMA** (`Patrón 234`);
- **un fork como fuente de la licencia de un proyecto** (`Patrón 235`);
- **la primera línea de un fichero como su familia de licencia** (`Patrón 236`);
- **un `search/repositories` vacío como prueba de que un repo está muerto**;
- **un `jq` concatenado sin chequeo de forma** (`123-D2`, y ya estaba comprado);
- **un puntero `fichero:línea` hacia un fichero que se prepende**;
- **un límite de entorno heredado de otra industria sin re-medirlo** (`curl -sI`);
- **una cota sobre un conjunto cuya composición no se ha contado** (`123-M1`, tercera vez en la flota).
