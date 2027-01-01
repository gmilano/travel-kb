# Marcador — pasada 168 (`travel`) — 2027-01-01

**5 ACIERTO · 1 REFUTADA.** 🔑 **Y como en la 167, el número no es la noticia: la cota REFUTADA
(`168-P1`) produjo el hallazgo metodológico de la pasada, y `168-P4` se cumplió limpiamente para
después demostrar que lo que prometía —desatascar el canal regional— NO ocurre.** El sobre no se
anotó: `git diff 9d91457 HEAD -- compose/predictions_pasada168.md` = vacío.

| Cota | Veredicto | Medición |
|---|---|---|
| `168-P1` — el README como 2.º canal del piso de salud | 🔴 **REFUTADA** | **1 de 50** vs cota ≥ 2. 48 limpias, **1 verdadero** (`ilyankou/passport-index-dataset`) y **1 FALSO** (`AndyQ/NFCPassportReader`) |
| `168-P2` — 2.º canal para los 4 `NO_RESUELVE` | ✅ **ACIERTO** | **4 de 4** clasificados `NO_EXISTE` por `raw` (4 ramas × 6 ficheros) **y** nombre con owner suelto. Ninguno de los dos es `ls-remote` |
| `168-P3` — pre-traducir con el mapa de renombres | ✅ **ACIERTO** | **11 de 12** destinos devuelven fila bien formada vs cota ≥ 10 |
| `168-P4` — términos regionales por limpieza medida | ✅ **ACIERTO** | **3 es · 3 pt · 4 fr** a **0,0 %** vs controles a **52,0 %** y **65,0 %**; re-barrido hecho |
| `168-P5` — guardia de tres estados | ✅ **ACIERTO** | Los **tres** estados con **control positivo REAL**, incluido `ESTADO_CERO_BIEN_FORMADO`, que esta KB nunca había exhibido |
| `168-P6` — descubrimiento con las cuatro condiciones | ✅ **ACIERTO** | **2** repos (`compass-*-flutter` Apache-2.0 85★ · `tara-bot` MIT 64★) vs cota ≥ 2 — **justo en la cota, y ambos del canal GLOBAL** |

## Lo que de verdad se aprendió, y dos de las tres cosas NO eran cotas

1. **🥇🥇🥇 `168-D1` — ESTA KB PUBLICÓ UNA LICENCIA EQUIVOCADA, Y LA CAUSA LLEVABA DECENAS DE PASADAS
   ESCRITA EN SU PROPIO FICHERO.** `repos/foundations.md` decía **AGPL** de `eurocontrol-bada/pybada`;
   `main/LICENCE.txt` (13.826 B) empieza por **`EUROPEAN UNION PUBLIC LICENCE v. 1.2`**. El apéndice
   de compatibilidad de la EUPL enumera GPL/AGPL/LGPL/MPL/EPL y el lector tiene rama `*"gnu affero"*`
   y **ninguna rama EUPL**. 🔴 **`intel/trends.md:21233` ya lo había diagnosticado.** **Lección
   comprada, no aplicada al lector, y esta vez publicada.** **No era una cota: salió de comprobar una
   contradicción entre la API (`EUPL-1.2`) y la fila propia (`AGPL`)** — es decir, **de la única vez
   en esta pasada en que la API de terceros tenía razón y el fichero de la KB no.**
2. **🥇🥇🥇 `168-G2` — TRES NOMINACIONES DE HASTA 25 PASADAS ERAN UN SOLO BLOQUEO DE RED.**
   **17 de 17 hosts ajenos a GitHub: `connect_rejected`, HTTP 403.** Controles: `api.github.com`
   **200**, `raw.githubusercontent.com` **301**. Nominaciones 7(a), 7(b) y `162-G2`: **CERRADAS /
   BLOQUEADAS POR EL ENTORNO**. **Tampoco era una cota**: la nominación 7 pedía *resolver o retirar*,
   y lo que faltaba era **medir la pared en vez de volver a intentar atravesarla**.
