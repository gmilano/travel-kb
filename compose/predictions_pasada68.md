# Sobre sellado — pasada 68 (travel)

**Sellado 2026-12-14T16:36Z, ANTES de la primera llamada a `WebSearch` y ANTES de la primera a
`search/code` y `search/repositories`.** Copia fuera del repositorio verificada byte-idéntica con `cmp`.

## Encargo heredado de la pasada 67

🎯 **La LEY nominada, no el ejemplo:** *un emisor que **RETIRA o CORRIGE** un valor ya publicado, y N
consumidores que siguen a ese emisor con distinto retraso — ¿la RETIRADA se propaga igual de rápido que el
ALTA, o las bajas se quedan atrás?*

- **(H1)** altas y bajas se propagan a la misma velocidad ⇒ el retraso es **un solo número por fichero**.
- **(H2)** las BAJAS van sistemáticamente más lentas ⇒ lo vendible es una **auditoría de CLAVES ZOMBI**.
- **(H3)** la asimetría depende del **MECANISMO de copia** (fichero entero frente a merge selectivo).

## Corpus elegido, y por qué NO es el de la pasada 67

**Emisor: [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data).**
El ⛔ de la 67 cierra **OPTD** (datado por contenido y reparto altas/bajas del corte `HEAD` vs 2024-06-20).
Se honra la ley y se cambia el ejemplo: **otro emisor, otro dato, otra licencia, y por primera vez un emisor
con VOLCADO DIARIO** — 1.842 commits, `HEAD` `085194b3e688` del 2026-12-14T03:53+01:00.

### DADOS (leídos ANTES de sellar; no son predicciones)

| Fichero del emisor | Bytes | `sha256₂₄` |
| --- | --- | --- |
| `LICENSE` | 1.211 | `6b0382b16279f26ff6901430` |
| `README.md` | 1.487 | `e8223c5ca7e99c33caf54bd7` |
| `countries.csv` | 24.583 | `2a9dbee691125b0cdb8ceb5f` |
| `regions.csv` | 485.265 | `76831f7b7795209e5b4d575c` |
| `airports.csv` | 12.781.953 | `accb930f25d580781f53ab93` |
| `airport-frequencies.csv` | 1.304.671 | `c3eca9fcb67df3066fdd4b57` |

**Dado textual, del README del emisor, literal:** *«there are some things you cannot do, such as updating the
internal ident …, merging duplicate airports, or **deleting non-existant ones**. If any of those is necessary,
please create a problem report»*. ⚠️ **Esto es un DADO, no un hallazgo: dice que la BAJA es una operación
PRIVILEGIADA del emisor. Ninguna predicción de abajo puede apoyarse sólo en esta frase.**
**Dado 2:** la licencia del emisor es **Unlicense / dominio público**, en un fichero `LICENSE` **junto al
dato** — el contrafáctico exacto del `R67-6` de OPTD (CC-BY-4.0 sólo en el README).

## Predicciones

| id | Predicción | Falsador explícito |
| --- | --- | --- |
| `68-P1` | En una ventana medida del histórico del emisor, las **ALTAS de filas superan a las BAJAS (borrado de fila) en ≥ 5×**, y las bajas **NO son cero** (≥ 1) | ratio < 5×, o bajas = 0 |
| `68-P2` | El modo dominante de retirada es **EN SITIO** (`type` → `closed` conservando la fila), no el borrado: cierres en sitio **≥ 3×** los borrados de fila | cierres < 3× borrados |
| `68-P3` | **Precisión del canal:** de los 10 primeros resultados de `filename:airports.csv`, **≥ 5 NO son derivados de OurAirports** (esquema distinto), comprobado leyendo la **fila de cabecera** | ≤ 4 ajenos |
| `68-P4` | **Rama (a) se dispara en mayoría:** ≥ 60 % de los consumidores con histórico sincronizan por **SUSTITUCIÓN DEL FICHERO ENTERO** ⇒ no pueden discriminar H1/H2/H3 y **no se cuentan como apoyo de H1**. La prueba discriminante vendrá de consumidores **DERIVADOS**, no de copias crudas | < 60 % sustituyen entero |
| `68-P5` | **EL TEST CENTRAL, normalizado por tasa:** existe **≥ 1 consumidor** cuya *fracción de ALTAS del emisor adoptadas* difiere de su *fracción de BAJAS del emisor adoptadas* en **> 10 puntos porcentuales**. Si ningún consumidor muestra brecha, **gana H1 para copias crudas** y se dice | brecha ≤ 10 pp en todos |
| `68-P6` | **Contrafáctico de licencia:** aunque el emisor SÍ pone `LICENSE` junto al dato, **≥ 1 consumidor describe mal el permiso** (lo atribuye a su propia MIT, o le pone CC-BY, o reclama derechos sobre el dato) | 0 descripciones erróneas |
| `68-P7` | **Rama (b), churn y no baja:** aparece **≥ 1 `ident`** que desaparece y **REAPARECE** en la ventana, como `FRU`/`GUA` en OPTD | 0 reapariciones |
| `68-P8` | **LATAM = 0 vendorizadores** de OurAirports, publicado con **control intra-región crudo** no vacío (obligación 13); **≥ 1 vendorizador en EMEA o APAC** | LATAM > 0, o control vacío, o EMEA+APAC = 0 |
| `68-P9` | Puerta: **0 placeholders reales**; ancla `^## Opportunities by region$` **exactamente 1**; subcadena laxa **> 36**; controles **asertados ANTES** del escaneo; **4/4** inserciones regionales dentro del ancla | cualquier cláusula falla |
| `68-P10` | **El defecto de esta pasada será de CLASIFICACIÓN** —una medida sumando dos cosas, al separar *retirada* de *cambio de campo/esquema*— **y no de red ni del sobre** | el defecto es de red, o del sobre, o del datado |

