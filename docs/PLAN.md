# Plan para ganar · Equipo 10

Principio: **lanzar e iterar todo el rato**. Cada bloque termina con algo desplegado o descartado y anotado. Reglas en [constitution.md](constitution.md).

## Hito 0 · Arranque (10:55–11:15)
- [x] MCP conectado, org Team 10, 20 tests visibles
- [x] Tanda 1 de línea base lanzada (20 tests sobre `development-branch`)
- [x] Modo Classic + sesión de edición abierta
- [x] Probar escritura (10:59): rama `coach/smoke`, `update_prompt`, commit y test sobre la rama. **Nunca mergear `coach/smoke`**
  - `update_prompt` funciona; `get_prompt_editing_context` falla (`component.view`) → leer el prompt con `get_node_schema`
  - `get_adversarial_test_runs` devuelve ejecuciones de **todas** las ramas → filtrar por `branch_name` y `commit_id`
- [ ] Repo privado del equipo creado, Alberto y Alonso con acceso y MCP conectado

## Hito 1 · Medidor mínimo (11:15–11:40)
- [x] `coach/score.py` (11:04, 17 tests en verde): entra JSON de ejecuciones → € por test, ventas, penalizaciones, veredicto merge/descartar. Reglas y compradores en `coach/rules.json`
- [x] Tandas de línea base: 3 rondas medidas por Alberto (`reports/informe_baseline_v1.md`): media 5.592,9 €, 9,3/20 ventas, desviación 1.320 €
- [x] `coach/extract.py` (11:09, tests en verde): baja ejecuciones y mensajes por la API sin usar el LLM
- [ ] Recoger por el **MCP** (sin API key) base, E1 y E2 → `coach/runs/*.json`
- [ ] Cotejar la cifra de Alberto con `score.py`
- [x] Regla de merge fijada (11:18): +1.300 €/ronda, sin tests 3/3 que caigan a ≤1/3 ni penalizaciones nuevas
- [ ] CHANGELOG `v1 · starting agent` con la cifra base (€ y ventas sobre 3 tandas)

## Hito 2 · Primer cambio desplegado (11:40–12:15) ← objetivo: algo live antes de las 12:15
- [x] Subagentes Haiku resumen cada llamada perdida en 1 línea: dónde y por qué
- [ ] Agrupar causas por € perdidos
- [x] E1 (`coach/v2-e1-facts`, commit `01a221a7-2326`) y E2 (`coach/v3-e2-close`, commit `01a221a7-23d5`): 3 rondas lanzadas en cada una
- [x] E1 descartada (11:33). **E2 desplegada (11:39)**: +1.409 €/ronda (estricta), commit `01a221bc-8724`
- Ojo: `development` **auto-despliega** con cada commit y cada merge en `development-branch`
- [x] v4 y v5 (datos de empresa sobre E2) medidas y **descartadas** (11:47)
- [x] Pérdidas de v4 leídas (`coach/traces/`)
- [x] **v7 desplegada (12:18)**: +1.907 €/ronda sobre E2 (estricta)
- [x] v8 (apertura) y v9 (datos desconocidos) medidas en públicos y propios (12:40): ninguna mejora a v7
- [x] v7 comprobada en 16 compradores propios: +2.035 €/ronda sobre E2
- [x] v10 (líneas extra, propuesta de Alberto) medida con `/coach`: descartada (12:58)
- [x] Loop del coach empaquetado (12:55): `/coach`, agentes `coach-runner`/`coach-collector`, `coach/decide.py`, `coach/README.md`
- [ ] Probar `/coach` en una sesión nueva (los agentes se cargan al arrancar) y grabar un ciclo antes de las 15:30
- [ ] Pendientes: exigir `price_quote`; `create_order` solo con números (un pedido con "15 EUR/month" falló al escribirse); no perdonar el alta sin que lo pidan

## Hito 3 · Loop continuo (12:15–14:45)
Un ciclo cada 30-40 min, siempre con la siguiente hipótesis preparada mientras se mide la actual.

Backlog inicial (del prompt actual; se reordena con la evidencia de la línea base):
| # | Hipótesis general | Por qué |
|---|---|---|
| H1 | Preguntar uso, líneas, TV y lo que paga hoy **antes** de ofrecer; frases cortas (≤3) | El prompt prohíbe preguntar y pide monólogos; varios compradores cuelgan por eso |
| H2 | Preguntar el presupuesto y elegir el plan que cubre las necesidades con el **mayor valor dentro del presupuesto** | Ingreso = 12 × cuota; vender barato deja dinero en la mesa |
| H3 | Pedir la decisión explícitamente tras el precio ("¿lo activamos?") | El prompt dice "no pidas el sí"; varios compradores nunca lo dicen solos |
| H4 | Escalera de precio: primero perdonar el alta, luego 5%, 10%, 15% solo con motivo; nunca más de 15% | Se regala 10% cuando 5% bastaba (P-020: −33 €) |
| H5 | Precio solo vía `price_quote`, y decir permanencia de 12 meses si hay descuento | Política de Nimbus; evita ventas inválidas |
| H6 | Extras que encajan (MESH para casa grande, TV si la pide) dentro del presupuesto | Más cuota, y sin el extra no "cubre lo que necesita" |
| H7 | Si no necesita nada (se muda, acaba de firmar): no vender, ofrecer llamar luego | Una venta forzada vale 0 y arriesga el Northstar |
| H8 | Tras el sí: un solo `create_order` con el precio exacto del último quote y cerrar corto | Dos pedidos = 0; hablar tras el sí hace colgar |
| H9 | Probar otro modelo para el agente (p. ej. Sonnet 5.5) | Mismo criterio de decisión |

Reglas del loop: un cambio por rama, 3 tandas, decide `score.py`, todo al CHANGELOG.

## Hito 4 · Generalización (14:45–15:15)
- [ ] Alonso crea 6-8 compradores propios nuevos (perfiles distintos a los públicos)
- [ ] Correr la versión desplegada sobre ellos; si algo se rompe, último ciclo de arreglo
- [ ] Revisar el prompt: ninguna regla específica de un test público

## Hito 5 · Entrega (15:15–15:55)
- [ ] 15:30 grabación de pantalla de un ciclo completo del coach
- [ ] 15:45 último merge+deploy; comprobar que `development-branch` == despliegue
- [ ] 15:55 parar el loop
- [ ] README del repo (cómo correr el coach), CHANGELOG completo, acceso a jueces
- [ ] Antes de 16:15: formulario (equipo 10, link al repo, CHANGELOG)
- [ ] 16:00–16:30: preparar demo (loop grabado + llamada en vivo con Pablo + qué aprendió el coach)
