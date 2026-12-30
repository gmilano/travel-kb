
## Pasada 137 (2026-12-30) — el hueco de orquestación aérea tiene por fin una plataforma permisiva, y el lector de producción declaraba SIN CONCEDER la vertical insignia de esta tabla

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).

### 1. 🥇🥇 Alta: **OTAIP**, la orquestación de dominio que esta tabla venía declarando vacía

| Plataforma | Repo | Licencia (verificada LEYENDO el fichero) | ★ | Rama por defecto | Stack | Caso de uso |
|------------|------|------------------------------------------|---|------------------|-------|-------------|
| **OTAIP** (Open Travel AI Platform) | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (`LICENSE`, 11357B, familia por CABECERA) | 50 | `main` | TypeScript | Orquestación de agentes por **etapas del ciclo de transacción de viaje**: búsqueda en lenguaje natural → disponibilidad **NDC / GDS / API directa** → tarifa → reglas de tarifa → reserva en vivo. Trae también paquete de alojamiento |

**Por qué importa para un estudio.** Esta tabla publica desde la pasada 125 que el vertical de
viaje no tiene plataforma de **operación aérea** abierta, y recomienda construirla. OTAIP es
Apache-2.0, está vivo (push del **2026-12-29**) y es del mismo autor que
[TelivityAI/haip](https://github.com/TelivityAI/haip), el PMS Apache-2.0 que esta tabla ya
recomienda, conectable por su **Connect API**. ⇒ **El par `haip` + `otaip` cubre alojamiento y aire
bajo una sola licencia permisiva y un solo autor**, que es la combinación más barata de gobernar
en un *engagement*.

🔴 **Declarado con su límite:** las fuentes consultadas dan **70, 75 y 81** agentes para el mismo
proyecto según la página. **Esta tabla no publica ninguna de las tres cifras**: lo verificado es la
licencia, la existencia, la rama y la fecha de push. El recuento de agentes queda como dato de
tercero sin verificar. Y con **50★** es una apuesta temprana, no una base probada: se recomienda
para **piloto**, no para producción de cliente sin revisión.

### 2. 🔴 Corrección al INSTRUMENTO, no a la fila: `Qloapps/QloApps` sí concede

`Qloapps/QloApps` se publica como **OSL-3.0 el core + AFL-3.0 los módulos**, y la fila es correcta.
Lo que estaba roto era el lector: desde la pasada 136 devolvía **`CONCEDE=False`** sobre el
`LICENSE.md` real de este repositorio (10365B, rama por defecto **`develop`**), porque `136-P1`
estrechó el verbo de OSL/AFL para exigir `hereby` y **el articulado de QloApps dice «`Licensor
grants You a worldwide, royalty-free`», sin `hereby`**. Ver `137-D4`. Arreglado en
`compose/lector_concesion_v9.py`: **0 regresiones sobre los 419 cuerpos**, las 10 ganancias de v8
conservadas y **9 controles sobre cuerpos reales del corpus** pasando.

🔑 **La asimetría de licencia de QloApps sigue siendo la clave operativa de esta tabla**: el core es
OSL-3.0 (copyleft fuerte, con cláusula de red) y **los módulos son AFL-3.0 (permisiva)**, así que la
extensión propietaria va en un módulo y nunca en el core.

### 3. 🥇 Cinco repositorios con MÁS DE UNA LICENCIA SEGÚN LA PARTE, barridos a propósito

`137-P2` barrió los 405 cuerpos buscando marcas de alcance. **Cinco repositorios reparten licencia
por partes, y tres no se conocían:**

| repositorio | cómo reparte | consecuencia para un estudio |
|---|---|---|
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | **TRES ejes a la vez**: *«Portions of this software are licensed as follows»* + los ficheros con `.ee.` en el nombre o `.ee` en el directorio **no** están bajo la Sustainable Use License + **el contenido de ramas distintas de `master` no está licenciado** | 🔴 La orquestación que cualquiera pondría en el centro de una solución de viaje **es la que no se puede facturar**. Y el eje **por rama** no lo mira ningún instrumento de licencia conocido |
| [noi-techpark/transmodel-api](https://github.com/noi-techpark/transmodel-api) | 🥇 **NUEVO.** Cabecera **REUSE** en el propio README: `SPDX-FileCopyrightText: NOI Techpark` + `SPDX-License-Identifier: CC0-1.0`, con badge de REUSE Compliance. **El README es CC0-1.0; el código no** | La celda que esta KB publicaba mezclaba la licencia del README (CC0) con la del código (AGPL-3.0 por mención). **Bajo REUSE hay que preguntar por fichero, no por repositorio** |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | 🥇 **NUEVO.** *«This project is dual-licensed under either of: Apache-2.0 (`LICENSE-APACHE`) o MIT (`LICENSE-MIT`) at your option»* | **No es alcance por parte: es DOBLE LICENCIA a elección del receptor.** Es la condición **más permisiva** del corpus — el estudio elige la que le convenga |
| [headwaymaps/headway](https://github.com/headwaymaps/headway) | la app iOS es **AGPL-3.0** (`clients/ios/LICENSE`); el servidor y la web app son **Apache-2.0** | control positivo: el barrido lo encuentra. Corrección publicada por la 136 |
| [public-transport/transitous](https://github.com/public-transport/transitous) | **REUSE**, once licencias; `AGPL-3.0-or-later` para el código, CC0 para el README | control positivo: el barrido lo encuentra |

🔴 **Uno de los tres controles positivos que el sobre declaró NO estaba disponible**: `open-mercato`
es de `retail` y no vive en este corpus. **2 de 3 controles reales, y los 2 dispararon.** Se dice en
vez de contarlo como 3.

### 4. 🔴 Lo que una búsqueda afirmó y el fichero desmiente

| plataforma | lo que dijo la búsqueda | lo que dice el fichero leído |
|---|---|---|
| **Huly** [hcengineering/platform](https://github.com/hcengineering/platform) (28417★) | *«fully open-source under the Apache License 2.0»* | 🔴 **EPL-2.0** — Eclipse Public License 2.0, `LICENSE` de 14197B, familia por TÍTULO. **Copyleft débil por fichero, no Apache.** No entra en esta tabla |

### 5. Bases genéricas que cubren el hueco de ERP/CRM del vertical

| plataforma | repo | licencia (LEÍDA) | rama por defecto | ★ |
|---|---|---|---|---|
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11906B, CABECERA) | 🔴 `trunk` | — |
| **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** (1078B, TÍTULO) | 🔴 `2.2` | 24468 |

Ninguna es de viaje. Entran porque **no existe ERP/CRM de viaje open source permisivo** —cosa que
esta tabla declara desde la 125— y porque la alternativa que ya recomienda (**Odoo**, LGPL-3.0, que
**sí permite módulos propietarios**) tiene copyleft débil. Con OFBiz o Krayin el back-office de
agencia arranca sin copyleft alguno, a cambio de construir el dominio de viaje entero encima.
