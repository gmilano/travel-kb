# Marcador — pasada 150 (`travel`) — 2026-12-31

**Sobre sellado:** `fafa41a`, commiteado **antes** de la primera búsqueda y de la primera sonda de
población. **Comprobación de no-anotación:** `git diff fafa41a -- compose/predictions_pasada150.md` →
**vacío**, verificado antes y después del commit de contenido (`38350f2`).

## Resultado: **4 ACIERTO — 4 REFUTADA**

🔑 **Y el reparto vuelve a no medir la pasada.** Los dos hallazgos que cambian cómo trabaja esta KB
costaron casi nada: **`150-P8` (3 consultas extra) rompió cinco pasadas de cero**, y **`150-P3` (CERO RED)
retiró una cifra que dos pasadas habían publicado como síntoma**. La cota más cara de la 149 —~1.600
sondas— se cierra aquí en **~260**, y encuentra lo mismo: **nada mal publicado**.

| cota | bar sellado | medido | veredicto |
|---|---|---|---|
| **`150-P1`** | **≤ 2** de las 10 discrepancias sobreviven | **0** (6 las resuelve v3 solo; 3 eran defecto del censo; 1 es `150-D3`) | ✅ **ACIERTO** |
| **`150-P2`** | **0** slugs donde v2 acertaba y v3 falla | **1** — `openimis/openimis-fe_js`, *«GNU **AGPL v3**»* abreviado | ❌ **REFUTADA** |
| **`150-P3`** | **≥ 16 de 31** son pares corrección-corregido | **31 de 32** por instrumento, **32 de 32** adjudicado ⇒ **cero contradicciones** | ✅ **ACIERTO** |
| **`150-P4`** | **cada una** de `EPL`/`OSL`/`AFL`/`CDDL` resuelve ≥ 1 de los 11 | `EPL` **1** · `OSL` **0** · `AFL` **0** · `CDDL` **0** | ❌ **REFUTADA** |
| **`150-P5`** | **las dos** agujas: techo ≤ 10★ **y** delta ≥ 600 días | inventario **10★ / 708 d** ✅ · historia clínica **2★ / 359 d** ❌ | ❌ **REFUTADA** |
| **`150-P6`** | **≥ 4 de 8** países con WhatsApp nacional del organismo de turismo | **3 de 8** (Chile, Perú, Costa Rica) | ❌ **REFUTADA** |
| **`150-P7`** | las 4 consultas **regionales** devuelven **0** slugs nuevos | **0** (ningún slug, ni nuevo ni viejo) | ✅ **ACIERTO** |
| **`150-P8`** | las 4 consultas **globales** devuelven **≥ 1** repo nuevo en dominio con concesión leída | **3** | ✅ **ACIERTO** |

## Controles

| control | exigido en el sobre | resultado |
|---|---|---|
| positivo `caiofelipe04/Roteiro-de-Viagem` | v3 debe leer MIT | ✅ **MIT** @59, `main/LICENSE`, 1.082 B |
| negativo `inventado/no-existe-9999` | 404 | ✅ **404** |
| negativo-con-positivo-al-lado `ticiacruzcosta/planejador-viagem` | sigue sin concesión | ✅ **404 en 12 de 12** (6 grafías × 2 ramas, más amplio que las 6 de la 149) |
| centinela de novedad **generado en el momento**, nunca publicado | **0** ficheros | ✅ **0**, con dos positivos al lado (`valhalla/valhalla` **20**, `Qloapps/QloApps` **21**) |
| 🔴 **guarda de apertura de cuerpos** (añadida tras `150-D1`) | abiertos == filas con rama registrada | ✅ **249 de 249** |

🔴 **El control positivo PASÓ mientras el lector no abría un solo fichero** (`150-D1`). La guarda de
apertura es la única razón por la que esta pasada no publicó 271 repositorios como «sin licencia».
🔑 **`89-D2` de `retail` respetado en la letra y violado en el espíritu: ninguna aserción negativa se leyó
sin un positivo al lado, pero el positivo leía una ruta escrita A MANO y no la que resuelve la corrida.**

## Lo que cada refutación dejó

- **`150-P2`** → 🥇 **el hallazgo que no se podía obtener sin el falsador.** Reescribir el lector «por frase
  en vez de por nombre» **le quitó el canal de las ABREVIATURAS**. El diseño correcto es **frase + familia
  resuelta en el texto adyacente, admitiendo abreviaturas** ⇒ `Patrón 336`. **La 149 dio este arreglo por
  probado en una nominación 🥇🥇🥇; una pasada después se refuta en la dirección contraria.**
