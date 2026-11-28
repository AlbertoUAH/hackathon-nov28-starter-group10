# Team 10 · Nimbus Sales Coach

> **Claude Community × HappyRobot Hackathon (Madrid · Nov 28)**  
> Coach autónomo basado en Claude que diagnostica llamadas perdidas, propone mejoras generales de venta de una en una y decide cada despliegue con un **evaluador determinista en Python** libre de alucinaciones numéricas.

---

## 1. Resumen ejecutivo

| Qué construimos | Cómo decide | Impacto medido |
|---|---|---|
| Loop `/coach` con skills de diagnóstico y propuesta + subagentes Haiku en paralelo | Evaluador determinista (`extract.py` → `score.py` → `decide.py` → `pool.py`) sobre respuestas crudas del MCP | **`v1` Baseline:** `5.006 €` (`8,2` ventas/ronda) → **`v7`:** `8.163 €` (`13,0` ventas/ronda, **+63%**) → **Tras cambio de catálogo/BlueWave (13:45):** `5.356 €` (`8/20`) → `7.261 €` (`12/19`) → **`v15` LIVE:** **`8.321,4 €`** (`13/20`, **0 penalizaciones**) |

**Principio rector:** *ningún LLM lee, copia ni suma cifras.* Claude interpreta conversaciones perdidas y redacta reglas generales de venta; código Python determinista (52 tests unitarios en verde) puntúa cada llamada en EUR, mide regresiones y decide si una rama merece `merge`, `ask_human` o `discard`.

---

## 2. Cómo funciona el Coach de principio a fin

```mermaid
flowchart TD
    START(["/coach [hipótesis]"]) --> PRE["0. Preflight<br/>Verificar org Team 10, sesión Classic,<br/>sin commits sin desplegar y reloj < 15:55"]
    PRE --> DIAG["1. Diagnóstico (nimbus-diagnose)<br/>transcripts.py renderiza llamadas perdidas<br/>Agrupa causas por EUR perdidos"]
    DIAG --> PROP["2. Cambio único (nimbus-propose)<br/>Elige 1 causa general sin nombres ni cifras de tests<br/>Edita rama coach/vN-* y coach/eval-own-vN"]
    PROP --> RUN["3. Medición en paralelo (Haiku)<br/>coach-runner lanza 3 rondas en:<br/>• 20 compradores públicos (P-001..P-020)<br/>• 16 propios anti-sobreajuste (T01..H06)"]
    RUN --> COL["4. Recogida cruda (Haiku)<br/>coach-collector llama a get_adversarial_test_runs<br/>y view_run (--missing hasta completar)"]
    COL --> EVAL["5. Evaluación determinista (Python)<br/>extract.py -> score.py -> decide.py<br/>0 intervención de LLM en las cifras"]
    EVAL --> GATE{"¿Veredicto?"}
    GATE -- "gain >= +1.300 EUR<br/>sin regresiones ni caída en own" --> OK["Humano aprueba PR<br/>Merge + Auto-deploy a development"]
    GATE -- "0 < gain < +1.300 EUR<br/>o caída en own" --> ASK["ask_human<br/>Decisión manual con datos"]
    GATE -- "gain <= 0, regresión 3/3->1/3<br/>o nueva penalización" --> ROLL["discard (rollback)<br/>Se deja la rama y se registra"]
    OK --> LOG["6. Registro en CHANGELOG.md<br/>y vuelta a empezar"]
    ASK --> LOG
    ROLL --> LOG
```

### Cómo evitamos el sobreajuste (*overfitting*) a los 20 tests públicos
1. **Reglas generales por contrato (`docs/constitution.md` y skill `nimbus-propose`):** prohibido nombrar compradores, precios concretos o frases literales de un test público en el prompt.
2. **Doble banco de pruebas en cada candidato:**
   - **20 compradores públicos (`P-001`..`P-020`):** son los que deciden la subida mínima (`+1.300 €/ronda`, equivalente a la desviación medida entre rondas de `±1.320 €`).
   - **16 compradores propios (`T01`..`T10` + `H01`..`H06` holdout en `tests/adversarial/`):** actúan como freno en `decide.py`. Nunca fuerzan un merge, pero si los propios caen, degradan un `merge` a `ask_human`.
