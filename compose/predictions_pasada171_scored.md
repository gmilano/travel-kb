# Marcador — pasada 171 (`travel`) — 2027-01-01

Commit propio, posterior al de contenido. El sobre `compose/predictions_pasada171.md` **no fue
anotado** (verificado: `git diff 21470f8 HEAD -- compose/predictions_pasada171.md` = vacío).

## Resultado: **3 ACIERTO — 3 REFUTADA**

| Id | Predicción | Cota sellada | Medido | Veredicto |
|---|---|---|---|---|
| `171-P1` | Umbral de posición de 400 B sobre filas 201–400 | precisión ≥ 80 % sobre ≥ 3 disparos | **3 disparos, 3 aciertos = 100 %** | ✅ **ACIERTO** |
| `171-P2` | Las fechas absolutas de último push se pudren | ≥ 3 filas con > 6 meses de retraso | **1 de 135 re-medidas** (0,7 %) | ❌ **REFUTADA** |
| `171-P3` | El manifiesto contradice lo publicado | ≥ 2 filas contradichas | **0 de 35 comparables** | ❌ **REFUTADA** |
| `171-P4` | Las consultas en español/portugués abren regiones | ≥ 2 regiones con material que el inglés no dio | **LATAM y EMEA** | ✅ **ACIERTO** |
| `171-P5` | Regulación APAC país por país | ≥ 2 países con instrumento nombrado y fechado | **5 de 5** | ✅ **ACIERTO** |
| `171-P6` | El canal global sigue descubriendo | ≥ 2 repos nuevos con concesión leída | **1** (19 de 20 ya en censo) | ❌ **REFUTADA** |

🔑 **3 de 6 no es el número que importa.** Las tres refutaciones enseñan más que los tres aciertos:
`P2` muestra que una columna que se creía podrida está sana al 99,3 %; `P3` encuentra el hallazgo en
las filas que su propio comparador aprobó; `P6` cierra el último canal de descubrimiento que quedaba
vivo. **Y el ACIERTO de `P1` estuvo a un `422` de publicarse como refutación.**

## Condiciones de `171-P1`, verificadas antes de leer el veredicto

- Umbral **sin tocar**: `md5(posicion171.sh) == md5(p170-sujeto/posicion170.sh) == 83d2ec67dbbc8b9d26aade1658207fba`.
- Los 400 B **no están en el script**: se aplican al leer `offset_primera`, así que el script no pudo
  ajustarse a los resultados.
- Rebanada **disjunta**: `comm -12` entre `filas200.txt` (población de la 170) y
  `poblacion_201_400.txt` = **0 líneas**.
- `ilyankou/passport-index-dataset` **excluido** del denominador nuevo (además cae en las filas 1–200).
- Clase **ciega** para el instrumento: `entrada_pos.tsv` se construyó con `?` en la columna de clase.

## Defectos de esta pasada

| Id | Defecto | Consecuencia |
|---|---|---|
| `171-D1` | 🔴🔴 Un `422` comparado contra `"true"` se contó como **`archived=false`** | La matriz imprimió **`precision=66.7%`** sobre una predicción que vale **100 %**. **Habría REFUTADO un ACIERTO.** Inverso de `89-D8` de `retail`, y peor: **un negativo falso se parece a un dato** |
| `171-D2` | 🔴 La corrección de la 170 («se marca, no se borra») se escribió **en prosa, al final de otro fichero** | Dos celdas siguen diciendo `2025-04-02` sin marca, y la 170 **sólo nombró una de las dos** |
| `171-D3` | El parser de manifiestos dejó artefactos (`MIT"`, `Apache-2.0"`) y devolvió la palabra literal `LICENSE` | Un `license = { file = "LICENSE" }` **apunta** a un fichero, no declara un id |
| `171-D4` | 🥇 Contar valores registrados distintos como «contradicciones internas» | De 20, los dos abiertos eran **una corrección ya hecha** y **una cardinalidad real de ficheros**. En append-only eso mide **historia, no error** |
| `171-D5` | El muestreo de `P2` ordenó por fecha registrada | Concentró la masa en filas muertas (retraso 0) y recientes; **el control positivo estaba en el corpus y no en la muestra**, y `0 de 41` se leyó como refutación limpia |
| `171-D6` | `git ls-remote` sobre un slug inexistente **pide usuario** en vez de dar 404 | `TuniuCorp/AIGCAgents` (no existe) vs `tuniucorp/aigc-agents` (real). Un script que lo lea como fallo de auth convierte una errata en un corte de entorno |