3. **🥇🥇 `168-P4` SE CUMPLIÓ Y ACTO SEGUIDO SE DESMINTIÓ A SÍ MISMA.** Los términos limpios existen
   (10 a 0,0 %) y **una segunda palabra desenvenena la primera** (`voyage` 65 % → `agence de voyage`
   **0 %**). **Y re-barrer con ellos dio CERO repositorios nuevos sobre el piso de salud.** El canal
   regional estaba **envenenado Y saturado**. 🔑 **Una cota puede cumplirse y refutar la hipótesis
   por la que se selló.** Las dos altas salieron del canal **global**.

## Defectos

- **`168-D1`** 🥇🥇🥇 Ver arriba. ⇒ `Receta P168-2`: **resolver la familia NOMBRADA EN LA CABECERA
  antes de buscar subcadenas.** Un texto de licencia que **cita otras licencias** rompe cualquier
  clasificador por subcadena **en cualquier orden de ramas**; MPL-2.0 y EPL-2.0 también lo hacen.
- **`168-D2`** 🔴 **MI INSTRUMENTO DE LIMPIEZA ESTUVO MAL DOS VECES, EN DIRECCIONES OPUESTAS.**
  v1 metía el término consultado **dentro** del vocabulario de dominio ⇒ «Gran Turismo» casaba
  `turismo` y se contaba en dominio **por construcción**: `turismo` salió **0,0 %**. v2 se lo
  **retiraba a los resultados** ⇒ *«Sistema de reservas de hotel»* se quedaba sin una palabra de
  evidencia: `hotelaria` salió **93,0 %**. 🔑 **La contaminación de un término NO es medible sin
  NOMBRAR el otro dominio.** **Lo único que lo detectó fueron los dos controles envenenados que la
  167 dejó escritos** — sin ellos, las dos versiones habrían publicado una tabla plausible.
- **`168-D3`** 🔴 **UN BARRIDO DE PROSA NO TIENE NOCIÓN DE SUJETO.** *«**Cocoapods** is no longer
  supported»* marcó como abandonado un proyecto vivo (871★, push 2026-12-11). **1 acierto / 1 fallo
  = 50 % de precisión** ⇒ el segundo canal de `167-D2` **es correcto como idea y no desplegable como
  implementación**. ⇒ `Receta P168-4`, con la lista de sujetos que no son el proyecto.
- **`168-D4`** 🔴 **UN `grep` CIEGO AL SALTO DE LÍNEA DIJO QUE UN MIT NO TENÍA CLÁUSULA DE
  ATRIBUCIÓN.** En el fichero va partida: `…included in all\ncopies…`. **Inverso exacto de `167-D1`**:
  allí el lector vio una **presencia** donde había una **ausencia** (MIT vs MIT-0); aquí vio una
  **ausencia** donde sólo había un salto de línea. **Normalizar con `tr '\n' ' '` SIEMPRE, antes de
  buscar cualquier frase de licencia.** Por poco se publica `tara-bot` como MIT-0.
- **`168-D5`** 🟢 **PREVENIDO, NO PAGADO:** `eol` como **subcadena** casa `Seoul`, `Napoleon`,
  `neolithic`. Se vio **antes** de correr y los términos cortos llevan `\b` obligatorio. **La
  nominación 1 listaba `EOL` sin decir nada de fronteras de palabra.**
- **`168-D6`** 🔧 **«NO ENCONTRADO EN 16 SONDAS» ERA UNA AFIRMACIÓN SOBRE MI CONJETURA, NO SOBRE EL
  REPOSITORIO.** El control positivo se lanzó contra `Jannchie/findtrip` y el slug real es
  `fankcoder/findtrip`. **El control FALLÓ y ésa es la única razón por la que se vio.** 🔑 **Un
  control negativo que pasa no prueba nada si el positivo no pasa a su lado** — `89-D2` de `retail`,
  en versión nueva.
- **`168-D7`** 🔴 **EL INGLÉS TAMBIÉN ESTÁ ENVENENADO.** `airline` devuelve `vim-airline/vim-airline`
  (**17.952★**, una *tabline* de Vim) y `patsonluk/airline` (**un videojuego**, Apache-2.0), **ambos
  sobre el piso de salud**. Esta KB daba el inglés por limpio porque la 167 sólo midió es/fr.
  🔑 **Un repo puede pasar estrellas, fecha, `archived` y lectura de licencia y no ser del vertical.
  La única prueba de dominio es leer la descripción.**

