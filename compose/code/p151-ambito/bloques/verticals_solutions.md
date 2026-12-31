
## Pasada 151 (2026-12-31) — **La concesión con ÁMBITO deja de ser una nota al pie: el lector ya devuelve `[(familia, ámbito)]`, y un vertical mal leído por ámbito pone bajo Apache unos esquemas que son Etalab**

> **Ruido #91.** Cuerpos leídos en bytes el 2026-12-31.

La `Receta P149-3` catalogó tres clases de fichero que **no concede una licencia**: **PUNTERO**,
**ALCANCE EN MITADES** e **ÍNDICE**. La 150 cerró con la regla de que *«un catálogo necesita una
columna ¿qué ÁMBITO cubre esta concesión?»*. Esta pasada la columna **existe en código**
(`151-P2`), y lo primero que hace es cambiar dos fichas de este fichero.

| Repo | lo que un lector de UNA familia publica | **lo que devuelve el lector de ÁMBITO (v4)** | consecuencia para una propuesta |
|---|---|---|---|
| [`backmarket-oss/dac7`](https://github.com/backmarket-oss/dac7) | `Apache-2.0` (cosechado del nombre) — o `SIN FAMILIA` con v3 | **3 entradas:** `Apache-2.0`@`cli` · `Etalab-2.0`@`schemas` · `Etalab-2.0`@`examples` | 🔴 **Publicar «Apache-2.0» pone bajo Apache los esquemas fiscales franceses, que son `Etalab-2.0`.** ⚖️ **`Etalab-2.0` obliga a ATRIBUIR la fuente** y no está en ningún vocabulario de la flota. El `LICENSE.md` de la raíz (922 B) **no concede nada: es un mapa de rutas a otras licencias.** |
| [`0lucamarangon-qhse/green-claims-it`](https://github.com/0lucamarangon-qhse/green-claims-it) | `CC-BY-4.0` (v2) o media licencia | **2 entradas:** `MIT`@`green-claims-it/scripts/` · `CC-BY-4.0`@*«Tutto il resto (SKILL.md, references/, assets/, README e documentazione)»* | **El código es reutilizable sin condiciones; el CONTENIDO obliga a atribuir.** Publicar sólo una de las dos mitades pierde justamente la que trae deber. |

🔴 **Y el cuerpo está en ITALIANO** (*«Questo repository usa due licenze»*, *«cartella»*,
*«Tutto il resto»*). `retail` nominó para su pasada 90 *«añadir español y portugués al
clasificador de familias»*; **aquí el idioma que rompía el ámbito era el italiano.** 🔑 **La
lección general no es «añádase el idioma X»: es que el ÁMBITO se declara en la lengua del autor
mientras que la FAMILIA se declara casi siempre en inglés, y por eso un lector puede acertar la
familia y perder el ámbito en el mismo fichero.**

### 🔴 El CRM vertical de travel que existe, con concesión legible, y que está muerto

El hueco *«no existe ERP/CRM de travel open source permisivo»* que esta KB cubre con **Odoo +
módulos** sigue abierto, pero ya no por ausencia total:

| Plataforma | Repo | Licencia (leída) | ★ / último push | Lectura |
|---|---|---|---|---|
| **travelcrm** | [`mazvv/travelcrm`](https://github.com/mazvv/travelcrm) | **GPL-3.0** (`master/LICENSE.txt`, 35.147 B) | 33★ / **2020-04-02** | CRM de agencia de viajes en Python/Pyramid. **80 meses sin push.** Sirve como **modelo de dominio** (qué entidades modela una agencia: proveedores, reservas, pagos, comisiones) y **no** como base de código. **GPL-3.0 además impide el módulo propietario que Odoo (LGPL-3.0) sí permite** — y ésa es la razón por la que la recomendación de este fichero NO cambia. |
| **opentravel-crm** | [`IamWarlock/opentravel-crm`](https://github.com/IamWarlock/opentravel-crm) | **MIT** (`main/LICENSE`, 1.067 B) | 1★ / 2026-12-08 | CRM y gestión para agencias, tour operadores y DMC. **Ya estaba catalogado por una pasada anterior** (`agents/top.md`, `agents/trending.md`, `repos/trending.md`) — **se re-cita aquí sólo para dejar dicho que 1★ no es una base de plataforma**, por la misma regla con la que la 150 retiró `OpenHotelFR`. |

✅ **Lo que NO cambia, y conviene que se lea:** **QloApps** (OSL-3.0 core + AFL-3.0 módulos),
**Odoo** (LGPL-3.0, módulo propietario permitido) y **TREK** (AGPL-3.0, prohibido para SaaS a
cliente) siguen siendo la recomendación. **Ninguna de las dos filas de arriba las desplaza, y
decirlo explícitamente es parte del dato.**
