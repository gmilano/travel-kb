---
industry: travel
region: Global
updated: 2026-12-17
---

# Sobre sellado — pasada 76 (2026-12-17)

**Plano:** AIS marítimo — portabilidad obligatoria por **SOLAS V/19**, formato de mensaje por
**ITU-R M.1371**, agregación europea por la **Directiva 2002/59/CE (SafeSeaNet/EMSA)**.
**Plano hermano YA MEDIDO en esta KB (no se re-censa):** ADS-B / `dump1090` / OpenSky.

**Por qué este plano y con qué conocimiento previo.** La pasada 72 lo **descartó por medición**
(`intel/trends.md:13869` y `:14263`: «`pyais` 17, `\bAIS\b` 26, decodificadores censados con licencia leída
— **no es virgen, pero tampoco está medido como plano; si alguna pasada lo reabre, que sea sabiendo las dos
cosas**»). **Se reabre A SABIENDAS DE LAS DOS COSAS** y por una razón que no existía entonces: la
**nominación de la pasada 75** pide distinguir **qué CLASE de consumidor** produce el ecosistema
(**C1** regulado obligado · **C2** proveedor de herramienta · **C3** aficionado con acceso al dato), y su
rama indecidible **(a)** exige **≥2 planos con las tres clases presentes a la vez**. AIS es el **único**
plano de `travel` donde la señal es **capturable sin contrato** (igual que ADS-B) **y** existe un
**obligado** (buque SOLAS) **y** un **mercado de pago** (MarineTraffic/VesselFinder/Spire). Con ADS-B ya
medido, **(a) no se dispara**.

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**

## Qué se mide PRIMERO (obligación 12 — se sella el ORDEN, no el SIGNO)

**`76-P1`.** Se mide **primero** la **composición por clase** (C1/C2/C3) de la cabeza del censo AIS,
asignada **sólo por afiliación escrita en el propio repositorio** (`G75-1` sigue vivo: `gh api users/{login}`
denegado), y **sólo después** la tasa de concesión de licencia. **NO se sella qué clase gana.**

## Predicciones de FORMA (ley de la pasada 53: sella formas, no cifras)

**`76-P2`.** La fila 1 por estrellas del plano **NO** la publica un **C1** (Estado de abanderamiento,
autoridad portuaria, EMSA, guardia costera). Población n≥20. **Falsable** si un C1 ocupa el rango 1.

**`76-P3`.** **C3 está PRESENTE** con **≥1 repo de licencia permisiva (MIT/Apache/BSD) leída POR BYTES**.
**Falsable** si C3 = 0 repos, o si todo C3 resulta sin licencia o copyleft.

**`76-P4` — CELDA NOMBRADA POR ADELANTADO (de la propia nominación).** «Una norma con ecosistema sostenido
**sólo** por aficionados, **sin** regulado **ni** proveedor». Predigo que en AIS **esta celda está OCUPADA**
(C3 sostiene, C1 no publica). ⚠️ **Consecuencia pre-declarada, tal y como la fijó la nominación: si está
ocupada, (C1) y (C2) quedan ACOTADAS; si está vacía, NO prueba ninguna de las tres.**

**`76-P5` — RAZÓN CON SU COTA DECLARADA (obligación 16, nacida del `75-P2` imposible).** La fracción de
repos del plano publicados por un **C1** será **≤ 10 %**. **Cota:** es una **proporción acotada en [0,1]**;
con denominador **n≥20** medido, un solo C1 mueve ≤5 pp, luego **la afirmación ES decidible**. Si el censo
cierra con **n<20**, la predicción se declara **INFRAPOTENTE**, no se fuerza.

**`76-P6` — ÚLTIMA VEZ QUE SE GASTA SELLO EN ESTO.** De `imo.org`, `emsa.europa.eu`, `itu.int` y
`navcen.uscg.gov`, **≥3 de 4** serán rechazados por la red (`connect_rejected` / 403). 🔴 **Si acierta, la
pregunta se RETIRA: los hosts bloqueados son un AJUSTE DE ENTORNO, no una tarea de investigación** (precedente
de `retail` 59, que la declaró última y la pagó).