- **`150-P4`** → **la nominación pidió vocabulario donde el problema era el modo de coincidencia.** De las
  cuatro familias sólo `EPL` pagó (`hcengineering/platform`), y aun así **v3 resolvió 9 de los 11 cuerpos:
  8 de esos 9 los resolvió la FRASE**, no el vocabulario. Tres de las cuatro familias **no aparecen ni una
  vez** en los 11.
- **`150-P5`** → refutada por **la segunda aguja, y por la razón correcta**: con **techo 2★ en los DOS
  lotes** y **8 de 30 slugs comunes**, `sort=stars` no ordena por antigüedad porque **no ordena por nada**.
  La regla se afina en vez de morir, y gana un indicador barato: **el solapamiento entre lotes**
  ⇒ `Patrón 337`. **El bar no se movió después de ver los datos.**
- **`150-P6`** → **el patrón de la 149 REPLICADO sobre otra pregunta**: el canal WhatsApp del turismo
  público de LATAM es **subnacional**. Caso de laboratorio: **Argentina publica un 0800 nacional y la
  Ciudad de Buenos Aires un WhatsApp**. Mismo país, dos capas, respuesta opuesta. **Consecuencia comercial:
  la entrada barata no es el ministerio, son las secretarías estatales y los entes de ciudad.**

## 🔴 Y el acierto barato que volvió a valer más que la cota cara

**`150-P8` costó 3 consultas y rompió CINCO PASADAS DE DOBLE CERO.** Las consultas globales obligadas
devuelven **nombres de producto** (*FlyAI*, *TravBuddy*, *OTAIP*, *Wander agent*), **no slugs**; cinco
pasadas leyeron «sin slugs» como «sin hallazgos» y escribieron `Patrón 328` (*«el canal no está vacío,
está agotado»*). **Una llamada a `search/repositories` por nombre** devolvió tres repositorios nuevos, en
dominio y con concesión leída en bytes. 🔑 **`Patrón 328` era FALSO y costó cinco pasadas; el diagnóstico
correcto es que el canal estaba SIN TRADUCIR.** ⇒ `Receta P150-2`.

**Y el mismo error, el mismo día, en el canal de fuentes:** el hueco de Chile (`148-G1`) llevaba **nueve
pasadas** declarado como *«sin fuente primaria»* cuando lo medido era *«`curl` da 403 por política de red
de la sesión»*. **`WebSearch` devolvió las páginas de `sernatur.cl`** con el número, el correo, las seis
rutas y el horario. ⇒ `Patrón 338`: **un cero de UN canal no es un cero del mundo.**

## Defectos declarados: **seis, y cinco son el MISMO defecto**

**`150-D1`** 🥇 **el lector devolvió `NINGUNA` en 271 de 271 y el control positivo pasó.** `tr '/' '__'`
traduce **caracteres**, no cadenas: `SET2` se trunca a la longitud de `SET1`, así que `/` → `_` (uno).
Python buscaba `owner__repo`; en disco había `owner_repo`. **No abrió un fichero.** El control positivo
leía `ctrl/pos`, **una ruta escrita a mano que esquiva la resolución bajo prueba**. Guarda añadida: contar
e imprimir los cuerpos abiertos. 🔴 **El daño evitado es el peor posible: 271 repositorios publicados como
«sin licencia».** · **`150-D2`** 🥇 **las frases de concesión vienen PARTIDAS POR SALTO DE LÍNEA**
(*«…binary forms, with or without\nmodification, are permitted…»*): el detector fallaba, **y entonces la
cláusula de reserva ganaba legítimamente** ⇒ `SIN-CONCESION` para **tres BSD-3-Clause permisivas**. **El
error INVERSO, el peligroso.** 🔑 **La regla 2 del sobre hizo su trabajo; lo que falló fue el detector que
la alimenta** ⇒ `Patrón 335`. · **`150-D3`** 🥇 **una regla que yo mismo sellé creó el defecto.** *«Gana el
offset más bajo»* convirtió `green-claims-it` (MIT en `scripts/` + CC-BY-4.0 en el contenido) en **media
licencia**, sin avisar ⇒ `Patrón 339`. · **`150-D4`** `_gpl_version` buscaba `Version 3` **con
mayúscula**; el corpus escribe *«either **version** 3 of the License»* y *«…License **v3.0**»*. **Tres
cuerpos que declaran su versión con toda claridad volvieron sin versión.** Arreglado **después** de leer
los veredictos, y **se comprueba que no mueve ninguno: cambia exactamente 3 celdas, las tres de sufijo**
(`v3_150_antes_de_D4.tsv` queda commiteado al lado para que el `diff` sea auditable).
· **`150-D5`** **el quinto, en el instrumento que auditaba a los otros**: el vocabulario de marcas de
corrección no tenía las frases castellanas con que esta KB se autocorrige (*«mi lector dijo»*,
*«se equivocó»*, *«no AGPL»*, *«dos licencias»*); **5 de 32 parecían contradicciones y eran correcciones.**
· **`150-D6`** **`curl -I` contra `github.com` vuelve a dar 403** (`149-D6` re-medido): el gate de URL del
prompt de ingesta **no se puede correr como el prompt lo pide**; las 28 URL nuevas se verificaron contra
`raw`.

