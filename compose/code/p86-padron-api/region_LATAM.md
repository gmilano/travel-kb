
### Añadido pasada 86 (2026-12-28) — LATAM: 🥇🥇🥇 **TRES países, UNA región, UN oficio — y el código sigue a la API, no al país. La confusión de la pasada 85 queda ROTA aquí**

**Esto es el entregable de la pasada.** La 85 publicó el `Patrón 100` («el padrón legible fabrica
ecosistema») con **`n=5`, cuatro celdas en EMEA/NA y la única celda con API en LATAM** — y lo dijo de sí
misma: **API y región estaban confundidas.** Se rompen **manteniendo la región constante**:

| padrón | país | emisor | acceso por máquina | repos del padrón | código real leído |
|---|---|---|---|---:|---:|
| **Cadastur** | Brasil | Ministério do Turismo | 🟢 **API pública** | **14** | **7 código** (p85) |
| **RNT** | Colombia | **MinCIT**, dataset `thwd-ivmp` en `datos.gov.co` (Socrata) | 🟢 **dataset descargable** | **10** | **4 código, 1 MIT** |
| **RNT** | México | **SECTUR** | 🔴 **buscador web, SIN dataset** | **0** | **0** |

✅ **Controles positivos en el MISMO índice, pegados al cero** (obligación 63, el cero acota los
metadatos): **`turismo mexico` → 62** y **`sectur` → 56**. ⇒ ***!!! **EL CERO DE MÉXICO NO ES UN CERO DE
MÉXICO: el índice devuelve 62 repositorios de turismo mexicano. Es un cero DEL PADRÓN.*** !!!***
✅ Control negativo: `zzyzx inexistente qqq` → **0**.

🔑 ***!!! **MISMA REGIÓN. MISMO OFICIO (prestador de servicios turísticos). MISMO TIPO DE OBLIGACIÓN
(inscripción obligatoria con certificado). LA API VARÍA Y EL CÓDIGO VARÍA CON ELLA.** Eso es exactamente
la separación que `86-P1` vino a buscar, y **deja «Brasil publica datos abiertos» sin trabajo que hacer en
la explicación**: México también es LATAM, también es grande, también obliga — **y no publica el padrón
como dato.*** !!!***

**Cifras de población obligada, cada una con el PROGRAMA que la emite** (obligación 60):

| población obligada | programa que la emite | clase | código |
|---|---|---:|---:|
| **50.494** agencias activas | **Cadastur, Ministério do Turismo** (Brasil) | 10⁴–10⁵ | 14 repos, 3 MIT |
| **+28.000** prestadores inscritos | **RNT, SECTUR** (México) — boletín de `gob.mx`, al **31-jul-2021** | **10⁴** | **0** |
| **47.819** guías | **Cadastur** (Brasil), otra categoría del mismo padrón | 10⁴ | **0 dirigido a la categoría** |
| *128.700+ establecimientos activos* | **un vendedor de scraping (Apify)**, NO el emisor | — | 🔴 **[sin verificar — no se usa]** |

🔴 **La cifra de México es del EMISOR pero tiene cinco años** (boletín de SECTUR, dato al 31-jul-2021, que
reporta un alza de más del 40 % desde los 19.900 de dic-2018). **Se usa SÓLO para asignar CLASE (10⁴), que
es robusta a un error de miles**, y **no para ninguna conclusión que dependa del dígito** (`G86-2`).
🔴 **Y la cifra de 128.700 de Colombia NO SE USA: la publica un actor de Apify que vende el scraping del
RNT, es decir, un interesado en que el padrón parezca grande.** ⚠️ **El dato oficial no se pudo leer
porque `www.datos.gov.co` no es alcanzable desde este entorno** (`G86-3`).

**Dos cosas más que mide esta celda y que no son el titular:**

- 🥇 **Perú puso un asistente conversacional de AI en su plataforma OFICIAL de turismo el 7-abr-2026** y lo
  presentó como el primero de Sudamérica integrado en una plataforma nacional de turismo. Chile tiene
  asistente AI en su app de viaje. ⇒ **El Estado de la región SÍ pone AI de cara al viajero — y sigue sin
  poner código del padrón** (`86-P6`, ver `intel/trends.md`).
- 🟡 **No se halló norma de IA específica de viaje en LATAM** (Brasil, México, Colombia): **OCTAVA pasada
  consecutiva** (`G86-1`). ⚠️ **Hueco de búsqueda, no prueba de inexistencia.** **El único marco citado por
  las fuentes de la región sigue siendo el Reglamento de IA de la UE.**
