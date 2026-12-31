
## Patrón 318 — Una etiqueta que admite forma de RANGO no se extrae con un patrón de valor único

**Medido en `147-D1`, antes del sello.** La serie de ruido de esta KB se publica en dos formas:
`Censo de ruido #86` y **`Serie de ruido #84–#85`**. El extractor obvio

```
grep -rhoE '(Censo|Serie) de ruido #[0-9]+' --include='*.md' .
```

**captura sólo el extremo IZQUIERDO del rango.** Corrido así reportó **la cabeza viva `#85` ausente de los
ocho entregables** (está en cinco) y **el máximo bajo etiqueta `#241`** (es `#245`).

**Forma correcta:** admitir el rango y expandirlo.

```
grep -rhoE '(Censo|Serie) de ruido #[0-9]+(–#[0-9]+)?' --include='*.md' . \
 | grep -oE '#[0-9]+' | tr -d '#' | sort -n | tail -1
```

🔑 **Los dos errores del extractor ingenuo apuntaban en dirección de AUSENCIA**, que es la dirección que
un lector no cuestiona. Es `Patrón 317` con otra grafía: allí la familia BSD no se nombra en su propio
texto; aquí **el segundo extremo del rango no se nombra en el patrón que lo busca**. **Antes de contar
apariciones de una etiqueta, enumerar las FORMAS que esa etiqueta admite en el corpus.**

## Patrón 319 — El `total_count` de una búsqueda es una cifra VOLÁTIL: una población heredada se re-deriva, nunca se cita

**La 146 publicó `roteiro de viagem` → 248 items. La 147 midió 326: +31,5 % en una jornada.**

Un recuento de búsqueda no es un hecho del corpus: es el estado de un índice remoto en un instante. Citarlo
en la pasada siguiente es la misma clase de error que `146-D3` —donde **11 de 26 referencias
`fichero:línea` del artefacto SELLADO de la 145 caducaron dentro de la propia pasada que las escribió**—
sólo que la caducidad vive fuera del repositorio.

**Regla:** toda cota cuyo denominador venga de una búsqueda **re-deriva el denominador en la propia
pasada** y publica las dos cifras, la heredada y la medida. Si el bar no sobrevive a la re-derivación,
**el hallazgo es la re-derivación**, y se dice así en el sobre antes de medir — como se hizo aquí.

## Patrón 320 — `search/repositories` ya devuelve `default_branch`: la resolución de rama sale gratis

`Receta P146-1` obliga a resolver la rama por defecto antes de barrer grafías, porque **un cero sin rama
resuelta es indistinguible de una ausencia** (`145-D8`). La 146 pagó **una sonda `ls-remote` por
repositorio** para cumplirla.

**Medido en la 147:** cada item de `gh api search/repositories` trae `default_branch`. Por tanto:

- población enumerada **por la API** ⇒ rama resuelta a **coste cero** (se lee del mismo JSON);
- población que sale de **los ficheros de la KB** ⇒ sigue haciendo falta `ls-remote --symref`.

En `147-P3` eso fueron 30 sondas `ls-remote` inevitables, y pagaron: **10 de 30 viven en `master`**.

## Patrón 321 — Detrás de este proxy, la existencia de un repositorio NO se verifica por su HTML

`curl` contra `https://github.com/<slug>` devuelve **`403` en 5 de 5** repositorios vivos y verificados.
**El `403` es del proxy, no de GitHub**, y leerlo como «no existe» retiraría repositorios reales.

**Canal de verificación correcto, con sus dos controles:**

```
# POSITIVO: un repo vivo sirve README en alguna grafía
curl -s -o /dev/null -w '%{http_code}' https://raw.githubusercontent.com/<slug>/<rama>/README.md   # 200
# NEGATIVO: un repo inventado
curl -s -o /dev/null -w '%{http_code}' https://raw.githubusercontent.com/inventado/no-existe-9999/main/README.md  # 404
```

🔴 **La instrucción del prompt de ingesta —*«Verify every URL before writing it (`curl -sI`)»*— está rota
por dos motivos a la vez:** la **bandera** (`-I` devuelve la respuesta CONNECT del túnel, `Patrón 305`) y
el **host** (`github.com` es 403). **La forma que funciona es `%{http_code}` contra `raw` más la respuesta
de la API.**

## Receta P147-1 — La fila ambigua puede no tener sujeto ÚNICO, y la celda suele decir cuál es cada quién

**Cierra la nominación 4 de la 147, y la cerró el censo PRE-SELLO, no una cota.**

`Receta P146-2` estableció que una fila ambigua puede ser un **TRÍO**. La nominación 4 preguntaba
entonces *«cuál de los tres slugs es el sujeto de la celda de ausencia»*. **La pregunta presupone un
sujeto único y el objeto no lo tiene.** Leída la celda (forma estable **slug + contenido**):

> `SENAPRED Chile alerta | 3 | los tres de 0★`: **`fabianodin23-lab/senapred-monitor` (MIT, 2026-01-08) es
> el único con licencia**; `ranieto/archivo-senapred` (**sin licencia**); `avclqyz/visor-chile-alerta`
> (**sin licencia**)

