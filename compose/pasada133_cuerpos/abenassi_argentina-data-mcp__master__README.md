# Argentina Data MCP

Datos públicos argentinos, actualizados y desde fuentes oficiales, para tu asistente de IA: dólar, inflación e IPC de INDEC, series del BCRA, monotributo y datos tributarios, padrón de ARCA por CUIT, Boletín Oficial e InfoLeg, precios de supermercados, combustibles, comercio exterior, Censo 2022 y elecciones.

Es un **servicio hospedado**: no hay nada que instalar. Conectás Claude, ChatGPT o tu agente a una URL y preguntás.

### 🌐 **[argdata.com.ar](https://argdata.com.ar)**

[Conectar](https://argdata.com.ar/conectar/) · [Qué datos hay](https://argdata.com.ar/datos/) · [Para quién](https://argdata.com.ar/para/) · [📊 Status](https://stats.uptimerobot.com/lTLP3Efkud) · [✉️ hola@argentinadata.mymcps.dev](mailto:hola@argentinadata.mymcps.dev)

**In English:** Argentina Data MCP is a hosted MCP server and REST API with up-to-date official Argentine public data (exchange rates including the blue dollar, INDEC inflation and CPI, BCRA series, monotributo and tax data, CUIT lookup in the ARCA registry, laws and the Official Gazette, supermarket and fuel prices, foreign trade, the 2022 Census and election results) for Claude, ChatGPT and AI agents. Nothing to install. → [argdata.com.ar/en](https://argdata.com.ar/en)

## Conectar

| Desde | Cómo |
|---|---|
| Claude (web, escritorio y celular) | Agregá un conector con la URL `https://argentinadata.mymcps.dev/mcp`. [Guía paso a paso](https://argdata.com.ar/conectar/claude/) |
| ChatGPT | Se agrega como servidor MCP personalizado, desde la web, con la misma URL. [Guía](https://argdata.com.ar/conectar/chatgpt/) |
| Claude Code | `claude mcp add argentina-data --transport http https://argentinadata.mymcps.dev/mcp`. [Guía](https://argdata.com.ar/conectar/claude-code/) |
| Tu propio agente o backend | Endpoint MCP (HTTP streamable) en `https://argentinadata.mymcps.dev/mcp` y API REST con OpenAPI. [Para desarrolladores](https://argdata.com.ar/para/desarrolladores/) |

Entrás con tu cuenta de Google y obtenés una API key gratis. **Plan Free:** 20 consultas por día, sin tarjeta. **Plan Pro:** más consultas por día; el detalle y el precio vigente están [en el sitio](https://argdata.com.ar/#precios).

¿No sabés qué es MCP? [Te lo explicamos sin jerga](https://argdata.com.ar/que-es-mcp).

## Qué podés preguntar

Cada tema tiene su página con preguntas de ejemplo, las fuentes y la frecuencia de actualización (también [en inglés](https://argdata.com.ar/en/datos/)):

[Dólar](https://argdata.com.ar/datos/dolar/) · [Inflación](https://argdata.com.ar/datos/inflacion/) · [Indicadores económicos](https://argdata.com.ar/datos/indicadores-economicos/) · [Monotributo](https://argdata.com.ar/datos/monotributo/) · [CUIT y padrón de ARCA](https://argdata.com.ar/datos/cuit-padron-arca/) · [Vencimientos y feriados](https://argdata.com.ar/datos/calendario-impositivo-y-feriados/) · [Legislación y Boletín Oficial](https://argdata.com.ar/datos/legislacion-y-boletin-oficial/) · [Precios de supermercados](https://argdata.com.ar/datos/precios-supermercados/) · [Combustibles](https://argdata.com.ar/datos/combustibles/) · [Comercio exterior](https://argdata.com.ar/datos/comercio-exterior/) · [Censo 2022](https://argdata.com.ar/datos/censo-2022/) · [Elecciones](https://argdata.com.ar/datos/elecciones/)

Y según quién sos: [contadores](https://argdata.com.ar/para/contadores/), [monotributistas](https://argdata.com.ar/para/monotributistas/), [analistas económicos](https://argdata.com.ar/para/analistas-economicos/), [inversores](https://argdata.com.ar/para/inversores/), [periodistas](https://argdata.com.ar/para/periodistas/), [escribanos](https://argdata.com.ar/para/escribanos/), [exportadores](https://argdata.com.ar/para/exportadores/) y [desarrolladores](https://argdata.com.ar/para/desarrolladores/).

Algunas preguntas que responde:

> "¿A cuánto está el dólar blue hoy y cómo viene la brecha?"
> "¿Cuánto fue la inflación acumulada del año?"
> "Tengo $850.000 de marzo de 2023, ¿cuánto serían hoy?"
> "¿Cuánto pago de monotributo en la categoría C y cuándo vence?"
> "Buscá el CUIT de esta empresa y decime su condición frente al IVA"
> "¿Qué salió hoy en el Boletín Oficial sobre ARCA?"
> "¿Dónde está más barata la leche cerca de casa?"

Cada respuesta dice de qué fuente oficial sale el dato y cuándo se actualizó. La información es orientativa y no reemplaza el asesoramiento profesional.

## Hecho con Argentina Data

Aplicaciones construidas sobre este MCP. Código abierto, para que copies el patrón. Muestran las dos formas de pagar las consultas: en la calculadora el autor las paga todas con su key; en Coyuntura agrícola cada visitante entra con su cuenta y usa su propia cuota.

- **[Calculadora de inflación de Argentina](https://inflacion.mymcps.dev)**: Ajustá cualquier monto por inflación y mirá el cálculo mes por mes. Nunca mezcla un dato publicado del INDEC con una estimación: te dice cuál es cuál. Un GitHub Action baja un snapshot diario del MCP con la key del autor, que paga todas las consultas; el sitio es estático y el visitante no necesita cuenta. ([código](https://github.com/abenassi/calculadora-inflacion-ar), por [Agustín Benassi](https://github.com/abenassi))
- **[Coyuntura agrícola](https://agro.mymcps.dev)**: Soja, maíz, trigo y girasol: cómo terminó la campaña contra la anterior, qué provincias lideran, la evolución del rinde y un mapa por departamento. Consulta el MCP en vivo desde el navegador, sin backend: cada visitante entra con su cuenta de Argentina Data (OAuth) y usa su propia cuota. ([código](https://github.com/abenassi/coyuntura-agricola-ar), por [Agustín Benassi](https://github.com/abenassi))

¿Hiciste algo con Argentina Data? [Contanos qué hiciste](https://github.com/abenassi/argentina-data-mcp/issues/new?title=Nueva%20app%20con%20Argentina%20Data%20MCP&body=%2A%2ANombre%20de%20la%20app%3A%2A%2A%0A%0A%0A%2A%2AURL%20p%C3%BAblica%3A%2A%2A%0A%0A%0A%2A%2ARepo%20%28opcional%29%3A%2A%2A%0A%0A%0A%2A%2AQu%C3%A9%20hace%2C%20en%20dos%20frases%3A%2A%2A%0A%0A%0A%2A%2ATools%20de%20Argentina%20Data%20que%20usa%3A%2A%2A%0A%0A%0A%2A%2AC%C3%B3mo%20quer%C3%A9s%20que%20te%20acreditemos%20%28nombre%20o%20handle%29%3A%2A%2A%0A). Pedimos tres cosas: que use datos del MCP, que esté online y que cite la fuente. Curamos a mano, no hay obligación de publicar.

## Sobre este repositorio

El servicio que usás en [argdata.com.ar](https://argdata.com.ar) se desarrolla en privado y tiene muchas más herramientas y fuentes que este código. Lo que hay acá es la **edición comunitaria**, una versión inicial congelada en abril de 2026, que queda publicada como referencia. Si la querés mirar o correr localmente, los detalles están en [docs/edicion-comunitaria.md](docs/edicion-comunitaria.md).

Para usar los datos, lo más simple es [conectarte al servicio](https://argdata.com.ar/conectar/): está siempre actualizado y no tenés que mantener nada.

## License

PolyForm Noncommercial 1.0.0 — ver [LICENSE](LICENSE).

Uso personal, educativo y de investigación permitido. Uso comercial requiere autorización previa del autor.