🔑 **`D1`, `D2`, `D3`, `D4` y `D5` son EL MISMO defecto —un matcher literal contra un corpus variable— en
CINCO instrumentos distintos, escritos todos en la pasada que se selló para arreglar ese defecto.** No es
mala suerte: **escribir matchers ES el trabajo, así que la clase de defecto es la clase de trabajo.**

## Huecos

- **`150-G1`** **el censo no es estable dentro de una pasada**: 31 multi-familia en la 149 y **32** en la
  150, porque la 149 lo corrió **antes** de escribir su contenido y la 150 **después**. **Toda cifra de
  censo tiene que citar el commit en que se midió.**
- **`144-G1` sigue abierto, séptima pasada:** el reparto regional no se puede agregar porque la región vive
  en el frontmatter y no en la fila.
- ✅ **`148-G1` (Chile) CERRADO a la décima**, y lo cierra el **canal**, no el código. 🔴 **Con su alcance
  declarado: es el índice de búsqueda citando a `sernatur.cl`, no una lectura directa del sitio.**

## Presupuesto de esta pasada

**≈ 330 sondas** (249 del cache de cuerpos + 8 de recuperación por grafía extra + 14 de controles + 10 de
re-lectura + ~30 de verificación de URL + 15 de los repos nuevos), **8 consultas obligadas** (4 globales en
modo estándar, 4 regionales en modo extendido) + **4 consultas de `150-P6`** + **3 de resolución
nombre→slug** + **4 llamadas a `search/repositories` de `150-P5`**.
**CERO RED** en el censo pre-sello, en `150-P3` y en toda la adjudicación de `150-P1`/`150-P2`/`150-P4`.
🔑 **~330 sondas donde la 149 gastó ~1.750, leyendo los MISMOS cuerpos: la rama y la grafía se leyeron del
TSV que el instrumento viejo ya había registrado, en vez de re-barrerse** (`Receta P150-1`). **Y los 249
cuerpos quedan commiteados, así que la 151 corre su nominación 1 con CERO RED.**

## Fe de erratas de esta pasada, por si la 151 la hereda

**Ninguna cifra publicada se derivó dividiendo objetos distintos** (`Patrón 315`): **91 %** (planificación,
Klook sobre 11.000 viajeros), **~54 %** (han usado alguna vez), **~50 %** (adopción) y **~2 %** (reserva)
**se publican las cuatro y no se deriva ninguna tasa de ellas**; se dice explícitamente que *planificar*,
*haber usado* y *reservar* son tres verbos distintos. **La pareja contradictoria 50 % / 54 % de North
America se publica entera y sin usar**, igual que las dos cifras de República Dominicana (43 % y 27 %) en
la 148, la 149 y ésta. **El 61 % de APAC llega por blog de proveedor y va marcado `[sin verificar]`**,
tercera pasada consecutiva sin conseguir el informe primario. **La encuesta Bandwidth-Cavell de EMEA se
marca como NO sectorial.** **Ninguna referencia nueva va en forma `fichero:línea`** (`Patrón 319`): todas
como **slug + contenido**. **Todas las celdas de ausencia llevan fecha de lectura 2026-12-31**
(`Receta P142-2`), incluidas las cinco del cuadro de WhatsApp y la de
`dingtom336-gif/flyai-plan-japan-travel` (**404 en 10 de 10**). **Las 28 URL nuevas están verificadas
contra `raw.githubusercontent.com`, no contra `github.com`** (`150-D6`). 🔴 **La identidad entre el
*«TravBuddy»* del artículo y `sahil28123/travbuddy_backend` NO está establecida y no se afirma**: los tres
repositorios nuevos se publican por sus propios méritos medidos. 🔴 **`krayinhq/krayin` salió NUEVO y NO se
publicó: es un CRM genérico, fuera del dominio de travel** — la obligación de la 147, cumplida.
🔴 **Ninguno de los 120 repositorios de `150-P5` se publicó como fila de `travel`.**
