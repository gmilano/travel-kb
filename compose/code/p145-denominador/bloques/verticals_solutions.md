
## Pasada 145 (2026-12-31) — tres filas de este fichero se parten en seis, y la asimetría que escondían cambia el veredicto de encargo de dos de ellas

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`). **Cero filas nuevas de
> plataforma: séptima pasada consecutiva con el mismo resultado de canal.**

### Las tres particiones, con la consecuencia de encargo delante

Las filas `:3318`, `:3372` y `:5484` llevaban **dos repositorios en una celda**. Partidas (`parte145.py`,
con el número de `|` del separador de cada tabla comprobado antes de escribir y el número de líneas del
fichero después: **6.367 → 6.370, +3, exactamente los repositorios separados**):

| fila vieja | qué publicaba | qué dice ahora, con los dos ficheros leídos |
|---|---|---|
| `:3318` IWXXM + BUFR4 | `🔴 sin licencia · MIT (1.083 B)` **en una celda** | **IWXXM: 0 de 32 rutas. BUFR4: MIT, 1.083 B.** El MIT era de BUFR4; la ausencia, de IWXXM — **y IWXXM es el que la norma obliga a usar** |
| `:3372` DATEX-II modelo + extensiones | `SIN FICHERO DE LICENCIA` para los dos juntos | **Los dos, por separado: 0 de 32 rutas cada uno.** El veredicto era correcto y ahora tiene sujeto |
| `:5484` workspaces backend + frontend | `LICENSE.template → MIT` y *«sigue siendo medio stack»* en una subordinada | 🔴 **backend MIT (1.074 B) · frontend 0 de 41 rutas, rama `develop`.** No es «medio stack»: **la mitad cliente no es redistribuible** |

### Nueve filas de este fichero ahora nombran la obligación que heredan

De las 103 anotadas por `145-P5`, **9 están en este fichero**. Y aquí la corrección `145-D4` importa
más que en ningún otro sitio, porque este fichero recomienda **plataformas que se despliegan**: una
fila que dice `CC-BY-SA` no obliga a lo mismo que una que **consume datos de OpenStreetMap**. Las
primeras llevan ahora `⚖️ Obligación de producto`; las segundas, `⚖️ Obligación sobre el DATO (no sobre
esta licencia)`, que dice explícitamente que **la licencia del repositorio es otra y está en su propia
celda**.

### Lo que el canal devolvió, séptima pasada igual

| fuente | qué es | por qué no entra |
|---|---|---|
| `PHPTravels` | material comercial de proveedor que menciona MIT/GPL/Apache *en general* | **séptima pasada**: una mención genérica en marketing no es una concesión |
| `HAIP` (SourceForge, Apache-2.0) | PMS hotelero | **ya está en esta KB** |
| `QloApps` | PMS + booking engine | **ya está en esta KB** (OSL-3.0 core + AFL-3.0 módulos) |
| `Icaro` (SourceForge) | agencia y turoperador | **GPLv2**: copyleft fuerte, no es base para un entregable propietario |
| `Travilo` (SourceForge) | booking + ticketing + B2B + CRM | **sin licencia en los resultados, quinta pasada consecutiva** |
| `tourgeek/tourgeek` | sistema de turoperador open source | **ya está en esta KB** (`verticals/solutions.md:5678`) — el canal lo devuelve como si fuera nuevo |
| `OpenClaw` · `Hermes` · `OpenHands` · `browser-use` · `LangChain` · `CrewAI` | agentes y frameworks generalistas, MIT/Apache | 🔴 **no son de travel.** La obligación sellada de esta pasada: **un repo verificado que no es de travel NO entra, aunque la licencia esté leída** |

🔑 **Séptima pasada con el mismo resultado y la lectura ya no es «el canal mide la consulta».** Esta
pasada midió las **ocho** consultas obligadas y **ninguna**, global o regional, devolvió un repositorio
que esta KB no tuviera (`145-P6`, REFUTADA). **Es la primera vez que las dos mitades del canal
obligado salen a cero a la vez.** Lo que sí devolvió algo fue **el censo de ruido en portugués**: cuatro
repositorios verificados leyendo su fichero, ninguno de los cuales llega a 13★. ⇒ el valor de esta KB
**ya no está en añadir filas, está en corregir las publicadas**, y esta pasada toca **112** (103
anotadas + 6 nacidas de 3 particiones + 3 bloques de denominador).
