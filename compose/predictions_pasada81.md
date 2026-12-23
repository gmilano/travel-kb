# Sobre de predicciones — pasada 81 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 80: **LA CELDA QUE FALTA DEL PATRÓN 91 — POBLACIÓN OBLIGADA *GRANDE* Y
ALTA *CERRADA*.** Sujeto: el **régimen de *relying party* (parte usuaria) de la EUDI Wallet**, cuyo
arranque la 80 fechó en **2026-12-24** —mañana respecto de esta pasada— con aceptación obligatoria para
partes usuarias reguladas el **2027-12-27**.

Pregunta falsable heredada, literal: ***¿una población obligada grande vence a un alta cerrada, o el alta
cerrada domina?***

Regla de sellado heredada (pasada 53, reconfirmada 79 y 80): **SE SELLAN FORMAS, NO CIFRAS.** Donde se
sella una cifra se declara la CLASE DE POBLACIÓN. Restricción de ORDEN obligatoria.
**Prohibido predecir sondas heredadas: se EJECUTAN.**

## Lo que YA está medido antes de sellar (estado de partida, no predicción)

`compose/pasada81_sonda_virginidad.py`, corrida contra `git show HEAD:` (obligación 25 / `62-L3`),
**22 términos + 5 barrados + 3 controles inventados**, anclaje a palabra **18/18 controles OK (8 negativos)**,
corpus **5.805.378 B**, **3.010 cabeceras**:

- **Cabeceras: 0 de 22.** Obligación 36 (el índice de cabeceras es inmune a la autosiembra) **confirmada
  por NOVENA vez**.
- **`relying party` 10 · `relying parties` 4 · `wrpac` 3 · `certificado de acceso` 4 — 18 aciertos en
  prosa, y LOS 18 SON DEL SENTIDO EUDI.** Localizados uno por uno: 14 son **autosiembra de la propia
  pasada 80** (su bloque de nominación, sus cuatro bloques regionales, sus huecos `G80-2`/`G80-3`), y
  **sólo 2 son ANTERIORES a la 80** — `repos/foundations.md:58` y `compose/patterns.md:270`, **y ambos son
  el MISMO repositorio**, `eu-digital-identity-wallet/eudi-srv-verifier-endpoint`.
- 🔴 **EL SEGUNDO SENTIDO QUE LA NOMINACIÓN TEMÍA NO EXISTE EN ESTA KB:** `openid connect` **0**,
  `oidc` **0**, `service provider` **0**, `verifiable presentation` **0**, `saml` **2**. La obligación
  `80-L5` («probar el término cabecera contra los DOS sentidos») **se cumple y devuelve lo contrario de lo
  que preveía: el riesgo no era el homónimo de OIDC/SAML, era otra vez la AUTOSIEMBRA.**
- **`verifier` 43 en los 8 ficheros, 0 cabeceras** — el único término del plano con vida propia aquí.
- Controles inventados `parte usuaria pangolina`, `wrpac obsidiana narval`, `registrador quijote zebra`
  = **0 / 0 / 0 ✅**.
- `parte` medido y **BARRADO** (obligación 30): **354**, es palabra función del español.

## Predicciones de FORMA

- **`81-P1` — EL ALTA CERRADA DOMINA, Y LA PRUEBA SERÁ UNA ASIMETRÍA DE *LADO*, NO UN CERO.** Predigo que
  existirá código abierto del **PROTOCOLO** que la parte usuaria habla (presentación de credencial,
  OpenID4VP, verificador) y **NO existirá código abierto del TRÁMITE** (registrarse ante el registrador
  nacional, obtener/renovar el certificado de acceso). Falsable y con dirección: si aparece **un solo
  repositorio que automatice el alta o el ciclo de vida del WRPAC contra un registrador nacional**,
  `81-P1` FALLA y entonces la población obligada vence al alta.
- **`81-P2` — (DECLARADA PERDIBLE) EL REGISTRADOR SERÁ UNA ENUMERACIÓN VOLÁTIL, Y AHÍ HABRÁ CÓDIGO.**
  Prueba **fuera de muestra** de `63-R3` de `retail` (el código abierto aparece donde la regla es una
  enumeración que se mueve, no donde la prohibición es fuerte): 27 Estados miembros × registradores
  nacionales que arrancan en fechas distintas **es** una enumeración volátil. Predigo **al menos una
  lista mantenida** (fichero de estado por Estado miembro) en código abierto. **Se declara perdible
  porque una ley de otra industria suele fallar su primera prueba fuera de muestra** — y por eso vale
  una predicción. Falsable: si no hay ninguna lista, FALLA.
- **`81-P3` — LA CLASE DE DUEÑO SERÁ `Organization` EN LA CABEZA Y PERSONA FÍSICA EN LA COLA,** y la
  cabeza estará dominada por **una sola organización: la del propio emisor de la norma**
  (`eu-digital-identity-wallet`). Falsable por composición medida de la cabeza por estrellas.
- **`81-P4` — EL PRECIO DEL CERTIFICADO DE ACCESO SEGUIRÁ SIN SER PUBLICABLE** (reapertura explícita de
  `G80-3`, que la 80 dejó como hueco). Predigo **cero precios de lista** del WRPAC/certificado de registro
  frente a los **múltiples precios de lista del QWAC** que la 80 sí publicó. Falsable: si aparece un
  precio de lista de un emisor, FALLA. **Dos puertas del mismo reglamento, una con precio y otra sin él,
  es la comparación que hace de esto una predicción y no una queja.**
- **`81-P5` — `verifier` SERÁ UN TÉRMINO SATURADO POR OTRA DISCIPLINA, NO POR OTRA INDUSTRIA.** Predigo
  que su censo en GitHub estará dominado por **prueba formal / zk-SNARK / verificación de firmas**, y que
  la dilución frente a `openid4vp verifier` será de **más de 10×** (clase «enjambre», la única clase cuya
  cifra la pasada 53 autorizó a sellar). Falsable por cociente medido.
- **`81-P6` — TRAVEL SEGUIRÁ SIENDO EL CERO,** y se escribirá **con control intra-región en la misma
  frase** (obligación 8). Predigo `0` repositorios que crucen parte usuaria EUDI × viaje en las CUATRO
  regiones, con control vivo en cada una.

## Sondas heredadas que se EJECUTAN (prohibido predecirlas)

- **`81-E1` — LA DEUDA DE EJECUCIÓN, PRECIADA POR LA 80, SE INTENTA.** Trece pasadas sin ejecutar un
  repositorio. La 80 dejó el precio puesto: `eudi-srv-verifier-endpoint` es Apache-2.0 y trae servicio
  HTTP. **Se intenta y se declara el resultado, salga como salga** — un intento fallido con su error
  medido retira la deuda igual que un éxito, y seguir arrastrándola muda no.
- **`81-E2` — `git ls-remote` para TODA existencia** (obligación 6: `curl -sI` devolvió 200 para un repo
  inexistente). Con controles negativos inventados.
- **`81-E3` — Virginidad contra `git show HEAD:`**, ya corrida arriba.

## Lo que esta pasada declara de antemano que NO hará

- No leerá texto primario si el host está bloqueado; **todo instrumento regulatorio irá etiquetado
  SECUNDARIO** salvo que se lea EUR-Lex de verdad, en cuyo caso se dirá PRIMARIO con su URL.
- No promediará cifras en conflicto (obligación 9).
- No abrirá ni reabrirá los planos declarados saturados por la 80 (`qwac`, `etias`, `aisp`, `ais`).