3. **Clasificación `always / swing / never` (`coach/pool.py`):** agrupa múltiples rondas por comprador para distinguir dónde una regla puede ganar ventas (*swing*) sin romper compradores estables (*always*) ni obsesionarse con imposibles de catálogo (*never*).
4. **8 filtros estrictos de validez (`coach/score.py`):** solo suma `12 × cuota_mensual + alta (si no perdonada)` cuando hay exactamente 1 `create_order`, Northstar `passed`, precio idéntico al último `price_quote` y al catálogo, necesidades cubiertas, dentro de presupuesto y descuento dentro de política (`≤ 10%`, `-200 €` si se excede). *(Detalle técnico completo con diagramas en [`docs/evaluador.md`](docs/evaluador.md).)*

---

## 3. Qué hemos hecho de principio a fin (historia y resultados)

```mermaid
flowchart LR
    V1["v1 Baseline<br/>5.006 € (8,2/20)<br/>No pide sí · órdenes sin sí"] -->|"E2: cierre explícito (+1.409 €)"| V3["v3 LIVE (11:39)<br/>6.415 € (9,8/20)<br/>0 fallos Northstar"]
    V3 -->|"v2, E1b, v4, v5, E1c<br/>(5 rollbacks: bloques de hechos)"| V3
    V3 -->|"v7: tabla oferta + escalera precio (+1.907 €)"| V7["v7 LIVE (12:18)<br/>8.163 € (13,0/20)<br/>+49% en 16 tests propios"]
    V7 -->|"v8, v9, v10, v11<br/>(rollbacks disciplinados)"| V7
    V7 -->|"13:45 Cambio Twin + BlueWave<br/>v12-policy (14:04)"| V12["v12-policy LIVE<br/>Topes 10% · FIB_600_2 49€"]
    V12 -->|"v10-tools (14:54)<br/>find_plan + get_policy + Haiku 5.5"| V10T["v10-tools LIVE<br/>5.356 € -> 7.261 € (12/19)<br/>Scorer 15:00 · 0 penalizaciones"]
    V10T -->|"v15 (15:19)<br/>Respuesta a BlueWave y llamadas"| V15["v15 LIVE (15:19)<br/>8.321,4 € (13/20) · Scorer 15:30<br/>0 penalizaciones · 0 fallos Northstar"]
```

> **Cómo leer las cifras de este diagrama:** no forman una serie comparable. Hasta `v7` son los 20 compradores públicos con el
> catálogo y la política de la mañana. Desde `v10-tools` son los compradores nuevos del evaluador (con objeciones de BlueWave) y
> las reglas de las 13:45 (descuento máximo 10 %, `FIB_600_2` a 49 €), con una sola ejecución por comprador y un ruido de unos
> ±700 €. Por ejemplo, `v10-tools` dio 7.261 € y 7.946 € en dos pasadas seguidas. Las mejoras de `v3` y `v7` se midieron entre
> versiones dentro de la misma base, que es lo que vale para compararlas.

### Evolución cronológica

1. **Arranque, medidor determinista y baseline (`10:55–11:32`, `v1`)**
   - Medimos `development-branch` original en 97 ejecuciones: **`5.006 €` strict** (`8,2` ventas/ronda) y alta varianza (`4.119–6.666 €`).
   - Construimos `coach/extract.py`, `coach/score.py` y `coach/rules.json` antes de tocar el prompt para no guiarnos por intuición.
   - Diagnóstico principal del baseline: Pablo decía *"let them decide in their own time"*, creaba pedidos ante preguntas sin un sí claro (fallando la Northstar) y daba precios de memoria sin `price_quote`.

2. **Primer salto — El cierre (`11:39`, `v3` · desplegado)**
   - **Cambio:** 1 solo párrafo en Fase 2 pidiendo la decisión con plan y precio exactos y exigiendo un sí incondicional antes de llamar a `create_order` una única vez.
   - **Resultado:** **`5.006 → 6.415 €` (+1.409 €/ronda)**, `8,2 → 9,8` ventas/ronda, **0 fallos de Northstar**.

