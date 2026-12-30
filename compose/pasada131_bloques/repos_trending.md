## 2026-12-30 — pasada 131: 🥇🥇 **Ninguna celda de esta KB publica un sha256: publican un PREFIJO de 12 hex. El prefijo verifica — y «13 con huella / 7 sin» era 15 y 5**

> **Serie de ruido #71** (publicación canónica en `agents/trending.md`).
> Instrumento: `compose/pasada131_unidad.py`. **Cero red.**

**`131-P3` REFUTADA por su propia unidad, que es justo lo que el sobre se puso como trampa.**
La nominación 4 heredó de la 130 un *«13 celdas normalizables y 7 sin huella»*. Contado hoy sobre
los **ocho ficheros de contenido**:

| Unidad | `7.047` cuenta |
|---|---|
| ocurrencias | **48** |
| líneas | **48** |
| **celdas de tabla** | **20** ✅ (la unidad «celda» SÍ reproduce) |
| celdas con hex de 12–63 caracteres en su fila | **15** |
| celdas sin hex alguno | **5** |
| **celdas con un `sha256` COMPLETO (64 hex)** | **0** |
| huellas de 64 hex en TODO el texto de los ocho ficheros | **0** |

🔑 **El «20» reproduce exactamente; el «13 / 7» no: es 15 / 5.** Y la causa no es un recuento mal
hecho de la 130, sino **qué se llamó «huella»**: lo que las celdas publican es
**`6d489af62926`, un PREFIJO de 12 hex**, no un `sha256`.

✅ **Y el prefijo VERIFICA.** Calculado esta pasada:
`sha256(CC0-1.0.txt íntegro, 7.048 B)` = `a2010f3434…` — **no casa**;
`sha256(los mismos bytes menos el salto final, 7.047 B)` = **`6d489af6292662d9e36d34ce49423784984a5f6e41d7b58f49b01264df59fa03`** — **casa con el prefijo publicado.**
**La afirmación sustantiva de la 130 es cierta y se reproduce; lo que no se sostiene es la palabra
«huella» aplicada a 12 caracteres, y el reparto 13/7 que de ahí salía.**

🔴 **Las dos huellas de 64 hex que la 130 dijo haber publicado NO están en los ficheros de
contenido: están en su sobre y en su marcador.** Un lector de `agents/top.md` no tiene a mano
ninguna huella completa. ⇒ `Patrón 262`.

🔑 **Séptima pasada consecutiva en la que la UNIDAD decide el número** (`Patrón 244`). Y esta vez la
unidad que faltaba declarar era **el CONJUNTO DE FICHEROS**: el mismo `grep` sobre *todos* los `.md`
del repositorio da **73**, porque suma sobres, marcadores y bloques de pasadas anteriores.
**48 sobre los ocho de contenido, 73 sobre el árbol entero: ningún número está mal, y publicar
cualquiera de los dos sin decir sobre qué se contó es `Patrón 260` otra vez.**

### Repos de infraestructura vistos esta pasada

[`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin)
(**Apache-2.0** por el campo de la API, **646★**, push 2026-12-23) **ya estaba en esta KB** y se
re-confirma vivo: es el repositorio **oficial del grupo Trip.com**, el actor que la prensa de APAC
señala como puntero agentic. 🔴 **Su licencia NO se re-leyó del fichero esta pasada, así que sigue
siendo una ASERCIÓN DE TERCERO** — el campo `license` falló en la 130 sobre un MIT íntegro y sobre
un repo REUSE. **No se promueve a fila verificada hasta leerle el fichero.**

---

