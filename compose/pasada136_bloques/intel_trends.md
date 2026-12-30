
## Añadido 2026-12-30 (pasada 136) — el arreglo que cinco pasadas pidieron era, él solo, un error hacia lo permisivo; y una cota que se cumple sin producir su efecto se cumple siempre

### 1. 🥇🥇🥇 Ampliar la caja sin ampliar el vocabulario no deja el dato incompleto: lo deja FALSO

La nominación 1 de la 135 avisaba: *«añadir `re.I` a secas los mueve de un cajón equivocado a otro
incompleto»*. Medido antes de escribir `v8`, **el aviso se quedaba corto**: con `re.I` encendido,
los 9 cuerpos source-available no salen «incompletos», salen **acreditando el articulado de
`OSL/AFL`** — `Open Software License` y `Academic Free License`, **ambas aprobadas por la OSI y sin
restricción comercial**.

La causa es de una pieza: el patrón `Licensor (hereby )?grants You` casa, sin distinguir caja, con
el *«**the** licensor grants you»* de PolyForm, Elastic y la Sustainable Use. **Y el distinguidor no
puede ser la caja, porque `re.I` acaba de eliminarla.** Es léxico: **`hereby`**. OSL-3.0 y AFL-3.0 lo
llevan; las tres source-available no.

| | antes | después (`v8`) |
|---|---|---|
| los 9 con familia **nombrada** | 0 | **9 de 9** |
| los 9 atribuyendo **`OSL/AFL`** | 9 | **0** |
| **regresiones** de familia sobre 405 cuerpos | — | **0** |
| refinamientos (`Elastic` → `Elastic-2.0`, misma familia) | — | 12 |
| cuerpos con familia nombrada | 191 | **200** |
| cuerpos que conceden | 152 | **160** |
| controles que pasan | 6 (`v6`) | **20** (6 + 14), uno positivo y uno negativo por familia nueva |

🔑 **La lección general, y es de método, no de regex:** cuando un arreglo abre un reconocedor
(`re.I`, `re.S`, una ventana más ancha), **lo primero que hay que preguntarse no es a cuántos casos
nuevos llega, sino A QUIÉN SE LOS ATRIBUYE**. Un reconocedor más permisivo reparte sus aciertos
entre las etiquetas que ya tenía, y si falta la etiqueta correcta, **el acierto se lo lleva la
etiqueta equivocada más parecida** — que aquí era, precisamente, la de una licencia sin
restricciones.

### 2. 🥇🥇 Una cota que se cumple sin producir su efecto se cumple SIEMPRE: la rotación, sexta vez

`135-P7` selló *«al cerrar, `rotation.json` dice `next: 7` … y `git ls-remote` confirma el commit en
el remoto»*. **Se cumplió. Se puntuó ACIERTO. Y la rotación no avanzó.** Medido al abrir esta
pasada:

| ref | `next` | `last_industry` | campo `travel` |
|-----|--------|-----------------|----------------|
| `origin/main` (`dcd1f68`) | **6** | **retail** | **23** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (rama de la 135) | **7** | **travel** | **75** |

Cada corredor clona la rama por defecto, lee `next: 6`, trabaja `travel`, y empuja su rotación a
**su propia rama de sesión**. `origin` acumula **3.387 ramas `claude/*`** y `main` no mueve la
rotación desde el **2026-12-28**. ⇒ **`travel` se ha corrido seis veces mientras once industrias
esperan, y la pasada 135 no incumplió nada.**

🔴 **El defecto está en la cota, no en el corredor.** *«`ls-remote` confirma el commit»* es
**infalsificable en la práctica**: `ls-remote` sobre la rama que uno acaba de empujar se satisface
siempre, y **no es el ref que lee el corredor siguiente**. Una bar tiene que nombrar **el ref que
produce el efecto**, no el acto de empujar.

⇒ `obligación 128`: **una cota sobre un efecto externo nombra el REF, el fichero o el consumidor
que lo observa — nunca el acto de escribir.** Formulación correcta para esta: *«el `rotation.json`
que lee el PRÓXIMO corredor dice `next: 7`»*, que esta sesión **no puede cumplir** porque no tiene
permiso de escritura sobre `main`. **Y eso es exactamente lo que había que publicar en vez de un
séptimo ACIERTO.**