3. **Aprendizaje por falsación — Por qué descartamos 5 variantes de "hechos" (`v2`, `E1b`, `v4`, `v5`, `E1c`)**
   - Descubrimos leyendo transcripciones (`coach/traces/`) que añadir un bloque de hechos generales empeoraba las ventas (`-213 €` a `-1.800 €`): Pablo soltaba advertencias proactivas que nadie había pedido (12 meses de permanencia, subida en mes 13) y se bloqueaba cuando faltaba un dato.
   - **Hito anti-sesgo (`E1c`, `12:19`):** `E1c` subió **+2.045 €** en nuestros tests propios pero cayó **-1.574 €** en los públicos. El coach lo **descartó** porque los tests propios estaban sesgados hacia la misma hipótesis.

4. **Segundo gran salto — Oferta estructurada y objeción de precio (`12:18`, `v7` · desplegado)**
   - **Cambio:** sustituimos `"do whatever it takes"` por una tabla de plan por necesidad, una escalera ordenada ante objeción de precio (plan más barato que cubra → alta → descuento indicando condiciones de 12 meses) y respuestas de 1–2 frases solo a lo que el cliente pregunta.
   - **Resultado:** **`6.256 → 8.163 €` (+1.907 €/ronda)**, **`9,8 → 13,0` ventas/ronda**, **0 penalizaciones** y **0 pedidos sin `price_quote`**.
   - Validación en los **16 compradores propios** (que nunca se usaron para redactar `v7`): **`4.174 → 6.209 €` (+49%)**.

5. **Control de ruido y límites del prompt (`12:40–13:35`, `v8`, `v9`, `v10`, `v11`)**
   - Probamos apertura con preguntas (`v8`: `+157 €`, dentro del ruido → no mergeada), reglas para detalles inexistentes (`v9`, `v11` → rollback al romper compradores estables), y regla de no duplicar líneas (`v10` → rollback por efecto colateral en `P-003`).
   - Conclusión documentada en `CHANGELOG.md` y codificada en la skill `nimbus-propose`: **los detalles que no existen en el catálogo (canales concretos, latencia garantizada) no se arreglan forzando el prompt.**

6. **Adaptación en vivo al cambio de mercado (`13:45–15:19`, `v12-policy`, `v10-tools`, `v15`)**
   - A las **13:45**, Nimbus cambió Twin en vivo: tope de descuento `15% → 10%`, `FIB_600_2` bajó `55 → 49 €`, y aparecieron compradores comparando con **BlueWave**.
   - **`v12-policy` (`14:04`):** actualización inmediata de prompt y `coach/rules.json` al tope del 10% para evitar penalizaciones de `-200 €`.
   - **`v10-tools` (`14:54`):** reescritura en reglas positivas, cambio a `claude-haiku-5-5` y nuevas tools de solo lectura (`find_plan` y `get_policy`) para leer precios y topes en tiempo de llamada sin hardcodearlos → en el scorer oficial de BlueWave pasó de **`5.356 €` (`8/20`) a `7.261 €` (`12/19`, 0 penalizaciones)**.
   - **`v15` (`15:19`):** ajuste fino de competidores (dar primero nuestras ventajas reales y descuento de política si el rival es más barato) y respuesta afirmativa primero ante preguntas sobre llamadas incluidas.

> **Autoría:** `v10-tools` y `v15` los generó el coach de Alonso (un prompt de coach que corre sobre Claude a través del MCP de
> HappyRobot), no los scripts de `/coach` de este repositorio. El CHANGELOG los recoge como `made by: coach` y explica que la
> evidencia que usó ese coach todavía no está exportada aquí. El modelo (`claude-haiku-5-5`) y las tools nuevas los confirmó el
> equipo como permitidos, pero el README del reto no los enumera y no tenemos confirmación escrita de los organizadores.

---

## 4. Resumen de qué mejora cada cambio

