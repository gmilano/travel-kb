
## Pasada 129 (2026-12-30) — `transitous` entra como base CON SU CONCESIÓN, y el tamaño canónico del CC0 queda zanjado

### 🥇 La fila que faltaba: `public-transport/transitous`, por fin con concesión leída

| Repo | Licencia (LEÍDA, por ruta) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [public-transport/transitous](https://github.com/public-transport/transitous) | **DOBLE, declarada en `REUSE.toml`:** datos `feeds/**.json` → **CC0-1.0** (`LICENSES/CC0-1.0.txt`, 7.048 B, `a2010f343487`) · código → **AGPL-3.0** (cabeceras SPDX `-or-later`; el directorio publica `-only`) | **794** | **2026-12-30** | Agregación GTFS multi-país servida como servicio público, con MOTIS detrás. **Es el padrón de transporte abierto más vivo de EMEA** | **Sí, los DATOS** — CC0 se toma entero. 🔴 **El CÓDIGO no, sin asumir copyleft de red** |

🔴 **Corrige dos pasadas de esta KB** que publicaron *«sin fichero localizable»* para este repo: el
fichero existe, son tres, y ninguno se llama `LICENSE`. **El campo `license` de la API devuelve
`null` para él** (medido), que es exactamente el síntoma de un repositorio REUSE.

### 🥇🥇 `129-P2` — `128-D6` RESUELTO: **7.048 B es la cifra, y 7.047 mide un cuerpo recortado**

Las celdas de esta KB llevaban **las dos** cifras para el mismo texto. Medido sobre los **81 cuerpos
cacheados en `compose/pasada128_cuerpos/`**, **cero red**:

- **16 de 81 son el CC0-1.0 canónico.** **Los 16 miden 7.048 B en caché.**
- **Los 16 reproducen LAS DOS huellas publicadas**: `sha256` **con** salto final = `a2010f343487`
  (**7.048 B**); **sin** él = `6d489af62926` (**7.047 B**).
- Entre los 16 está **`spdx/license-list-data → text/CC0-1.0.txt`**, la publicación canónica:
  **7.048 B, `a2010f343487`.**

🔑 **Un cuerpo, dos convenciones de medida, y la canónica es CON salto: 7.048 B.** Toda celda de esta
KB que diga **7.047 B** midió el cuerpo **sin su último byte** — no se equivoca de licencia, se
equivoca de unidad. ⇒ `Patrón 255`.
✅ **Confirmación cruzada no buscada: el `LICENSES/CC0-1.0.txt` de `transitous` (`129-P3`) mide
7.048 B y `a2010f343487`.** **Dos cotas independientes aterrizan en el mismo byte.**

### 🏗️ Bases genéricas verificadas esta pasada (no son de viaje, y por eso van aquí y no en `agents/`)

| Repo | Licencia (LEÍDA) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (`trunk/LICENSE`, **11.906 B**) | 1.194 | **2026-12-26** | ERP/CRM de la ASF: pedidos, catálogo, contabilidad, almacén. **Sustrato de back-office de turoperador bajo la licencia más cómoda que existe** | Sí — modelo de datos estable sobre el que montar *tools* |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** (`LICENSE`, **1.078 B**, `sha12 a76aa4a4405c`) | **24.465** | 2026-12-28 | CRM Laravel permisivo, el de licencia más limpia del segmento | Sí — MIT sin condiciones |

🔴 **Trampa de slug medida, y habría mandado a un cliente a un repositorio muerto:**
**`apache/ofbiz` NO es `apache/ofbiz-framework`.** El primero tiene **805 estrellas y su último
empuje es de `2020-04-27`** — **seis años y medio**. El segundo es el vivo. **Un roundup que dice
«Apache OFBiz» no distingue los dos, y el nombre corto es el muerto.**