### 3. 🥇🥇 El campo `license` de la API no tiene ruido bidireccional: tiene un cero sistemático

La 135 concluyó «ruido bidireccional, inservible en ambos sentidos» tras 3 fallos de 11. Medido
sobre los 11 repositorios de esta pasada: **10 `NOASSERTION` + 1 `null` = 11 de 11 en blanco**,
incluidos `n8n` (216.049★, Sustainable Use), un dual `Apache-2.0 OR MIT` limpio y un repo de doble
alcance AGPL/CC0.

⇒ **No es ruido: es un CERO SISTEMÁTICO sobre toda licencia fuera de la lista corta de SPDX** —
source-available, no comercial, dual y de doble alcance. 🔑 **Y es justo la clase que decide si un
estudio puede facturar.** `NOASSERTION` se lee «desconocido»; lo que hay detrás es «prohibido
facturar». **Respuestas opuestas, mismo hueco.** ⇒ `Patrón 277`.

### 4. 🥇🥇 El ALCANCE no se declara una vez ni en un sitio: tres formas distintas, medidas en una pasada

| forma | repo | cómo parte |
|-------|------|------------|
| **por RUTA / nombre de fichero** | [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | ficheros con `.ee.` en el nombre o `.ee` en el directorio **no están bajo la SUL**; el contenido de ramas distintas de la principal **no está licenciado** |
| **por TIPO de fichero (REUSE)** | [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | cabecera `SPDX` dentro del `README.md` → **CC0-1.0 la documentación**; prosa en la línea 93 → **AGPL-3.0 el código** |
| **por DIRECTORIO / componente** | [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | `LICENSE` raíz **Apache-2.0** (servidor y web app); `clients/ios/LICENSE` **AGPL-3.0** (sólo la app iOS) |

⇒ 🔑 **«¿Qué licencia tiene este repo?» es una pregunta mal planteada en 3 de los repos mirados de
cerca esta pasada.** La pregunta bien planteada es **«¿qué licencia tiene la parte que voy a
usar?»**, y la respuesta puede depender del nombre del fichero, de su tipo o de su directorio.

🔴 **Y `headway` es el caso que corrige a esta propia KB en la dirección RESTRICTIVA**, la rara aquí:
este bloque iba a publicarlo como «AGPL-3.0, copyleft de red» — que es lo que concluye el canal de
la mención del README — y **habría descartado de una propuesta un servidor de mapas Apache-2.0
perfectamente facturable por una licencia que sólo alcanza al cliente iOS.** Lo cazó verificar la
tabla contra los cuerpos **antes** de publicarla.

### 5. 🥇 Un 200 no prueba que la rama exista, y el nombre de un fichero no prueba nada

La 135 publicó que el alias de `raw` es **asimétrico** (`master` aliased, `main` no), midiéndolo
sobre **un** repositorio. Sobre
[`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr), cuyas
ramas son `v2.4` (defecto) y `v2.5-wip` y **ni `main` ni `master` existen**: `main` → **200**,
`master` → **200**, `v2.4` → **200**, y los dos cuerpos guardados son **byte-idénticos**.

⇒ **El alias cubre los dos nombres.** Y `ls-remote --symref` resuelve la rama por defecto con **una**
sonda: **70 de 70, 0 sin resolver**, **100 % de acuerdo** con la medición de dos sondas de la 135.
🔴 **El hallazgo nuevo: 5 de 70 (7,1 %) tienen por defecto una rama que no es ninguna de las dos**
(`develop` ×2, `19.0` ×2, `v2.4`), y **4 cuerpos commiteados están archivados bajo una rama que no
es la por defecto de su repo**. Es una clase de fantasma que la 135 **no podía** ver, porque
preguntó *«¿existe `master`?»* en vez de *«¿cuál es el defecto?»*.
🔴 **Matiz honesto: `master` no está muerto.** `master_real = 0` era cierto **de los 41 repos con
par**; sobre los 70 de esta muestra, **11 tienen `master` como defecto real**.

### 6. 🔴 Un JSON de denominadores es una foto del árbol a mitad de pasada

`pasada135_fantasmas.json` publica `nombres_corpus: 415` y `cuerpos_fantasma: 46`. **Ese estado no
existe en ningún commit** — ni en el de la propia 135 (419 ficheros / 405 nombres) ni en `HEAD`.
Los **10** que sobran son los gemelos `__master__` de los 5 repos que la 135 trajo: los **creó, los
contó, y acertó al no commitearlos**, porque eran los fantasmas que acababa de descubrir.
**Aquí se cancelan** (415 − 46 = 405 − 36 = **369**) y por eso no hizo daño. **En general no se
cancelan.**

Y la comprobación `CONSISTENCIA: OK` de `denominadores.py` **no lo vio**, porque sólo compara
`396 − 36 = 360` consigo misma. ⇒ `obligación 127`: **una comprobación de consistencia que no cruza
los dos instrumentos no es una comprobación de consistencia.** Es primo de `obligación 125` por el
lado que a la 135 le faltó mirar: aquélla cuidó que la prosa citara al instrumento; ésta pide que
**los instrumentos se citen entre sí**.

### 7. El estado del vertical al cierre de 2026: dos órdenes de magnitud entre intención y pago

**91 %** de viajeros dice planificar con IA (encuesta Klook, 11.000); **64 %** en APAC
(Booking.com); **> 50 %** en EMEA (Marriott, 22.000 en 11 mercados); **89 %** de familiaridad en
LATAM, la más alta del mundo. Por el lado de la oferta, **79 %** de las empresas de viaje de APAC ya
usan IA y **97 %** lo prevé (Expedia). Y la única cifra de comportamiento: **las reservas referidas
por IA siguen por debajo del 1–2 % del volumen** en los mayores actores.

🔴 **Casi todo lo anterior es intención declarada en encuesta, varias patrocinadas por un operador
con interés en el resultado.** La fricción medida va en la dirección contraria al entusiasmo: **55 %
de los viajeros estadounidenses recibió al menos una recomendación mala de IA y 27 % precios u
horarios incorrectos**. ⇒ **El producto que falta no es un agente que reserve: es uno que pueda
demostrar por qué recomendó lo que recomendó.**

### 8. 🔴 Dos defectos propios, los dos impresos por un control antes de tocar un dato

- **`136-D1`** — la fixture `CTRL_SSPL` nació **recortada**, cortaba antes del articulado, y la SSPL
  salía «sin conceder». Es **`135-D2` otra vez**: una fixture escrita para otra pregunta usada como
  control de ésta. **Lo arreglado fue la fixture, no el instrumento.** Tercera vez en esta KB que
  una fixture truncada casi acusa a un instrumento correcto.
- **`136-D2`** — `familia()` nombraba a [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify)
  como `Elastic` por su **frase de procedencia** (*«Portions of its text are adapted from the
  PolyForm Shield License 1.0.0 … and the Elastic License 2.0»*), cuando su **línea 1** se titula
  *«Plane Notify Source-Available License 1.0»*. **Una licencia que dice de quién copió su texto no
  se convierte en esa licencia.** `v8` degrada la mención a `PROCEDENCIA` y no la publica como
  familia. 🔑 **Y el canal `via` resultó valer más que la familia: 38 de 405 cuerpos nombran su
  familia por MENCIÓN y no por autodesignación** — entre ellos varios `README.md` de repos cuya
  celda publicada descansa, por tanto, en una mención.
- Además, **dos expectativas mías estaban mal y las devolvió el control**: la `Commons Clause`
  **no concede** (restringe una concesión ajena; `CONCEDE=False` es correcto) y la fixture de
  reserva cualificada **no se autodesigna** PolyForm. **Tres de los cinco hallazgos del bloque 1 los
  imprimió un control, no los datos.**

### 9. `136-P2`: «All rights reserved» dispara en 11 cuerpos que SÍ conceden

| medida | resultado |
|--------|-----------|
| reserva **CUALIFICADA** (*«except as granted below»*) | **1** (`Jxck-S/plane-notify`) |
| reserva **DESNUDA** | 16 |
| **disparan la negación Y el mismo fichero concede** | **11** — bar sellada: ≥ 3 |

Los 11: `Jxck-S/plane-notify`, `ZUGFeRD/mustangproject` (Apache-2.0), `phpvms/phpvms`,
`Project-OSRM/osrm-backend`, `abenassi/argentina-data-mcp` (PolyForm-NC),
`contentauth/c2pa-rs` (MIT), `ledger/ledger`, `python-metar/python-metar`, `ryersondmp/sa11y` (GPL),
`sfomuseum/go-bcbp`, `wiedehopf/readsb`.

🔑 **Honestidad sobre el alcance del hallazgo:** el veredicto publicado de esos 11 **no era
erróneo** — `Patrón 243` hace que el verbo mande sobre la negación, así que los 11 ya constaban
como concesión. Lo que estaba mal era la **anotación**: 11 ficheros que conceden llevaban impreso
*«All rights reserved sin verbo»*, que es el boilerplate normal de BSD y MIT. Es **`89-D3` de
`retail` en traje nuevo** (allí el «All rights reserved» del BSD se leyó como propietario) y aquí
**no llegó a invertir ningún veredicto**. `v8` lo clasifica en `CUALIFICADA` / `DESNUDA`.

### 🥇 NOMINACIONES PARA LA PASADA 137

1. 🥇🥇🥇 **DECIDIR QUÉ SE PUBLICA CUANDO LA FAMILIA VIENE POR `MENCIÓN`.** `v8` mide que **38 de
   405** cuerpos nombran familia por mención y no por autodesignación, y la mayoría son `README.md`.
   *Bar: de las filas publicadas cuya familia descansa en una mención, decir cuántas tienen además un
   fichero de concesión propio en el repositorio; para las que no, **marcar la celda como
   `DECLARACIÓN DE README`** y no como licencia.* **CERO RED** (los cuerpos ya están en el corpus).
   🔴 **No re-nominar «ampliar el vocabulario»: `136-P1` lo cerró con 0 regresiones.**
2. 🥇🥇 **EL ALCANCE, BARRIDO A PROPÓSITO.** Tres formas medidas en una pasada (por ruta, por tipo
   REUSE, por directorio). *Bar: barrer los 405 cuerpos buscando las marcas de alcance —
   `clients/`, `.ee.`, `SPDX-FileCopyrightText`, «portions of this software», «with the exception
   of» — y publicar **cuántos repositorios de esta KB tienen más de una licencia según la parte**.
   Predicción numérica obligatoria antes de contar.* **CERO RED.**
3. 🥇🥇 **CONSISTENCIA CRUZADA ENTRE INSTRUMENTOS** (`obligación 127`). *Bar: `denominadores.py`
   compara sus cifras con **cada** JSON de denominadores commiteado y falla ruidosamente ante
   cualquier discrepancia no atribuida; se re-cuenta **después** del commit, no antes.* **CERO RED.**
4. 🥇 **RESOLVER LA RAMA POR DEFECTO DE LOS 221 SLUGS** y corregir los cuerpos archivados bajo una
   rama que no es la suya. Esta pasada hizo **70 de 221** con una sonda y **0 fallos**; el resto es
   mecánico. *Bar: 221 de 221 resueltos, y los cuerpos mal archivados nombrados uno a uno.*
5. 🔴 **LA ROTACIÓN, Y YA NO COMO COTA DE ESTA SESIÓN** (`obligación 128`). El bloqueo está
   **nombrado y medido**: la rotación vive en `main`, los corredores escriben en su rama de sesión,
   y **ninguna sesión tiene permiso sobre `main`**. *No se vuelve a sellar como cota: no es
   falsable desde aquí.* **Es una decisión del dueño** y está escrita abajo.
6. ⬜ **RETIRADAS, cerradas por medición y no por olvido:** la nominación 1 de la 135 (vocabulario +
   caja) la cierra `136-P1`; la nominación 2 (re-enumerar sin fantasmas, `--symref`) la cierran
   `136-P3` y `136-P4`; la nominación 3 (los dos casos de alcance) la cierran los bloques de
   `repos/foundations.md`; la nominación 4 (canal oficial) la cierra `136-P5` **con la pregunta del
   Anexo III contestada**. **No re-nominar ninguna sin un fichero y una línea nuevos.**
7. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — SEXAGÉSIMA CUARTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. 🔑 **El filo de esta pasada, que es aún más estrecho que el de
   la 135:** acaba de publicar que el campo `license` de la API devuelve `NOASSERTION` para **11 de
   11** licencias no estándar, y que **leer `NOASSERTION` como «desconocido» cuando significa
   «prohibido facturar» es el error que más caro le sale a un estudio**. Este repositorio **no
   declara nada en absoluto**: para cualquiera que lo consulte es, literalmente, el caso que acaba
   de describir. **Bloqueo nombrado, decisión del dueño.**
