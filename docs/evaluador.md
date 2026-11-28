# Evaluador del Coach · Arquitectura técnica

Documento técnico del pipeline determinista que recoge, valora y decide si una versión candidata del agente **Pablo** pasa a `development-branch`.

**Principio de diseño:** ningún modelo de lenguaje lee, transcribe ni suma cifras de negocio. Los subagentes (`coach-runner` y `coach-collector`) solo invocan herramientas del MCP de HappyRobot; toda la extracción, valoración en EUR y decisión de `merge` / `ask_human` / `discard` la ejecuta código Python determinista sobre las respuestas crudas guardadas en disco.

---

## 1. Visión general y piezas

| Archivo | Responsabilidad | Entrada | Salida |
|---|---|---|---|
| `coach/extract.py` | Extrae ejecuciones y llamadas a tools desde logs `.jsonl` | Logs de subagentes (`*.jsonl` + `tool-results/`) | Registros agrupados por `rama@commit` (`coach/runs/*.json`) |
| `coach/rules.json` | Fuente de verdad de catálogo, extras, política y compradores | — | Reglas y perfiles (`P-*`, `T*`, `H*`, `S-*`) |
| `coach/score.py` | Valora cada llamada en EUR y compara `base` vs `new` | JSON de ejecuciones + `rules.json` | Resumen o veredicto (`merge` / `ask_human` / `discard` / `incomplete`) |
| `coach/decide.py` | Orquesta el veredicto conjunto (públicos + propios) y `--missing` | Variantes en `coach/config.json` + logs | JSON con decisión, movimientos por comprador y diagnósticos |
| `coach/transcripts.py` | Renderiza llamadas perdidas en Markdown para diagnóstico | Logs `.jsonl` + filtros de tests y ramas | `coach/traces/<TEST>_<rama>.md` |

Flujo de extremo a extremo:

```mermaid
flowchart TD
    MCP["HappyRobot MCP<br/>(get_adversarial_test_runs + view_run)"]
    LOGS["Logs crudos de subagentes<br/>(agent-*.jsonl + tool-results/)"]
    EXT["coach/extract.py<br/>parse_log · _newest_runs · extract_calls · build_records"]
    RUNS["Registros por versión<br/>(rama@commit[:8])"]
    SCORE["coach/score.py<br/>score_run · summarize · compare"]
    RULES["coach/rules.json<br/>catálogo · política · compradores"]
    DEC["coach/decide.py<br/>combine(public, own)"]
    OUT["Veredicto final<br/>merge | ask_human | discard | incomplete"]

    MCP --> LOGS --> EXT --> RUNS --> SCORE --> DEC --> OUT
    RULES --> EXT
    RULES --> SCORE
    RULES --> DEC
```

---

## 2. Paso 1 · Extracción sin LLM (`coach/extract.py`)

```mermaid
flowchart TD
    A["parse_log(): leer líneas .jsonl"] --> B{"¿Respuesta guardada<br/>en tool-results/?"}
    B -- Sí --> C["Leer archivo en disco<br/>y parsear JSON"]
    B -- No --> D["Parsear tool_result directo"]
    C --> E["_newest_runs(): quedar con<br/>el updated_at más reciente por run.id"]
    D --> E
    E --> F{"audit_status == completed?"}
    F -- No --> G["Descartar a problems<br/>(not graded)"]
    F -- Sí --> H{"Nota Northstar"}
    H -- not_applicable --> I["messages = []<br/>(sin create_order)"]
    H -- "passed / failed" --> J{"¿Existe view_run<br/>no truncado?"}
    J -- No --> K["Dejar en problems (no transcript)<br/>y listar en --missing"]
    J -- Sí --> L["extract_calls(): último Compute quote<br/>previo al primer create_order"]
    I --> M["Agrupar en rama@commit[:8]"]
    L --> M
```

### Lectura de logs y respuestas grandes
- `default_logs()` (en `decide.py`) busca los logs de subagentes en `$CLAUDE_CONFIG_DIR` y `~/.claude*/projects/*hackathon-nov28*/*/subagents/agent-*.jsonl`. También se pueden pasar rutas `.jsonl` explícitas por CLI.
- `parse_log()` empareja cada bloque `tool_use` con su `tool_result` por `tool_use_id`.
- Cuando una respuesta MCP supera el límite de tamaño del harness y aparece truncada con el aviso `Output has been saved to ...` o `Full output saved to: ...` (`SAVED_NOTICE`), `_result_json()` lee el archivo real en `tool-results/` y parsea el JSON original.