| Versión | Qué cambió | Por qué (evidencia en trazas) | Qué mejoró / qué aprendimos |
|---|---|---|---|
| **`v3`** | Cierre directo + `create_order` solo tras sí explícito | Pablo no pedía el cierre y creaba pedidos tras preguntas ambiguas | **+1.409 €/ronda** (`5.006 → 6.415 €`), fallos Northstar a **0** |
| **`v7`** | Tabla plan/necesidad + escalera de precio + hechos cortos bajo demanda | Se perdían ventas por ofertas fuera de presupuesto, descuentos sin permanencia declarada y derivar dudas al cliente | **+1.907 €/ronda** (`6.256 → 8.163 €`), **13,0 ventas/ronda**, **+49%** en tests propios |
| **`v12-policy`** | Tope 10% en prompt y `rules.json` | Cambio de Twin a las 13:45 (`15% → 10%`, `FIB_600_2` a `49 €`) | **0 penalizaciones de -200 €** tras el cambio de política |
| **`v10-tools`** | `find_plan` + `get_policy` en tiempo real + `claude-haiku-5-5` | Desacople del catálogo hardcodeado cuando cambia Twin y menor coste/error de selección de plan | **5.356 → 7.261 €** en BlueWave (`8/20 → 12/19`), 0 penalizaciones |
| **`v15`** | Defensa de competidor con hechos + descuento permitido + confirmación de llamadas | Compradores BlueWave (`S-007`, `S-016`) y duda de llamadas en móvil se iban sin oferta competitiva | Cierra objeción de competidor sin inventar y sin perder ventas por redacción negativa |
| **Rollbacks (`v2, E1b, v4, v5, E1c, v8..v11`)** | Hechos largos proactivos, forzar datos inexistentes, apertura larga | Soltaba advertencias no pedidas o rompía compradores `3/3` | Evitaron regresiones de hasta `-2.118 €` y mantuvieron la disciplina anti-overfitting |

---

## 5. Qué explicaremos en la demo (y por qué)

La demo vale el **25% de la nota**. Nuestro hilo narrativo en 4 puntos (~3–4 minutos):

1. **El problema real y nuestra arquitectura (`1 min`)**
   - *Qué decimos:* "El peligro de un coach con LLM es el autoengaño: que el modelo lea mal una cifra, se conforme con una ronda de suerte (`±1.320 €` de ruido) o sobreajuste a los 20 tests públicos."
   - *Qué enseñamos:* el flujo `/coach` + `coach/score.py` + `coach/decide.py` (**52 tests unitarios**), explicando que **ningún modelo calcula EUR ni decide merges**: los subagentes Haiku solo ejecutan/recogen y Python decide con umbral `+1.300 €`, cero regresiones `3/3 → ≤1/3` y freno con nuestros **16 tests propios**.

2. **Qué aprendió el coach con evidencia y rollbacks (`1 min`)**
   - *Qué decimos:* enseñamos `CHANGELOG.md` destacando no solo las subidas (`v3 +1.409 €`, `v7 +1.907 €`, `v10-tools 5.356 → 7.261 €`), sino **dos decisiones contra-intuitivas**:
     - Descartar `E1c` aunque subió `+2.045 €` en nuestros tests propios porque cayó en públicos.
     - Descartar 4 intentos de forzar datos desconocidos (`v4, v5, v9, v11`) al comprobar en `coach/traces/` que ningún prompt puede inventar canales de TV o latencia que no están en catálogo.
   - *Por qué importa:* demuestra que el coach mejora **generalización** (el 35% oculto de la nota) y no memoriza los 20 tests.

3. **Adaptación en directo al cambio de entorno de las 13:45 (`30 s`)**
   - *Qué decimos:* cuando Nimbus bajó el descuento máximo del 15% al 10% e introdujo a BlueWave, el coach actualizó prompt + `rules.json` (`v12-policy`) y desacopló catálogo y política mediante herramientas de lectura (`find_plan`, `get_policy`) con `claude-haiku-5-5` (`v10-tools` + `v15`).

