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
- [ ] API key de la org en `~/.happyrobot_key` y primera ejecución real del extractor → `coach/runs/base.json`
- [ ] Cotejar la cifra de Alberto con `score.py`
- [ ] Fijar la regla de merge teniendo en cuenta el ruido medido (antes del primer cambio)
- [ ] CHANGELOG `v1 · starting agent` con la cifra base (€ y ventas sobre 3 tandas)

## Hito 2 · Primer cambio desplegado (11:40–12:15) ← objetivo: algo live antes de las 12:15
- [ ] Subagentes Haiku resumen cada llamada perdida en 1 línea: dónde y por qué
- [ ] Agrupar causas por € perdidos
- [ ] v2: la causa que más cuesta → rama → 3 tandas → decidir → merge+deploy o descartar → CHANGELOG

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