**`76-P7` — SE EJECUTA, NO SE PREDICE** (ley «ejecutar paga, predecir cuesta»). **No** se apuesta el anclaje
MIT de 1.020 B / `fe2a9817987f`: se **ejecuta** el instrumento ya commiteado sobre los ficheros MIT nuevos de
esta pasada. Cualquier divergencia obliga a **localizar y leer el byte divergente** (obligación 7) antes de
levantar alarma.

**`76-P8` — RUIDO, CON SU RAMA INDECIDIBLE DECLARADA (obligación 17: defender la CLASE, no el caso).**
`ais in:name` como **subcadena** frente a `\bAIS\b` **sensible a caso**: razón **≥5×**. **Cota y rama:** si
el denominador (aciertos con límite de palabra **y** co-ocurrencia temática) sale **0**, la razón es
**indefinida** y se publica como **INDECIDIBLE**, no como ∞ — ésta es la *otra* cota de la misma operación
que tumbó a `75-P2`, revisada aquí **como clase** y no como caso. Discriminadores obligatorios: límite de
palabra **+** sensibilidad a caso **+** co-ocurrencia (`vessel|marine|maritime|NMEA|AIVDM`). Contaminante
esperado y nombrado: **`ais` es sílaba corriente en francés, portugués y español** (`mais`, `jamais`,
`país`, `pais`) y **`AIS` es acrónimo médico** (*Abbreviated Injury Scale*) y **de software**.

**`76-P9` — CERO REGIONAL CON SU CONTROL INTRA-REGIÓN (obligación 9).** LATAM cerrará con **0** repos del
plano con afiliación documentada, **y los controles nativos ASCII-PLEGADOS** (regla `retail` #12: GitHub no
admite `ñ`/acentos en nombres) **no reproducirán el cero** como cero de idioma: se prueban
`trafico maritimo`, `posicionamiento buques`, `praticagem`, `capitania puertos`. **Falsable** si aparece ≥1
repo LATAM en plano, o si los 4 controles dan 0 (⇒ sería cero de IDIOMA y la lectura regional se anula).

**`76-P10` — EL EMISOR PUBLICA (existencia y magnitud; NO el signo, obligación 12).** De
{**IMO**, **EMSA**, **ITU**, **USCG/NAVCEN**}, **a lo sumo UNO** tiene ≥1 activo abierto **en plano**.
**NO se sella cuál.** (Continúa `G75-7`: 0 de 2 en EUROCONTROL, 0 en ATA/A4A, 0 en ASD/AIA, 0 en IATA.)

**`76-P11` — CONTRASTE ENTRE HERMANOS.** La **tasa de concesión de licencia** del plano AIS será **MAYOR**
que la de la capa del DEBER medida en `travel` 53 (**26,7 %**, 8 de 30), porque AIS lo escriben
**decodificadores de protocolo** y no **individuos rascando su propio picor**. **Cota:** proporción en [0,1],
denominador n≥20 ⇒ decidible.

## Cláusula de inmedibilidad (obligatoria — y se LEEN sus filas aunque «falle», ley de la pasada 53)

Compuestos inventados, esperando cero: `ais message decoder compliance`, `vessel position obligation
tracking`, `solas carriage audit`, `port state control tracking`. ⚠️ **Si alguno devuelve >0 se leen sus filas
una a una: un compuesto que nadie usa como nombre de proyecto describe bien LA FUNCIÓN y mal LA MODA.**

## Lo que NO se promedia

Se mide por región y **NO se promedia** (heredada; ha cobrado cinco pasadas seguidas). Las contradicciones
entre fuentes **se publican enteras**, sin promediar (precedente `G75-6`, la contradicción chilena).