## Auditoría interna ANTES de sellar — obligación 1 de la 68, en SUS DOS RELACIONES

### (i) Contradicción — enfrentadas por parejas

**0 parejas incompatibles.** Las tres parejas que podrían chocar, dichas:
- `68-P1` × `68-P2`: no chocan. **P1 compara altas con bajas; P2 PARTICIONA las retiradas** en sitio frente
  a borrado. Numeradores distintos sobre poblaciones distintas.
- `68-P4` × `68-P5`: no chocan. P4 admite hasta un **40 %** de consumidores no-sustituyentes y **P5 sólo
  necesita UNO**. Si P4 llegara al 100 %, P5 queda **indecidible por construcción**, y eso **ya está
  pre-declarado** como rama (a): se publicaría como rama disparada, **no como apoyo de H1**.
- `68-P3` × `68-P8`: no chocan. P3 habla de **precisión del canal**, P8 de **ausencia regional**.

### (ii) Implicación — la mitad que la 67 dejó pasar, y aquí CAZÓ UNA

🔴 **Predicción retirada ANTES de sellar.** La versión original de `68-P5` decía *«las ALTAS AUSENTES
superarán a las CLAVES ZOMBI en ≥ 10×»*. **Es un teorema, no un test:** se deduce de `68-P1` (altas ≫ bajas
en el emisor) **más** el dado de que una copia envejecida es un corte temporal. **Sería aritmética.**
✅ **Reformulada a una medida NORMALIZADA POR TASA** —*fracción de altas adoptadas* frente a *fracción de
bajas adoptadas*, sobre el mismo consumidor— que **es exactamente 0 bajo sustitución del fichero entero y
distinta de 0 bajo merge selectivo**, de modo que **sí separa H1 de H2/H3**.

Las otras cinco relaciones comprobadas, y ninguna es implicación:
- `68-P2` **no** se deduce de `68-P1`: el reparto interno de las retiradas es independiente de su número.
- `68-P7` **no** se deduce de `68-P2`: una reaparición exige un borrado **y** un alta posterior de la misma
  clave; `68-P2` predice que los borrados son la minoría, lo que si acaso hace a `68-P7` **más difícil**.
- `68-P6` **no** se deduce del dado de licencia: que el emisor publique bien **no implica** que el consumidor
  describa mal; es justo la pregunta.
- `68-P1` **no** se deduce del README: el README dice que la baja es **privilegiada**, no **cuánta** hay.
  Si `68-P1` se apoyara en esa frase sería dado, no predicción; por eso su cláusula dura es **el ratio**.
- ⚠️ **`68-P4` se declara de BAJA INFORMACIÓN y se dice ahora, no después:** que un consumidor haga `curl`
  del fichero entero es el modo natural de copiar, de manera que su umbral del 60 % es **cuantitativo y poco
  arriesgado**. Se mantiene porque **pre-declara la rama indecidible**, que es su función; **no se contará
  como acierto informativo.**

## Ramas indecidibles PRE-DECLARADAS (obligación 12)

- **(a)** consumidor que **sustituye el fichero entero**: altas y bajas son **el mismo acto por
  construcción** ⇒ se declara, se **excluye del contraste** y **no cuenta como apoyo de H1**.
- **(b)** clave que **reaparece** tras desaparecer ⇒ **churn del emisor, no baja**; se clasifica aparte.
- **(c)** la serie se mide sobre **revisiones del emisor datadas por contenido**, nunca sobre fechas de commit
  del consumidor (`R67-3` midió que mienten en 21 días).
- **(d)** celda nombrada por adelantado que puede quedar vacía: **«consumidor con histórico demasiado
  corto»** — menos de dos sincronizaciones no da serie, y se dice.
- **(e)** si el emisor **no retira nada** en la ventana, el diseño es **incontestable** y se publica así en vez
  de inflarlo.
- **(f) NUEVA, propia de este emisor:** si el consumidor guarda un **DERIVADO** (JSON/SQL/filtrado) y no el
  CSV, el datado por contenido **no casa byte a byte** y hay que datar **por conjunto de claves**; se dice y
  se marca la medida como de **menor resolución**, no se calla.

## Qué haría falsa a la nominación entera

Si resultara que **ningún consumidor de este emisor mantiene histórico de su copia** (todos la bajan en
tiempo de ejecución), la pregunta de la 67 **no se puede contestar en este plano** y hay que decirlo así,
sin convertir la ausencia de serie en un hallazgo sobre la propagación.
