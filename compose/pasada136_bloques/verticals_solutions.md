
## Pasada 136 (2026-12-30) — La capa de orquestación que todo el mundo pondría en el centro es la que NO se puede facturar

Esta tabla lleva pasadas recomendando plataformas reales personalizables con IA encima. La pasada
136 no añade plataformas nuevas (canal saturado); añade **la columna que faltaba: si el estudio
puede cobrar por entregarla**.

### Las verticales y piezas de orquestación, por lo que permiten FACTURAR

| plataforma / pieza | papel en una solución de viaje | licencia LEÍDA | ¿entregable a cliente? |
|--------------------|--------------------------------|----------------|------------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) (216.049★) | orquestación de flujos, el pegamento por defecto entre PMS/OTA/CRM y agentes | **`Sustainable Use License`** | 🔴 **NO** — y además excluye por **ruta**: ficheros con `.ee.` en el nombre o `.ee` en el directorio **no están bajo la SUL**, y el contenido de ramas distintas de la principal **no está licenciado** |
| [`IamWarlock/opentravel-crm`](https://github.com/IamWarlock/opentravel-crm) | CRM específico de viaje | MIT (vía README, **no** fichero propio) | ✅ sí, con la reserva de que la declaración vive en el README |
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | motor de reserva/carrito reutilizable para paquetes | MIT | ✅ sí |
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | ERP completo, módulos de reserva y facturación | Apache-2.0 — ⚠️ **declarada por terceros, fichero NO leído** (no está en el corpus) | ✅ probable, **verificar antes de proponer** |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | CRM ligero PHP para agencia pequeña | MIT — ⚠️ **declarada por terceros, fichero NO leído** | ✅ probable, **verificar antes de proponer** |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | ruteo multimodal | **`GPL-3.0`** (`LICENSE`) **+ `LGPL`** (`LICENSE.LESSER`) **+ Apache-2.0** en `NOTICE.md` (atribuciones de terceros) | ⚠️ copyleft fuerte — **tres ficheros, tres respuestas** |
| [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | stack de mapas autoalojado | 🥇 **`Apache-2.0` el servidor y la web app** · **`AGPL-3.0` sólo la app iOS** (`clients/ios/LICENSE`) | ✅ **SÍ el servidor y la web** · ⚠️ sólo iOS es copyleft de red |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | envoltorio NeTEx/SIRI sobre Open Data Hub | **AGPL-3.0 el código** · CC0-1.0 la documentación | ⚠️ manda el AGPL del **código** |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | conciliación bancaria CAMT.053 para liquidación de agencia | **`Apache-2.0 OR MIT`** (dual) | ✅ **sí, y a elección del receptor** |

### 🔴 La lectura que un estudio necesita antes de la primera reunión

**La pieza más estrellada de toda esta tabla — por dos órdenes de magnitud — es la única cuya
licencia prohíbe el modelo de negocio del estudio.** `n8n` tiene 216.049 estrellas; el segundo de
esta lista no llega a 2.000. Un arquitecto que elige «lo más adoptado» elige, sin saberlo, **lo
único que no puede entregar**.

Y el aviso que da el ecosistema es **exactamente el contrario del correcto**:
`gh api search/repositories` devuelve **`NOASSERTION`** para `n8n`, que se lee como *«no consta
licencia»* — cuando lo que consta es una licencia **que sí permite usar y no permite revender**.

⇒ **Sustituciones concretas, si el patrón necesita orquestación facturable:**

| si pensabas en | pon | licencia |
|----------------|-----|----------|
| `n8n` para orquestar flujos | [`apache/airflow`](https://github.com/apache/airflow) o [`PrefectHQ/prefect`](https://github.com/PrefectHQ/prefect) | Apache-2.0 |
| `n8n` para agentes con herramientas | [`langchain-ai/langchain`](https://github.com/langchain-ai/langchain) | MIT |
| un dashboard sobre PolyForm/Elastic | reescribir la capa; **el prototipo no es entregable** | — |

### 🥇🥇 `headwaymaps/headway`: el caso que corrige a esta propia tabla, hallado al verificarla

Este bloque iba a publicar **«`headway` → AGPL-3.0 → copyleft de red»**, que es lo que concluye
cualquier canal que lea la **mención** del README. Leídos los ficheros:

| byte | qué dice |
|------|----------|
| `LICENSE` (raíz) **línea 2** | `Apache License · Version 2.0, January 2004` — el texto íntegro |
| `README.md` **línea 39** | *«The Headway server and web app are available freely under the terms of the **Apache License, version 2.0**. The Headway **iOS app** is licensed under the **GNU Affero General Public License, version 3.0** (`clients/ios/LICENSE`).»* |

⇒ **Dos licencias partidas POR DIRECTORIO.** El servidor y la web app — que es el 100 % de lo que
un estudio desplegaría para un cliente — son **Apache-2.0 y facturables**. Sólo el cliente iOS es
AGPL-3.0. **Publicarlo como «AGPL-3.0» habría descartado de una propuesta la pieza de mapas
autoalojados más completa que tiene esta KB, por una licencia que no alcanza a la parte que se
usa.**

🔴 **Es el error en la dirección RESTRICTIVA, el raro en esta flota**, y lo cazó verificar la tabla
contra los cuerpos antes de publicarla, no después.

🔑 **Y la regla de método, que es lo que se reutiliza:** **lee el fichero de concesión antes de
dibujar la arquitectura, no después.** Las nueve licencias de esta pasada llevaban publicadas
varias pasadas en el cajón de «sin concesión localizable»; ninguna consulta de mercado las habría
sacado de ahí, porque el dato no está en el mercado: **está en el `LICENSE` del repositorio.**