## Huecos

- **`168-G1`** 🔴🔴🔴 **ROTACIÓN ATASCADA, 13.ª PASADA CONSECUTIVA.** `main` de `gmilano/globant-kb`
  sigue en **`8f251eb`** (el **mismo hash** que midió la 167), **3.426 cabezas / 3.424
  `claude/ecstatic-mccarthy-*`**, y `rotation.json` en `main` dice **`{"next": 6}`** con
  `last_updated` **2026-12-28**. **La 169 volverá a hacer `travel`.** **11 industrias llevan ≥ 13
  pasadas sin actualización.** Decisión del dueño: fusionar a `main` o dar permiso de empuje.
- **`168-G2`** 🔴🔴 **Ninguna fuente primaria de regulación alcanzable.** Cerrado como bloqueo de
  entorno. **Corolario: toda afirmación regulatoria de esta KB descansa en fragmentos de buscador,
  y así seguirá.** Marcado una vez; **no re-nominar como búsqueda.**
- **`168-G3`** 🔴 `Jonty/airline-route-data` — **127★**, del dominio, cabecera limpia, **sin
  concesión en 32 sondas**. Es el dato de rutas que piden tres recetas. **No adoptable.**
- **`168-G4`** 🔴 `repos/foundations.md` lista el dataset de pasaportes **muerto** y su **sucesor**,
  adyacentes (filas 21 y 22). **Marcar, no borrar** (regla de `166-G1` / `167-P4`).
- **`168-G5`** 🔴 **Licencia de `gmilano/travel-kb` — 26.ª pasada.** ~2.377 slugs, ~23.000 filas,
  **ninguna concesión**. Decisión del dueño.
- **`168-G6`** 🔧 `manasshete/checkout-auditor`, único destino de renombre con
  `ESTADO_CERO_BIEN_FORMADO`. Cerrar el par 12/12 con los dos canales de `168-P2`. Barato.

## Límites de fuente medidos en esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`,
`archived`, `full_name` **canónico**), `raw.githubusercontent.com` (200), `git ls-remote`,
`WebSearch` (las **8** consultas obligatorias: 4 globales + 4 regionales).
**NO FUNCIONA:** `curl -sI` → **403, 17.ª pasada** (usar `-o /dev/null -w '%{http_code}'`);
`gh api repos/{slug}` → **403**; **cualquier host ajeno a GitHub** → **403 por política de red**
(`168-G2`). El código HTTP de `github.com/{slug}` es **403 constante** y **no separa nada** (`167-D4`).
🔴 **El campo `license` de la API es una afirmación de terceros y esta pasada falló en los dos
sentidos: dijo `null` de repos con MIT legible en el fichero, y `NOASSERTION` tanto de la PolyForm
Noncommercial como de un MIT que no supo casar. `NOASSERTION` NO distingue «licencia rara» de «fallo
del clasificador ajeno».** 🟢 **Y una vez tuvo razón contra la KB: `EUPL-1.2` en `pybada`.**

## Serie de ruido

Cabeza real leída **en los ficheros**: **`#268`** (la 167 consumió `#261`–`#268`). El campo
`noise_series_by_industry.travel` de `rotation.json` lee **`23`** ⇒ **245 ids por debajo**:
**quinta industria que cae en la trampa** tras `gaming`, `enterprise`, `media` y `retail`.
**Publicado `#271`–`#278`**, uno por fichero de contenido. `#269`–`#270` saltados a propósito:
`#270` es un **número de *issue*** en `agents/top.md:3961`, no un id de ruido — **no es colisión, y
aun así el bloque elegido no contiene ningún token `#NNN` de ninguna clase**, para que el barrido
barato siga siendo inequívoco en la 169. Negativo nuevo de esta pasada: `#58317` → 0.

---
*Medido después del sobre. Sobre en `compose/predictions_pasada168.md`, sin anotar.*
