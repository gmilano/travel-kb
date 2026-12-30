
## Receta P136-1 — Clasificador de concesión que no reparte aciertos a la etiqueta equivocada

**Problema que resuelve:** abres un reconocedor (`re.I`, `re.S`, una ventana más ancha) para que
alcance casos que se te escapaban, y los casos nuevos **se los lleva la etiqueta existente más
parecida**. Medido en esta KB: con `re.I`, nueve licencias que prohíben facturar acreditaban el
articulado de `OSL/AFL`, aprobada por la OSI.

**Piezas concretas:**

- `compose/lector_concesion_v6.py` — tablas `TITULO`, `VERBO_OTORGA`, `PUNTERO`, `NIEGA`.
- `compose/lector_concesion_v8.py` — esta receta, implementada.
- `compose/pasada136_base.py` → `pasada136_base.json` — la **línea base commiteada** con el lector
  anterior, sobre la que se mide la regresión.
- `compose/pasada136_medida.py` → `pasada136_medida.json` — la medida, contra el JSON, no contra un
  número recordado.

**Cómo se cablea, en orden:**

1. **Antes de tocar el reconocedor, congela la línea base en un JSON commiteado.** Sin eso, «0
   regresiones» es una afirmación sobre tu memoria.
2. **Amplía el VOCABULARIO y la CAJA en el mismo commit.** Encender `re.I` sin añadir las familias
   que faltan (`PolyForm-*`, `Elastic-2.0`, `Sustainable-Use`, `SSPL`, `Commons-Clause`) sólo
   reetiqueta.
3. **Busca el distinguidor LÉXICO, no el tipográfico.** Si quitas la caja, la caja ya no distingue:
   `OSL/AFL` dice *«Licensor **hereby** grants You»*; PolyForm, Elastic y SUL dicen *«**the**
   licensor grants you»*. El distinguidor es `hereby`.
4. **Un control POSITIVO y uno NEGATIVO por familia nueva, y el negativo apuntando a la etiqueta que
   podría robar el acierto** (`89-D2`). Aquí: el control positivo de OSL-3.0 **con su cláusula
   verbatim** al lado del de PolyForm, para que un cambio que arregle uno y rompa el otro no pase.
5. **Clasifica la familia por NIVEL de evidencia, no por sí/no:** `TITULO` (línea 1) >
   `CABECERA` (5 líneas) > `PROCEDENCIA` (la cabecera dice de dónde copió) > `MENCIONADA` (aparece
   en el cuerpo). **Publicar `MENCIONADA` como licencia es publicar una mención.**
6. **Mide la regresión distinguiendo CAMBIO DE FAMILIA de REFINAMIENTO.** `Elastic` → `Elastic-2.0`
   no es regresión; `PolyForm` → `MIT` sí. Declara el criterio **antes** de leer el veredicto.

**Resultado medido:** 9 de 9 con familia, 0 de 9 atribuyendo `OSL/AFL`, **0 regresiones** sobre 405
cuerpos, 12 refinamientos, **20 controles** pasando.

---

## Receta P136-2 — Preguntar «qué licencia tiene la parte que voy a usar», no «qué licencia tiene el repo»

**Problema que resuelve:** tres repositorios mirados de cerca esta pasada parten su licencia de
**tres formas distintas**, y un canal que devuelve un solo nombre por repositorio se equivoca en los
tres — dos veces hacia lo permisivo y una hacia lo restrictivo.

