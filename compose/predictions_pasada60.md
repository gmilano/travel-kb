---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 60 de `travel`

**Sellado ANTES de la primera `WebSearch` y ANTES de la primera llamada a `search/repositories`.**
Copia fuera del repositorio, re-verificada byte-idéntica con `cmp`. Se publica el **par de hashes**
(blob íntegro / cuerpo sin salto final), obligación 7 heredada de la pasada 59.

## 0. El plano, y por qué éste

🎯 **La nominación de la 59 nombró la LEY, no el ejemplo:** *un solo plano, un solo deber de procedencia
sobre el contenido, y DOS poblaciones que CUMPLEN AMBAS — (i) las que cumplen porque su arquitectura les
obliga a ESCRIBIR la petición y (ii) las que cumplen DELEGANDO en una biblioteca de terceros que trae el
cumplimiento por defecto — midiendo en cada una QUÉ PASA AL CAMBIAR DE PROVEEDOR: si la atribución
sobrevive al cambio de capa.*

**Plano elegido: el contenido METEOROLÓGICO dentro del artefacto de viaje, y su deber de procedencia.**
Honra la ley y **cambia el ejemplo**: la 59 midió un permiso de BASE DE DATOS (`ODbL`) sobre geometría;
ésta mide **datos de agencia meteorológica dentro de planificadores de viaje y servidores MCP**, donde el
deber viene **partido en dos** por proveedores distintos del MISMO plano — y eso es exactamente lo que
`G59-4` declaró IRREALIZABLE sobre OSM (las dos poblaciones no eran disjuntas). Aquí sí lo es:

- **D1 — IDENTIFICACIÓN, que vive EN LA PETICIÓN.** MET Norway (`api.met.no`) y el NWS estadounidense
  (`api.weather.gov`) exigen un `User-Agent` propio e identificable, **y lo hacen cumplir bloqueando**.
- **D2 — ATRIBUCIÓN, que vive EN LA SALIDA.** MET Norway (NLOD / CC BY 4.0), Open-Meteo (CC BY 4.0) y
  OpenWeatherMap (CC BY-SA 4.0) la exigen; **el NWS no la exige: el dato es dominio público federal.**

🥇 **Eso entrega un 2×2 REAL dentro de un solo plano: deber presente / ausente × petición / salida.** El
brazo NWS es un **control de deber AUSENTE** con el mismo dato, el mismo formato y la misma región, que es
la figura que la obligación de `retail` 54 pide y que la 59 no pudo construir.

⛔ **Comprobación de virginidad hecha ANTES de elegir** (grep sobre los 17 `.md` del repo, 59 pasadas):
`locationforecast` **0** · `open-meteo` **0** · `openweathermap` **0** · `api.weather` **0** · `yr.no` **0**
· `NLOD` **0** · `DWD` **0**; `weather` **4** y `met.no` **2**, y las 4 apariciones son **nombres de repo o
un registro meteorológico citado dentro del plano del SEGURO (pasada 12)** — **ninguna como plano de deber
medido**. No está en la lista ⛔ de la 59.

## 1. Regla de clasificación, escrita ANTES de mirar nada (rama (c) pre-declarada)

**Por ÁRBOL (`git ls-tree`) Y POR MANIFIESTO (`requirements.txt`, `pyproject.toml`, `package.json`), nunca
por descripción** (`R58-3`, replicado al 44 %). Dos poblaciones, decididas en este orden:

- **E — ESCRITO:** el artefacto construye la petición él mismo (`requests`, `httpx`, `urllib`, `fetch`,
  `axios`, `curl`) ⇒ **la cadena de identificación y cualquier atribución tienen que estar escritas en un
  fichero suyo**, y se leen por bytes.
- **D — DELEGADO:** el artefacto llama a una biblioteca cliente de terceros (`openmeteo-requests`,
  `pyowm`, `python-weather`, `metno-locationforecast`, `pymetno`, SDK del proveedor) ⇒ **el cumplimiento
  llega en un valor por defecto ajeno**.
- **Desempate:** si el árbol muestra ambos, manda **la ruta que produce el dato que se muestra**. Si no se
  puede adjudicar leyendo el árbol entero, **se adjudica a mano y SE DECLARA EL RECUENTO** (lección propia
  de la 59: la regex sobre el árbol no basta; 9 de 50 filas hubo que leerlas enteras).

**Dos instrumentos distintos para «cambio de capa», y se publican por separado porque NO son lo mismo:**

- **S-estático:** artefactos con **≥2 proveedores meteorológicos en el mismo árbol**. La capa ya cambió.
- **S-dinámico:** artefactos cuyo historial muestra un cambio de proveedor (`git log -S` sobre los nombres
  de host). **Mide la supervivencia en el tiempo, que es lo que la nominación pide literalmente.**

