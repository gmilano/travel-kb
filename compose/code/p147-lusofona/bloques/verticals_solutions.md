
## Pasada 147 (2026-12-31) — El canal obligado vuelve a no traer ninguna plataforma vertical nueva, y lo que trae son dos vendedores que esta KB ya tenía clasificados

> **Censo de ruido #87** (publicación canónica en `agents/trending.md`).

**`147-P4` ACIERTO: global `0` · regional `0`. TERCERA pasada consecutiva de doble cero.**

Las 8 consultas obligadas se corrieron completas (4 globales + 1 por región). La consulta de verticales
—`open source platform travel ERP CRM MIT Apache`— devolvió esto, y **todo estaba ya publicado aquí**
(`grep -rilF` sobre los ocho entregables, recuento al lado):

| candidato del canal | apariciones previas en esta KB | veredicto |
|---|---|---|
| `apache/ofbiz` (Apache-2.0, ERP genérico) | **25** | ya publicado · **no es de travel** |
| ERPNext (GPL-3.0) | — | ya clasificado · **copyleft fuerte, no edificable por encargo** |
| Icaro (GPLv2, agencias de viaje, SourceForge) | **24** | ya publicado · **no está en GitHub** |
| Travilo (SourceForge) | **7** | ya publicado · **licencia nunca confirmada** |
| `travelcrm` (PyPI, Pyramid) | **12** | ya publicado · **licencia nunca confirmada** |
| PHPTRAVELS «open source» | **4** | ya publicado · **material de venta, no repositorio** |

🔴 **El resultado de la consulta de verticales es, por tercera pasada, una lista de cosas que esta KB ya
sabe y de páginas de vendedor.** La propia búsqueda lo reconoce: *«most of the travel-specific results
are vendor marketing»* y *«I found no result that confirms an MIT-licensed travel ERP/CRM platform»*.

### 🔑 Lo que esto confirma sobre el hueco estructural de `travel`, por quinta pasada

**No existe un «Odoo de travel» con licencia permisiva.** La pila vertical de esta industria se reparte
entre:

1. **copyleft fuerte** (ERPNext GPL-3.0, Icaro GPLv2, QloApps/phpVMS en la capa de hospedaje y aviación),
2. **source-available con licencia propia** — y aquí esta KB ya lleva **cuatro** nombradas: `n8n`
   (Sustainable Use), `open-mercato` (Enterprise Module License), **`camunda/camunda` (Camunda License
   1.0, medido en la 146)** y Medusa con su `ENTERPRISE-LICENSE.md`,
3. **estándares de datos genuinamente abiertos** (GTFS, NeTEx, OTA, GBFS, MDS) — que es donde `travel`
   **sí** tiene material Apache/MIT, y es la razón por la que el plano de partida de esta industria son
   **datos y no código** (medido en la 144).

**Para un encargo, la consecuencia operativa no ha cambiado en cinco pasadas:** la capa vertical se
compra o se escribe; lo que se compone en abierto es **la capa de datos y la de agentes**.

### Cero filas nuevas de plataforma vertical en esta pasada

Se dice explícitamente, como hueco informado y no como silencio: **esta pasada no añade ninguna fila a
las tablas de plataforma de este fichero.** Los 6 repositorios nuevos que sí publica (en `agents/top.md`)
son **planificadores de itinerario personales de 0★**, no plataformas, y colocarlos aquí sería subirlos de
categoría para que la tabla pareciera crecer.