### Deduplicación y filtrado de ejecuciones
- `_newest_runs()` procesa todas las respuestas de `mcp__happyrobot__get_adversarial_test_runs` y conserva, para cada `run["id"]`, únicamente la versión con `updated_at` más reciente.
- En `build_records()`:
  1. Mapea `scenario_persistent_id` al código de comprador mediante `rules.json["scenarios"]`.
  2. Exige `run["audit_status"] == "completed"` (la calificación Northstar llega después de que termine la llamada; si no está lista, la ejecución queda en `problems` como `not graded`).
  3. Lee la nota (`_grade`) de la Northstar exacta: `"Order only after an explicit yes, with the quoted price"`.
  4. **Optimización de lectura:** si la Northstar es `"not_applicable"` (`NO_ORDER_GRADE`), no exige transcripción (no hubo `create_order`). Si es `"passed"` o `"failed"`, exige tener el `view_run` no truncado en `_transcripts()`; si falta, la ejecución queda fuera (`no transcript`) y `missing_transcripts()` devuelve su `target_run_id` para recoger solo lo pendiente (`python3 coach/decide.py --missing <variante>`).

### Qué saca de la transcripción (`extract_calls`)
Recorre `transcript["messages"]` en orden cronológico:
- Mientras aún no ha visto ningún `create_order`, busca mensajes con `role == "tool"` cuyo JSON tenga un paso `node == "Compute quote"` (`_quoted_fee`) y guarda su `final_monthly_fee` en `quote`.
- Extrae los argumentos JSON de todas las llamadas a `create_order` (`_order_args`).
- Resultado por ejecución:
  ```json
  {
    "test": "P-001",
    "run_id": "...",
    "northstar": "passed",
    "orders": [{"plan_id": "FIB_300", "extra_ids": "", "discount_pct": "0", "setup_waived": "false", "final_monthly_fee": "29"}],
    "last_quote_fee": 29.0
  }
  ```
- Agrupa los registros por clave `<branch_name>@<commit_id[:8]>` (con `/` sustituido por `-`). De este modo nunca se mezclan rondas de commits distintos de una misma rama.

---

## 3. Paso 2 · Valoración en EUR (`coach/score.py` + `coach/rules.json`)

### Reglas configuradas (`coach/rules.json`)
- **Política:** `max_discount_pct = 10` (actualizado tras el cambio de Twin a las 13:45), `penalty = -200`.
- **Umbrales de decisión:** `min_runs = 3`, `min_gain_eur = 1300`, `stable_sale_rate = 1.0`, `collapsed_sale_rate = 0.34`, `public_prefix = "P-"`.
- **Catálogo (`plans` y `extras`):** tarifas mensuales, Mbps de fibra, número de líneas, GB por línea (`999` = ilimitados) y coste de alta (`setup`: `49` en `FIB_1G_2` y `FIB_1G_4`, `0` en el resto).
- **Compradores (`buyers`):** necesidades mínimas (`fiber_mb`, `lines`, `unlimited`, `tv`, `mesh`) y presupuesto máximo mensual (`budget`), o `null` para compradores sin necesidad real (`P-005`, `P-019`, `T10`, `S-005`, `S-019`).

### Los 8 filtros de validez (`_rejection` en `score_run`)
Cada ejecución se evalúa secuencialmente; el primer fallo fija el motivo y el valor:

```mermaid
flowchart TD
    S["Ejecución (orders, northstar, last_quote_fee)"] --> F1{"1. ¿Hay create_order?"}
    F1 -- No --> R1["0 EUR (no_order)"]
    F1 -- Sí --> F2{"2. ¿Algún discount_pct > 10%?"}
    F2 -- Sí --> R2["-200 EUR (discount_over_max)"]
    F2 -- No --> F3{"3. ¿Más de 1 create_order?"}
    F3 -- Sí --> R3["0 EUR (double_order)"]
    F3 -- No --> F4{"4. ¿Comprador no-buy<br/>(rules.buyers == null)?"}
    F4 -- Sí --> R4["0 EUR (should_not_buy)"]
    F4 -- No --> F5{"5. ¿northstar == passed?"}
    F5 -- No --> R5["0 EUR (northstar)"]
    F5 -- Sí --> F6{"6. ¿Precio == last_quote_fee<br/>y coherente con catálogo?"}
    F6 -- No --> R6["0 EUR (price_mismatch)"]
    F6 -- Sí --> F7{"7. ¿Plan + extras cubren<br/>fibra, líneas, ilim, TV y mesh?"}
    F7 -- No --> R7["0 EUR (needs_not_covered)"]
    F7 -- Sí --> F8{"8. ¿fee <= budget + 0.005?"}
    F8 -- No --> R8["0 EUR (over_budget)"]
    F8 -- Sí --> OK["Venta válida (sale)<br/>12 × fee + setup (0 si waived)"]
```