## 2. Umbral por POTENCIA, fijado AQUÍ y antes de contar (obligación 8, que la 59 validó)

- **n ≥ 8 por brazo** para publicar un porcentaje, **más dejar-uno-fuera**. Por debajo de 8 el brazo se
  publica como **listado crudo sin porcentaje**, nunca como tasa.
- 🔴 **RAMA INDECIDIBLE PRE-DECLARADA (a):** si el estrato S-estático no alcanza **n ≥ 8 en total**, el
  instrumento estático pasa a **listado-sólo** y el **dinámico queda como primario**. Si NINGUNO alcanza 8,
  **`R59-1` queda SIN MEDIR otra vez y así se publica** — no se rellena con el estrato basal.
- 🔴 **RAMA INDECIDIBLE PRE-DECLARADA (b), la que pidió la nominación:** si la diferencia de cumplimiento
  BASAL entre E y D supera **25 pp**, la comparación de supervivencia **no se puede leer de frente**; se
  publica sólo la supervivencia **dentro de cada población** y se declara que el contraste entre
  poblaciones mide la base, no la supervivencia.

## 3. Predicciones (`60-P1` … `60-P8`)

- **`60-P1` — las bases NO son iguales.** E cumple D1 (`User-Agent` propio) **≥ 20 pp más** que D.
- **`60-P2` — la dirección de `R59-1`.** Entre los que cambian de capa, **sobrevive E ≥ 60 % y D ≤ 30 %**.
  **Si sobreviven los dos, `R59-1` es una curiosidad de medición y gobierna la MADUREZ, no la
  arquitectura** — y el `Patrón 66` hay que reescribirlo, no matizarlo.
- **`60-P3` — el deber manda sobre la costumbre.** En el brazo con D2 (MET/Open-Meteo/OWM) la atribución
  en la salida será **≥ 25 pp** mayor que en el brazo NWS, que no la debe. 🔴 **Si son iguales, la
  atribución es CULTURA y no respuesta a un deber, y eso refuta de un golpe a toda la familia
  deber⇒artefacto (`R54-1` de `retail` y `R59-1` de aquí).**
- **`60-P4` — D1 se cumple más que D2 en TODO el plano**, porque D1 lo hace cumplir un 403 y D2 no lo hace
  cumplir nadie. **Predigo D1 > D2 por ≥ 30 pp.** 🥇 Si acierta, el vendible no es jurídico: *el deber que
  se cumple es el que rompe el build*.
- **`60-P5` — hay una TERCERA población que la nominación no nombra: el cumplimiento HEREDADO POR COPIA.**
  El *quickstart* oficial de MCP usa `api.weather.gov` con una constante `USER_AGENT`. Predigo **≥ 3
  propietarios distintos** con esa constante byte-idéntica o trivialmente editada. **Mi propia regla la
  archivaría como «escrito» siendo un valor por defecto ajeno**, igual que un `import`: por eso, si
  aparece, **se cuenta APARTE y se publica en la MISMA tabla** (obligación 5 de la 59).
- **`60-P6` — patología de token.** `DWD` (3 car.) y `NLOD` (4 car.) con **frontera de palabra**
  (obligación 4) devolverán mayoría no-meteorológica; predigo **< 20 % en plano** para `DWD`.
- **`60-P7` — el instrumento de licencia.** **≥ 6 longitudes MIT distintas** y **≥ 1 par
  misma-longitud/hash-distinto**; y **≥ 1 blob que cruza de pasada** contra el histórico (`3972dc9744f6`
  GPL-3.0, `cfc7749b96f6` Apache-2.0, `0d96a4ff68ad` AGPL-3.0).
- **`60-P8` — `G60-1`, vigesimoprimera pasada sin fuente primaria.** `api.met.no`, `api.weather.gov`,
  `open-meteo.com` y `openweathermap.org` **no resuelven**, y la causa se diagnostica **con `curl`, no con
  `WebFetch`** (obligación 9: `ENOTFOUND` es la presentación equivocada de un 403).

## 4. Lo que me obligo a publicar aunque me deje mal

1. **Todo recuento de ausencia con su listado crudo al lado** (obligación 2, permanente).
2. **Todo defecto de sonda con su efecto MEDIDO sobre el recuento** (obligación 3): la 59 tuvo cinco y
   sólo dos movieron cifras.
3. **Cuántas filas se adjudicaron a mano** (rama (c)).
4. **El puntero regional RE-DERIVADO con `assert`** antes de insertar, y el nivel de cabecera `####`
   verificado antes (obligación 11). Puntos heredados: **LATAM 10558 · APAC 7907 · EMEA 5420 · NA 2737**.
5. **Si varias predicciones fallan a la vez, buscar el SUPUESTO COMPARTIDO antes de escribir las
   correcciones** (obligación 1, lección central de la 59).
6. **`timeout` en todo clon y toda llamada de red** (obligación 12).
