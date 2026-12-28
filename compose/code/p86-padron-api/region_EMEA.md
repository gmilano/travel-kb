
### Añadido pasada 86 (2026-12-28) — EMEA: 🥇🥇 **Dinamarca y Países Bajos publican dato abierto de primer nivel y su padrón de viaje tiene CERO código — el país abierto NO hace legible al padrón**

**El hallazgo de la pasada, y es un control positivo el que lo produce, no una ausencia.**
La pasada 85 cerró con `1.624` titulares ATOL y cero código, y dejó abierta la lectura cómoda de que
*«Brasil publica datos abiertos y Europa no»*. **Esta pasada la mata con el índice en la mano:**

| padrón de garantía de viaje | país | acceso por máquina | repos del padrón | 🔎 **dato abierto del MISMO país** |
|---|---|---|---:|---:|
| **Rejsegarantifonden** | Dinamarca | buscador de consumidor | **0** | **`datafordeler denmark` → 6** |
| **SGR reisgarantie** / `garantiefonds reizen` | Países Bajos | buscador de consumidor | **0** | **`pdok nederland` → 7** |
| **ATOL** (1.624 titulares) | Reino Unido | buscador de consumidor | **0** (p85) | `org:alphagov travel` → **4, todos MIT** |
| `resegarantilagen` / `kammarkollegiet` | Suecia | — | **0** / 1 (ajeno) | — |
| `reisegarantifondet` / `pakkereiser` | Noruega | — | **0** | — |

🔑 ***!!! **DINAMARCA Y PAÍSES BAJOS ESTÁN ENTRE LOS ESTADOS CON LA INFRAESTRUCTURA DE DATO ABIERTO MÁS
MADURA DEL MUNDO —Datafordeler y PDOK, con 6 y 7 repositorios en ESTE MISMO ÍNDICE— Y SU PADRÓN DE
GARANTÍA DE VIAJE TIENE CERO.*** !!!*** ⇒ **La apertura de datos del PAÍS no se propaga al PADRÓN.** La
API tiene que estar **sobre el padrón**, no en el país. 📌 **Esto convierte el `Patrón 100` en algo
accionable: no se pregunta «¿este país publica datos?» —se pregunta «¿ESTE registro tiene endpoint?».**

✅ **Control positivo del canal, al lado del cero** (obligación 63): el Reino Unido **sí** publica código de
viaje —`alphagov/travel-advice-publisher` (MIT, 8★), `alphagov/fco` (MIT, 4★),
`alphagov/foreign-travel-content-checker` (MIT, 0★)— **y los tres son AVISO DE VIAJE AL CIUDADANO, ninguno
es el padrón ATOL.** ⇒ **El Estado publica código del viaje que ACONSEJA y no del viaje que REGULA.**

⚠️ **Límite declarado, y es el mismo de la 85 agravado:** `www.caa.co.uk`, `www.sgr.nl` y
`www.rejsegarantifonden.dk` **no son alcanzables desde este entorno** (`connect_rejected`, HTTP 403 de la
política de red — **no es inexistencia**, obligación 9). **El acceso «buscador de consumidor» de la tabla
se afirma por fuente secundaria y por la ausencia de dataset en los índices, NO por lectura del sitio.**