**Los sujetos de la afirmación de ausencia son DOS de los tres, y la celda ya los nombraba.** No hacía
falta partir la fila ni elegir un sujeto: hacía falta **leerla**.

🔑 **Y la consecuencia de método: esta respuesta NO se selló como cota.** El control positivo del censo
tuvo que leer esa celda para existir, así que la respuesta ya estaba sobre la mesa antes del sello.
**Sellar un bar cuya respuesta ya se ha leído es `146-D5` al revés**, y la pasada no se lo cobró.

## Receta P147-2 — Un cero de barrido sin control POSITIVO no es un cero

**`147-P3` salió `0 de 30`.** Un cero es el resultado más fácil de producir con un instrumento roto: una
ruta mal construida, una rama equivocada, un proxy que responde 403, un bucle que no itera.

**El cero sólo es publicable con las dos patas:**

```
# POSITIVO: el MISMO codigo, sobre un caso donde la KB ya sabe que hay HIT
printf 'KDE/itinerary\tmaster\n' | ./quinto147.sh    # -> HIT: REUSE.toml LICENSES/Apache-2.0.txt ...
# NEGATIVO: una grafia inventada sobre ese mismo repo
.../LICENSES/NO-EXISTE-9999.txt                      # -> 404
```

🔴 **Sin la pata positiva, este cero habría sido indistinguible de `retail 89-D2`**, donde *tres
aserciones negativas pasaron mientras el instrumento no leía NINGÚN fichero* porque `--one` resolvía su
ruta tras un `cd`. **Una aserción negativa sola no es un control; necesita algo POSITIVO al lado, con el
mismo código.**

## Receta P147-3 — Para una población no anglófona, enumerar por `updated`, nunca por `stars`

**El hallazgo de método de la 147, y el más exportable que esta KB ha producido.**

Cuatro pasadas de `travel` culparon a la **aguja** de no devolver material LATAM. `147-P1` midió que la
culpa era del **orden**:

| orden | resultado sobre `roteiro de viagem` |
|---|---|
| por `stars` | la población desaparece: **techo 2★, 29 de 30 a 0★** ⇒ cualquier umbral de estrellas la borra entera |
| **por `updated`** | **326 items**, **28 de 30 en dominio** (93,3 % estricta / 96,7 % inclusiva), colisión **1 de 30** |

**Receta concreta:**

```
gh api -X GET search/repositories -f q='<frase en el idioma local>' \
       -f sort=updated -f order=desc -f per_page=30
```

- **frase, no palabra**: `roteiro de viagem` colisiona 1 de 30; `viagem` a secas colisiona de forma
  **sistemática** (`viagem no tempo`, `A Viagem de Chihiro`, medido en la 145).
- **`sort=updated`**: en un idioma sin repositorios estrellados, `stars` ordena por una magnitud que vale
  0 para toda la población y devuelve ruido global.
- **la rama viene en el mismo JSON** (`Patrón 320`), así que el barrido de concesión no paga sondas extra.

🔑 **Advertencia que esta receta debe llevar pegada: encontrar la población NO es poder usarla.** De los
20 primeros, **3 traen concesión** (`caiofelipe04/Roteiro-de-Viagem`, `C12V/roteiro-viagem`,
`davigaborim/claude-skills-ptbr`, las tres MIT por frase canónica, ~1 KB cada una) y **17 no declaran nada
en 14 grafías**. **La receta devuelve visibilidad; la edificabilidad hay que medirla aparte y casi nunca
está.**

### Cómo se compone lo poco que SÍ es edificable de esta pasada

Las tres MIT son pequeñas y hacen cosas distintas, y por eso se componen entre sí en vez de competir:

1. **`C12V/roteiro-viagem`** (MIT, PT-BR, **offline**) aporta el **modelo de datos del itinerario**:
   día a día, checklist de maleta **por clima**, presupuesto. Es el esqueleto.
2. **`caiofelipe04/Roteiro-de-Viagem`** (MIT) aporta **seguimiento de progreso del viaje** y recuperación
   de foto de ciudad: la capa de estado sobre ese esqueleto.
3. **`davigaborim/claude-skills-ptbr`** (MIT) aporta la **skill `roteiro de viagem` en portugués**, es
   decir **la interfaz de agente ya escrita en el idioma del usuario** — que es justo la pieza que un
   estudio normalmente traduce a mano.
4. **La capa de datos la pone esta KB, no esa población**: `GIScience/openrouteservice` (ruteo),
   `OpenTripPlanner/OpenTripPlanner` o `valhalla/valhalla` (multimodal), GTFS para transporte público.

**El puente que falta y que el mercado está pidiendo** (ver `intel/market.md` de esta pasada: adopción
`> 50 %` contra reservas referidas por IA `< 1–2 %`) **es la transacción**, y ninguna de las tres la tiene.
🔴 **No se propone aquí ningún motor de reserva «conforme»: `147` midió que North America regula
discriminación, EMEA el AI Act, APAC la competencia y LATAM nada medible, y un expediente no sirve para
otro régimen** (nominación 4 de la 148).