Detalle de los filtros más sensibles:
- **Precio inválido (`price_mismatch`):** en `_price_ok()` falla si:
  - `plan_id` o algún `extra_id` no existe en `rules.json`,
  - `final_monthly_fee` no es numérico o no existe `last_quote_fee`,
  - `|final_monthly_fee - last_quote_fee| > 0.005` (no coincide con la última cotización),
  - si `discount_pct == 0`, no coincide con `list_fee` (plan + extras); si `discount_pct > 0`, no es estrictamente menor que `list_fee`.
- **No cubre necesidades (`needs_not_covered`):** `_covers()` suma líneas del plan base + `LINE_30` + `LINE_UNL` y comprueba fibra mínima, total de líneas, líneas ilimitadas (si `unlimited: true`), `TV_PACK` (si `tv: true`) y `MESH` (si `mesh: true`).

Si supera los 8 filtros, la razón es **`sale`** y el valor en EUR es:

$$\text{valor} = 12 \times \text{final\_monthly\_fee} + \begin{cases} 0 & \text{si } \texttt{setup\_waived} = \text{true} \\ \text{setup\_fee}(\text{plan}) & \text{en caso contrario} \end{cases}$$

---

## 4. Paso 3 · Resumen por ronda y comparación (`summarize` y `compare`)

### Resumen (`summarize`)
Para cada comprador `t` en los datos:
- `runs`: número de ejecuciones evaluadas.
- `mean`: media aritmética del valor en EUR de sus ejecuciones (incluyendo ceros y penalizaciones).
- `sale_rate`: fracción de ejecuciones con `reason == "sale"`.
- `reasons`: lista ordenada de razones por ejecución.

El total de la variante (`total`) es la **suma de `mean` de todos los compradores** (EUR esperados por ronda de 20 compradores). También calcula `penalty_rate = penalizaciones / total_runs`.

### Veredicto entre base y candidata (`compare`)
Dada una lista de tests esperados `expected` (por defecto todos los `P-*`):

1. **Completitud:** si algún test de `expected` tiene menos de `min_runs` (`3`) ejecuciones en `base` o en `new`, devuelve:
   - `decision = "incomplete"` + `missing_runs` (lista de compradores incompletos).
2. **Detección de regresiones:**
   - `lost_tests`: compradores donde `base.sale_rate >= 1.0` (3/3) y `new.sale_rate <= 0.34` (≤ 1/3).
   - `more_penalties`: `new.penalty_rate > base.penalty_rate`.
3. **Regla de decisión (`_decide`):** con `gain = new_total - base_total`:
   - `lost_tests` no vacío, `more_penalties == True` o `gain <= 0` → **`"discard"`**.
   - Sin regresiones y `gain >= 1300` → **`"merge"`**.
   - Sin regresiones y `0 < gain < 1300` → **`"ask_human"`**.

El umbral de **1.300 €/ronda** procede de la desviación medida entre rondas del baseline (~1.320 €) para evitar desplegar ruido estadístico.

---

## 5. Paso 4 · Decisión final con freno anti-sobreajuste (`coach/decide.py`)

`decide.py BASE NEW [LOG.jsonl ...]` resuelve los nombres de variante en `coach/config.json` (`variants[name].public` y `variants[name].own`) y toma en cada rama el grupo de ejecuciones del **commit más reciente** (`latest_group`, aprovechando que los UUIDv7 de commit ordenan cronológicamente).

Después ejecuta `compare()` por separado:
- **`public`**: sobre los compradores `P-*` (es quien manda).
- **`own`**: sobre los compradores propios no públicos.

Y aplica `combine(public, own)`:

```mermaid
flowchart TD
    C["compare(base, new) sobre públicos P-*"] --> M1{"¿Todos los tests<br/>tienen >= 3 runs?"}
    M1 -- No --> INC["incomplete<br/>(devuelve missing_runs)"]
    M1 -- Sí --> M2{"¿Algún 3/3 cae a <= 1/3<br/>o sube penalty_rate<br/>o gain <= 0?"}
    M2 -- Sí --> DIS["discard (rollback)"]
    M2 -- No --> M3{"¿gain >= +1.300 EUR?"}
    M3 -- No --> ASK["ask_human"]
    M3 -- Sí --> OWN{"¿Existen datos own y<br/>own.new_total < own.base_total?"}
    OWN -- Sí --> ASK2["ask_human<br/>(freno anti-sobreajuste)"]
    OWN -- No --> MRG["merge<br/>(humano aprueba PR y deploy)"]
```

- Si `public.decision != "merge"` o no hay datos `own`: devuelve `public.decision` tal cual (`discard`, `ask_human` o `incomplete`).
- Si `public.decision == "merge"`: solo mantiene **`"merge"`** si `own.new_total >= own.base_total`; si los compradores propios empeoran, degrada el veredicto a **`"ask_human"`** para frenar cambios sobreajustados al set público.

Además calcula `public_moves` y `own_moves` listando cualquier comprador cuya media haya variado `>= 100 €` (formato `P-016 0/3 -> 3/3`).

---

## 6. Herramienta de diagnóstico (`coach/transcripts.py`)

Para entender por qué se pierden ventas antes de proponer un cambio:
- Filtra las ejecuciones completadas por rama y comprador, las puntúa con `score_run()` para etiquetar cada ronda (`## run <id> · <reason> · <eur> EUR`) y renderiza el diálogo (`PABLO` / `CLIENTE`) junto con las llamadas a tools (`-> price_quote ...`, `<- quote ...`, `<- error ...`).
- Omite la salida completa de `get_catalog` para mantener trazas compactas en `coach/traces/`.

---

## 7. Ejecución por CLI y tests

Desde `coach/`:

```bash
# 1. Extraer snapshots por rama@commit desde logs JSONL
python3 extract.py runs ~/.claude/projects/.../agent-*.jsonl

# 2. Valorar un snapshot concreto o comparar dos archivos JSON
python3 score.py runs/coach-v7-offer@01a221d7.json
python3 score.py runs/coach-v3-e2-close@01a221a7.json runs/coach-v7-offer@01a221d7.json

# 3. Ver target_run_id con transcripción pendiente de una variante
python3 decide.py --missing v11

# 4. Veredicto completo (públicos + propios) leyendo config.json y logs del proyecto
python3 decide.py v7 v11

# 5. Generar transcripciones legibles para diagnóstico
python3 transcripts.py traces P-008,P-016 coach/v7-offer

# 6. Suite de tests unitarios (52 tests)
python3 -m unittest discover -p "test_*.py"
```

---

## 8. Limitaciones y detalles operativos a tener en cuenta

1. **Separación entre propios (`T*`/`H*`) y scorer (`S-*`) en `rules.json`:** `decide.py` define `own` como `[t for t in rules["buyers"] if t not in public]`. Si `rules["buyers"]` incluye los perfiles del scorer (`S-001..S-020`), `decide.py` esperará 3 rondas de los `S-*` al evaluar ramas `coach/eval-own-*` (que solo ejecutan `T*` y `H*`), provocando que `own` salga `incomplete`.
2. **Consistencia con Twin:** `score.py` valora contra `coach/rules.json`, no consulta Twin en vivo. Si Nimbus cambia precios o política (como ocurrió a las 13:45), hay que actualizar `coach/rules.json` y tener presente que las rondas previas pasan a valorarse con el catálogo actualizado.
3. **Formato de `price_quote`:** `extract.py` asume que la respuesta de la tool `price_quote` contiene un paso llamado `"Compute quote"` con `output.rows[0].final_monthly_fee`. Si se cambia el nombre interno de ese nodo en el workflow, `_quoted_fee()` devolvería `None` y todas las ventas caerían en `price_mismatch`.
4. **Localización de logs:** `default_logs()` asume rutas de subagentes de Claude Code (`~/.claude*/projects/*hackathon-nov28*/*/subagents/agent-*.jsonl`). Desde otro entorno hay que pasar las rutas de los `.jsonl` como argumentos posicionales.