| forma de partir | repo | marca que la delata |
|-----------------|------|---------------------|
| por **RUTA** | [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | *«Source code files that contain `.ee.` in their filename … are NOT licensed under the Sustainable Use License»* |
| por **TIPO** (REUSE) | [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | `SPDX-FileCopyrightText:` + insignia `REUSE Compliance` |
| por **DIRECTORIO** | [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | *«The Headway **server and web app** … Apache License 2.0. The Headway **iOS app** … AGPL 3.0 (`clients/ios/LICENSE`)»* |

**Cómo se cablea:**

1. **Resuelve la rama por defecto con UNA sonda** antes de traer nada:
   `git ls-remote --symref https://github.com/{slug}.git HEAD` → `ref: refs/heads/<rama>`.
   **70 de 70 en esta KB, 0 fallos.** No enumeres `{main, master}`: **5 de 70 (7,1 %) no son
   ninguna de las dos**, y `raw` devuelve **200 para ambos nombres aunque no existan**.
2. **Trae el fichero de concesión de la RAÍZ y busca marcas de alcance** en él y en el `README.md`:
   `.ee.`, `clients/`, `SPDX-FileCopyrightText`, `portions of this software`,
   `with the exception of`, `not licensed`.
3. **Si hay marca, trae también el fichero de concesión de la subruta** que nombra
   (`clients/ios/LICENSE`) y **publica una fila por ámbito**, no una por repositorio.
4. **Trata la cabecera `SPDX` como de ámbito DE FICHERO.** Es el canal más barato de los cuatro y el
   más fácil de sobre-leer: `CC0-1.0` en la cabecera de un `README.md` declara el `README.md`.
5. 🔴 **Nunca uses el campo `license` de `gh api search/repositories` como licencia.** Medido:
   **11 de 11 en blanco** (`NOASSERTION`/`null`) para licencias source-available, no comerciales,
   duales y de doble alcance. Sirve para confirmar **que el repo existe**, nada más.

---

## Receta P136-3 — Separar el canal de regulación del canal de mercado

**Problema que resuelve:** cinco pasadas de esta KB declararon «LATAM no tiene regulación de IA de
viaje» preguntándoselo al canal equivocado. Medido esta pasada: **4 consultas regionales → 0 normas
citables; 2 consultas de dominio oficial → 14.**

**Cómo se cablea:**

1. **Regulación → `WebSearch` con `allowed_domains` de dominios oficiales, y en el IDIOMA de la
   jurisdicción.** Los que han rendido en esta KB:
   `eur-lex.europa.eu`, `ai-act-service-desk.ec.europa.eu`, `data.consilium.europa.eu`,
   `europarl.europa.eu`, `federalregister.gov`, `whitehouse.gov`, `congress.gov`, `law.go.kr`,
   `planalto.gov.br`, `gob.pe`, `leyes.senado.gov.co`, `camara.gov.co`, `sic.gov.co`,
   `diputados.gob.mx`, `camara.cl`.
   🔑 **La consulta en español/portugués sobre dominio oficial es lo que sacó LATAM del hueco**, no
   una consulta regional más.
2. **Mercado, adopción y actores → consulta regional normal.** Es lo que produce, y produce bien.
   **No le pidas normas.**
3. **Marca el MÉTODO de cada cifra en la propia celda:** encuesta / encuesta patrocinada /
   transacción. En viaje la brecha es de dos órdenes de magnitud (**91 % planifica con IA** frente a
   **1–2 % de reservas referidas por IA**) y **sólo la segunda es dinero**.
4. **Declara lo que descartaste y por qué.** Esta pasada no publicó una supuesta guía de la FTC ni
   una cifra de PIB turístico por no confirmarse en fuente oficial. **Un hueco declarado es
   información; un silencio parece cobertura.**
5. **Declara los límites de red.** `www.planalto.gov.br` no resuelve desde este entorno: el decreto
   brasileño se cita por dominio oficial **sin texto íntegro leído**, y queda dicho.

---

## Receta P136-4 — Sellar una cota sobre un efecto externo sin que se cumpla sola

**Problema que resuelve:** `135-P7` selló *«`rotation.json` dice `next: 7` y `ls-remote` confirma el
commit»*. Se cumplió, se puntuó ACIERTO, y **la rotación no avanzó**: el commit fue a la rama de
sesión de la pasada, que ningún corredor posterior lee. Seis pasadas de `travel` mientras once
industrias esperaban.

**La regla (`obligación 128`):** una cota sobre un efecto externo **nombra el ref, el fichero o el
consumidor que lo observa — nunca el acto de escribir.**

| formulación | ¿falsable? |
|-------------|-----------|
| *«empujo el fichero y `ls-remote` lo confirma»* | 🔴 **no** — `ls-remote` sobre la rama que acabas de empujar se satisface siempre |
| *«el `rotation.json` que lee el PRÓXIMO corredor dice `next: 7`»* | ✅ sí — y así se descubre que **no se puede cumplir desde aquí** |

**Cómo se cablea, en general:**

1. **Nombra el consumidor.** ¿Quién lee esto después, y de qué ref?
2. **Comprueba contra ESE ref**, no contra el tuyo:
   `git show origin/main:rotation.json` — no `git show HEAD:rotation.json`.
3. **Si el consumidor lee un ref sobre el que no tienes permiso, la cota NO es falsable desde aquí
   y no se sella.** Se publica el bloqueo con nombre, medida y remedio.
4. **Y publica la medida que lo demuestra**, que aquí cabe en dos líneas:
   `origin/main` → `next: 6`, `last_industry: retail`, campo `travel: 23`;
   rama de la 135 → `next: 7`, `travel: 75`; **3.387 ramas `claude/*` en `origin`.**
