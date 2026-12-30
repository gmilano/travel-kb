
## Pasada 130 (2026-12-30) — una plataforma vertical nueva, y la primera cuya concesión es canónica byte a byte

| Plataforma | Repo | Licencia (verificada) | Stars | Último push | Stack | Caso de uso |
|------------|------|----------------------|-------|-------------|-------|-------------|
| **OTAIP** (Open Travel AI Platform) | [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | **Apache-2.0** · `LICENSE` **11.357 B** — **el texto canónico de SPDX byte a byte** (`sha256` del canónico = el del fichero) | 50 | **2026-12-29** | TypeScript | **Orquestación de agentes para OPERACIONES de viaje**: 70 agentes repartidos en **10 etapas del ciclo de la transacción** (inspiración → reserva → servicio → posventa). **Es la primera pieza de esta KB que modela la TRANSACCIÓN entera y no un tramo.** 🔴 **Se declara «open core»: Apache-2.0 cubre lo publicado; lo que haya detrás del core no lo dice este fichero.** Mismo autor que **`TelivityAI/haip`**, el PMS que esta KB ya recomienda ⇒ **se pueden componer con un solo proveedor** |

### Por qué OTAIP entra en `verticals/` y no en `agents/`

Las filas de `agents/top.md` son **piezas**: un planificador, un MCP de hoteles, un *skill* de
reserva. OTAIP es **el armazón donde esas piezas encajan**, y ése es el criterio de este fichero:
*algo que ya opera, no un framework vacío*. 🔑 **Con `haip` (PMS, Apache-2.0, API-first) del mismo
autor, es la primera vez que esta KB puede proponer back-office y orquestación de agentes bajo la
MISMA licencia permisiva y el MISMO mantenedor** — que es exactamente lo que falta cuando hay que
explicarle a legales por qué un piloto toca cuatro repositorios con cuatro licencias.
🔴 **Y la advertencia que va con ello: un solo mantenedor para dos piezas del stack es también un
solo punto de fallo. 50★ y 60★ no son una comunidad.**

### 🔴 Lo que NO entra, y la razón es la misma de siempre

[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) se anuncia como *«travel CRM
extension for SuiteCRM, distributed under the MIT License»*. **404 en las 19 grafías** (las 15 de la
129 más `.reuse/dep5` y tres rutas de `LICENSES/`), y `ls-remote` sirve el repo: **existe y no
concede nada.** Sin concesión = **todos los derechos reservados**, y una extensión de CRM es
precisamente lo que un engagement querría modificar.
🔑 **Segunda pasada seguida con el mismo patrón** (`yealexchen/flyai` en la 128, `MikkoParkkola/trvl`
en la 129): **la prosa que nombra una familia y el fichero que la otorga son dos cosas distintas, y
en el vertical de viaje la prosa gana por goleada en los *roundups*.**