## Huecos

- `171-G1` 🔴🔴🔴 **Rotación atascada, 16.ª pasada** — y **el diagnóstico de las pasadas 167–170
  estaba contra la referencia equivocada**: `origin/main` es `3c12ca5`, no `8f251eb` (que es la
  cabeza de la rama de ingesta, 3 commits por delante). El hecho es cierto por otra vía
  (`rotation.json` en `main`: `{"next": 6, "last_industry": "retail"}`; 3.427 de 3.429 cabezas son
  `claude/ecstatic-mccarthy-*`). **Decisión del dueño.**
- `171-G2` El umbral de 400 B es **vacuo** para READMEs más cortos que la ventana (`ropensci/citesdb`:
  356 B, disparo al 81,2 % del documento).
- `171-G3` El `422` tiene **≥ 2 causas**: renombre (HEAD idéntico `b0ef366f` en
  `craveup-oss/openregulars` ≡ `opensource-loyalty`) **y otra** (`ropensci/citesdb`: mismo slug,
  existe, `raw` 200, `ls-remote` responde).
- `171-G4` 🔴 **La licencia de `gmilano/travel-kb`, 29.ª pasada.** ~2.157 slugs, ~23.000 filas, sin
  concesión de ningún tipo.

## Límites de fuente, re-medidos

- `gh api search/repositories` **funciona** (`pushed_at`, `stargazers_count`, `license.spdx_id`,
  `archived`) — **y devuelve `422` para repositorios que existen**.
- `raw.githubusercontent.com` **200**. `git ls-remote` **funciona** (y pide usuario si no existe).
- `curl -sI` sigue dando **403** — **17.ª pasada**; usar `curl -s -o /dev/null -w '%{http_code}'`.
- `github.com/<slug>` por `curl` da **403** desde este entorno: **no sirve para verificar existencia**.
- `gmilano/travel-kb` necesitó `add_repo(access:push)` antes del clon y del empuje.
- `WebSearch`: **17 consultas** (8 obligatorias + 5 nacionales de APAC + 4 en español/portugués).

---

## 🔴🔴🔴 CORRECCIÓN al `171-G1` de este mismo marcador

**El `171-G1` de arriba está equivocado y se corrige aquí sin borrarlo.**

Afirmaba que *«`origin/main` es `3c12ca5`, no `8f251eb`»* y que las pasadas 167–170 habían citado la
referencia equivocada. **Medido con `git ls-remote origin refs/heads/main`: `main` ES `8f251eb`.
Las pasadas 167–170 tenían razón.**

**Causa:** se usó `git rev-parse origin/main`, que devuelve la **referencia de seguimiento guardada
en el clon** y no consulta el remoto. El clon de esta sesión la tenía **tres commits rancia**;
`git fetch origin main` la movió `3c12ca5..8f251eb`. Y como `3c12ca5` **es** ancestro de `8f251eb`,
la historia encajaba y la conclusión parecía sólida.

⇒ **`171-D7` — y es el defecto más caro de la pasada**, porque no produjo un número malo sino una
**acusación falsa contra cuatro pasadas que acertaron**. Misma clase que `171-D1`: tomar la salida de
un canal sin comprobar si el canal respondió. 🔴 **Agravante: `compose/predictions_pasada147_scored.md:7`
ya verificaba los empujes con `git ls-remote origin refs/heads/main` — el canal correcto estaba
documentado en este mismo repositorio desde hace 24 pasadas.**

**Lo que sigue en pie de `171-G1`:** la rotación está atascada. `rotation.json` en `main` sigue en
`{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`; `travel` lleva **16 pasadas
consecutivas**; hay **3.427 cabezas `claude/ecstatic-mccarthy-*` de 3.429**; **11 industrias sin una
sola actualización.** **Decisión del dueño: fusionar a `main` o dar permiso de empuje a `main`.**

**Marcador revisado de defectos: 7** (`171-D1` … `171-D7`). El marcador de predicciones
(**3 ACIERTO / 3 REFUTADA**) **no cambia**: ninguna de las seis predicciones dependía del hash de `main`.