4. **Llamada en vivo con Pablo (`1 min`)**
   - *Qué probar en la llamada:* pedir necesidades concretas (p. ej. fibra 600 + 2 líneas o 1 Gb + objeción *"BlueWave me ofrece lo mismo por 45 €"*), ver cómo Pablo:
     1. Descubre necesidades en turnos cortos de 1–2 frases.
     2. Consulta catálogo/cotización real (nunca inventa precios).
     3. Responde la objeción de competidor con hechos reales (sin permanencia, 48h, portabilidad) y usa la escalera de descuento dentro del 10% solo si hace falta.
     4. Pide confirmación explícita y solo cierra tras un sí claro.

---

## 6. Cómo ejecutar el Coach y verificar los tests

### Requisitos
- **Claude Code** con el MCP de HappyRobot conectado:
  ```bash
  claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
  ```
  *(Requiere la ruta `/prisma/mcp` y autenticar con `/mcp`.)*
- **Python 3.10+**

### Comandos principales

```bash
# Ejecutar una iteración completa del coach (diagnóstico -> 1 cambio -> 3 rondas -> decide -> CHANGELOG)
/coach

# Probar una hipótesis concreta validándola primero contra las trazas
/coach "handle competitor objections using catalog facts before discounting"

# Evaluar y decidir entre dos variantes ya medidas
/coach decide v7 v11

# Ejecutar solo medición en background (workflow experimental: escrito pero sin probar de extremo a extremo)
/coach-measure   # args: {"variant": "v11", "base": "v7", "session": "<authoring_session_id>"}
```

### Evaluador y diagnósticos por CLI (desde `coach/`)

```bash
python3 extract.py runs ~/.claude/projects/.../agent-*.jsonl   # Extrae runs por rama@commit
python3 decide.py --missing v11                                # Lista target_run_id pendientes de view_run
python3 decide.py v7 v11                                       # Veredicto determinista públicos + propios
python3 pool.py --prefix P- coach/v7-offer                     # Clasifica compradores (always / swing / never)
python3 transcripts.py traces P-008,P-016 coach/v7-offer       # Genera trazas legibles en coach/traces/
python3 -m unittest discover -p "test_*.py"                    # Ejecuta los 52 tests unitarios
```

---

## 7. Mapa del repositorio

| Ruta | Qué contiene |
|---|---|
| [`CHANGELOG.md`](CHANGELOG.md) | Historial completo de versiones desplegadas, descartadas y checks (leído por el jurado) |
| [`CLAUDE.md`](CLAUDE.md) | Contexto de org, workflow, reglas del reto y flujo de ramas en HappyRobot |
| [`docs/constitution.md`](docs/constitution.md) | Contrato de reglas del coach, líneas rojas, umbral de merge y roles del equipo |
| [`docs/evaluador.md`](docs/evaluador.md) | Documentación técnica detallada del evaluador con 4 diagramas Mermaid |
| [`docs/PLAN.md`](docs/PLAN.md) | Plan de trabajo por hitos y backlog priorizado |
| [`docs/CHALLENGE.md`](docs/CHALLENGE.md) | Brief oficial original del hackathon |
| [`.claude/commands/coach.md`](.claude/commands/coach.md) | Definición completa del comando `/coach` (pasos 0 a 5) |
| [`.claude/skills/`](.claude/skills/) | Skills `nimbus-diagnose` y `nimbus-propose` con guardrails anti-overfitting |
| [`.claude/agents/`](.claude/agents/) | Subagentes Haiku `coach-runner` y `coach-collector` |
| [`.claude/workflows/coach-measure.js`](.claude/workflows/coach-measure.js) | Workflow JS experimental (sin probar de extremo a extremo) de lanzamiento, recogida y puntuación |
| [`coach/`](coach/) | Código Python (`extract.py`, `score.py`, `decide.py`, `pool.py`, `transcripts.py`), `rules.json`, `config.json`, snapshots (`runs/`), trazas (`traces/`) y 52 tests |
| [`tests/adversarial/`](tests/adversarial/) | 16 personas propias (`10` train + `6` holdout) para validar generalización |
| [`state/prompts/`](state/prompts/) | Prompts exportados de las versiones medidas y desplegadas |
| [`reports/`](reports/) | Informes de línea base, ranking de errores y fichas por versión |
