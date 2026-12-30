
## Pasada 129 (2026-12-30) — el padrón de transporte abierto se puede tomar entero; la plataforma «Apache» no era Apache

### 🥇 `public-transport/transitous` pasa de «sin concesión» a **base utilizable, con la línea trazada**

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **Transitous** | [`public-transport/transitous`](https://github.com/public-transport/transitous) | **Datos CC0-1.0 · código AGPL-3.0** (`REUSE.toml`, leído) | **794** | Python + MOTIS, despliegue Ansible | Agregación GTFS multi-país. **Se toma el catálogo de *feeds* (CC0, sin atribución) y se deja el código fuera del binario entregado.** 🔑 **La licencia parte el repositorio en dos y hay que respetarlo en el empaquetado, no en el contrato** |
| **Huly** | [`hcengineering/platform`](https://github.com/hcengineering/platform) | 🔴 **EPL-2.0** (`LICENSE` **14.197 B**, `sha12 8c349f80764d`) — **NO Apache-2.0** | **28.413** | TypeScript, Node | Suite de gestión (proyectos, CRM, RRHH) como back-office de agencia. 🔴 **El roundup que la recomienda dice *«fully open-source under the Apache License 2.0»*; el fichero dice Eclipse Public License v2.0.** **EPL-2.0 es copyleft por FICHERO: modificar un fuente obliga a publicar ESE fuente.** Usable, pero el pliego debe decirlo |
| **Krayin CRM** | [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** (`LICENSE` 1.078 B) | **24.465** | PHP/Laravel, MySQL | CRM de agencia de viajes sin condición de copyleft. **La alternativa permisiva a Huly, y la diferencia de licencia es el argumento** |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`trunk/LICENSE` 11.906 B) | 1.194 | Java, Groovy | Back-office de turoperador. 🔴 **Usar `ofbiz-framework`: `apache/ofbiz` lleva muerto desde `2020-04-27`** |

🔑 **Las tres plataformas genéricas de esta tabla cubren el hueco que esta KB lleva midiendo desde
el principio —no existe un ERP de viaje open source— y la variable que las separa NO es la
funcionalidad, es la licencia: MIT (Krayin) < Apache-2.0 (OFBiz) < EPL-2.0 (Huly) < AGPL (el código
de Transitous).** Para un entregable cerrado a cliente, ese orden ES el orden de preferencia.

### 🔴 Lo que NO entra en la tabla, con el motivo leído

- **`MikkoParkkola/trvl`** — **`PolyForm Noncommercial License 1.0.0`** (4.623 B, leído). **Prohíbe
  el uso comercial.** No es candidato para ningún engagement, por capaz que sea el agente.
  🔑 **Y el aviso que importa: el lector de esta KB le asigna `familia: None` y la API
  `NOASSERTION`. Una licencia que prohíbe lo único que un estudio quiere hacer queda archivada
  exactamente igual que un fichero ausente.**
- **`michaelpersonal/trip-optimizer`** — **404 en 15 grafías** con el repo vivo: sin concesión.
