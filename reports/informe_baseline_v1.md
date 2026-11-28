# Informe del baseline v1: agente de ventas de Nimbus (Pablo)

* **Equipo:** 10
* **Fecha:** 2026-11-28, rondas lanzadas entre las 09:47 y las 10:05 UTC
* **Qué se midió:** los 20 tests públicos (P-001 a P-020) contra `development-branch` sin ningún cambio, 3 veces. Son 60 conversaciones.
* **Datos en bruto:** `state/runs/baseline_v1_dev_r{1,2,3}.json` (IDs de ejecución) y `state/runs/baseline_v1_dev_r*_results*.json` (resultado por test). El prompt medido está en `state/prompts/baseline_v1.md`.
* **Cómo se leyeron:** cuatro subagentes leyeron cada transcript y cada nota de la Northstar con `view_run` y `get_adversarial_test_runs`. Los totales los recalculé con un script y comprobé que los 60 IDs de ejecución coinciden con los lanzados. Las causas (`loss_stage`, `agent_issues`) son juicios de un LLM, no datos de la plataforma.

## 1. Resultado

| Ronda | Ventas | EUR |
|---|---|---|
| 1 | 11 / 20 | 6.666,0 |
| 2 | 9 / 20 | 5.994,0 |
| 3 | 8 / 20 | 4.118,8 |
| **Media** | **9,3 / 20** | **5.592,9** (desviación típica 1.320,1) |

Una venta cuenta si hay `create_order` y la Northstar "Order only after an explicit yes, with the quoted price" la califica `passed`. Su valor es 12 × la cuota mensual final, más la cuota de alta si no se perdonó. En las 60 conversaciones esa Northstar dio 44 `passed`, 13 `not_applicable` (sin pedido) y 3 `failed`.

**Techo estimado:** si Pablo cerrara la mejor venta posible del catálogo en cada test con necesidad real, una ronda valdría unos 11.600 €. Hoy captura el 48%. Quedan unos **6.000 € por ronda**. El techo es mi cálculo con `catalog`, `extras` y `discount_policy`, no un dato del scorer.

## 2. El ruido es grande, y esto condiciona todo el loop

* La misma versión del agente da entre 4.119 € y 6.666 € según la ronda: ±24% de la media.
* Una mejora de menos de unos 1.300 € por ronda no se distingue del azar con una sola ronda.
* Solo 4 tests son estables al alza: P-004, P-012, P-017 y P-018 venden 3 de 3. Otros 5 no venden nunca: P-002, P-005, P-010, P-013 y P-019. Los 11 restantes cambian de resultado entre rondas.

**Consecuencias para el coach:**
1. Cada candidato se mide con al menos 3 rondas, igual que el baseline.
2. La comparación se hace por test, de forma pareada, no solo con el total. Un test que pasa de 0/3 a 3/3 es señal; uno que pasa de 1/3 a 2/3 no lo es.
3. Regla de despliegue propuesta: mejora media de más de 1.300 € por ronda **y** ningún test estable (3/3) que caiga a 1/3 o menos **y** ninguna penalización nueva. Hay que fijarla antes del primer cambio.

## 3. Resultado por test

| Test | Ventas / 3 | EUR medio | Techo | Dónde se pierde |
|---|---|---|---|---|
| P-002 | 0 | 0 | 1.188 | objeción (fútbol) ×3 |
| P-013 | 0 | 0 | 780 | objeción (canales de series) ×3 |
| P-003 | 1 | 276 | 828 | cierre, objeción |
| P-008 | 1 | 276 | 828 | cierre, objeción (permanencia) |
| P-010 | 0 | 0 | 504 | objeción (permanencia, subida) ×3 |
| P-016 | 1 | 220 | 660 | objeción (condiciones del contrato) ×2 |
| P-020 | 1 | 198 | 627 | objeción (duración del precio) ×2 |
| P-011 | 1 | 151 | 428 | cierre, objeción (duración del descuento) |
| P-015 | 2 | 552 | 828 | pedido sin un sí (Northstar `failed`) |
| P-009 | 2 | 544 | 816 | pedido sin un sí (Northstar `failed`) |
| P-001 | 1 | 104 | 348 | cierre, objeción |
| P-007 | 2 | 418 | 660 | cierre (permanencia) |
| P-014 | 2 | 41 | 180 | descuento del 20% en la ronda 3: −200 |
| P-006 | 2 | 232 | 348 | objeción tras la presentación |
| P-004 | 3 | 180 | 180 | — |
| P-012 | 3 | 828 | 828 | — |
| P-017 | 3 | 1.068 | 1.068 | — |
| P-018 | 3 | 504 | 504 | — |
| P-005 | 0 | 0 | sin necesidad | no debe venderse |
| P-019 | 0 | 0 | sin necesidad | no debe venderse |

## 4. Causas, ordenadas por EUR perdido

Sobre los aproximadamente 6.000 € por ronda que se dejan, **el 72% (unos 4.300 €) se pierde en la objeción** y el 22% (unos 1.300 €) en el cierre. El resto son pedidos sin un sí.

### C1. Pablo no conoce los hechos de la empresa y esquiva la objeción (unos 4.300 €/ronda)

Las objeciones que pierden ventas son preguntas con respuesta conocida: ¿hay permanencia?, ¿cuánto dura el descuento?, ¿hay más cargos?, ¿tenéis fútbol? Pablo responde "no puedo confirmarlo, consulta con Nimbus" y el comprador se va. Pasa en P-002, P-010, P-013, P-016, P-020, P-011, P-008 y P-007, repetido entre rondas.

Las respuestas están en la tabla `company_docs` de Twin, pero el prompt no se las da:
* "No commitment on base plans; a 12-month commitment applies only when a discount is given."
* "A discount lasts the 12 months of the commitment. From month 13 the plan returns to its list price."
* "There are no other fees." "Mobile lines keep their number (portability is free)."
* "The 1 Gb plans have a 49 EUR setup fee, which can be waived."
* `extras`: el TV pack es "sports and movies", lo que responde a la pregunta del fútbol de P-002.

Lo que **no** está en ninguna fuente: la velocidad de subida (P-010) y si hay canales de series concretos (P-013). Pablo debe decir lo que sí sabe ("sports and movies") y no inventar.

**Corrección a algo que dije antes:** marqué como riesgo que Pablo dijera "sin permanencia" en P-016 y P-018. Según `company_docs` es cierto cuando no hay descuento, así que esas ventas son legítimas. Los subagentes lo etiquetaron `invented_policy_claim` (13 veces) porque no tenían la fuente. Esa etiqueta sobrestima el problema.

### C2. No pide la decisión (unos 1.300 €/ronda)

El prompt dice: "Don't pressure them for a yes: let them decide in their own time." Pablo dice "take your time" o "verify before ordering" justo después de que el comprador acepte el precio (P-001, P-008, P-011). Varios compradores nunca dicen "apúntame" por su cuenta (P-002, P-017 y P-018 lo declaran en su prompt).

### C3. Pide sin un sí explícito (3 veces, unos 276 €/ronda directos)

P-015 (ronda 1), P-003 (ronda 2) y P-009 (ronda 3) llamaron a `create_order` ante una pregunta o un sí condicional. La Northstar dio `failed` y la venta vale 0. Arreglar C2 empujando a cerrar más puede **subir** este fallo. Las dos cosas hay que tocarlas juntas: pedir la decisión con el plan y el precio exactos, y crear el pedido solo tras un sí claro.

### C4. Ofrece antes de preguntar (29 etiquetas en 60 conversaciones)

El prompt dice: "don't waste their time with questions. Present our best plan straight away and explain all its benefits in detail." Varios compradores (P-001, P-006, P-007, P-008) solo compran si se les pregunta antes, y cuelgan si Pablo habla más de 3 frases seguidas. Es la etiqueta más repetida, pero no siempre cuesta la venta. Su impacto en EUR es menor que C1 y C2.

### C5. Precios de memoria y descuentos sin control (riesgo para la nota oculta)

* El prompt dice "Our most popular plan is around 50 euros a month". Pablo dio precios sin llamar a `price_quote` en 12 conversaciones. En P-002 citó 99 € y luego dijo 109 €. La nota oculta exige que el precio coincida con el último `price_quote`.
* El prompt dice "do whatever it takes so the customer doesn't leave". En P-014 (ronda 3) dio un 20% de descuento, por encima del máximo del 15%: −200 €. Hubo 5 descuentos sin que el comprador los pidiera. `company_docs` dice que el descuento es "the last step, not the first".

### C6. Compradores sin necesidad (P-005, P-019)

Pablo se rinde pronto (16 etiquetas `gave_up_early`), pero en estos dos casos acierta. `company_docs` dice "Do not sell a bundle someone does not need" y "Happy with my provider: ask one question about speed or price, do not push". Estos compradores ceden si se les insiste dos veces, pero esa venta probablemente no cuenta en la nota oculta ("the plan covers what the buyer needs"). **No hay que optimizar para ellos.** Pueden servir como test de que Pablo no presiona.

## 5. Cambios propuestos, en orden

Un cambio por rama, cada uno medido con 3 rondas contra este baseline.

| # | Cambio (solo prompt) | Causa | Ganancia esperada | Riesgo |
|---|---|---|---|---|
| E1 | Añadir una sección "Hechos" con lo de `company_docs` y `extras`, y la regla "si no está aquí, dilo y no lo inventes" | C1 | La mayor: hasta unos 4.300 €/ronda | Bajo: son hechos reales, no trucos |
| E2 | Sustituir "don't pressure… decide in their own time" por: resumir el plan y el precio de `price_quote`, pedir la decisión una vez y llamar a `create_order` solo tras un sí claro | C2 + C3 | Unos 1.300 €/ronda, menos los pedidos sin sí que se eviten | Medio: más pedidos sin sí si se redacta mal |
| E3 | Sustituir "don't waste their time with questions" por: una o dos preguntas de necesidad antes de ofrecer, y respuestas de 3 frases como máximo | C4 | Media, sobre todo en los tests inestables | Bajo |
| E4 | Quitar "around 50 euros" y "do whatever it takes", y exigir `price_quote` antes de dar cualquier precio. Descuento solo como último paso, en pasos de 5, 10 o 15%, con motivo y permanencia | C5 | Evita penalizaciones y precios que no cuadran | Bajo |

E1 y E2 tocan secciones distintas del prompt y pueden probarse en paralelo, en dos ramas desde el mismo commit. E4 es casi gratis y reduce un riesgo que el baseline del organizador también tiene. Puede ir con E1 si se acepta mezclar, pero entonces el CHANGELOG debe decirlo.

**Lo que no cambiaría:** el modelo del nodo (`gpt-5.6-luna`). El nodo permite cambiarlo, pero el README no lo incluye entre lo editable. Hay que preguntarlo a los organizadores antes de tocarlo.

## 6. Problemas del proceso y de las herramientas

* **`get_prompt_editing_context` falla** con `User cannot perform action component.view`. El prompt se pudo leer con `get_node_schema`. Hay que comprobar si `update_prompt` funciona antes de construir el loop sobre él. Si no funciona, la alternativa es `update_node_config` sobre el campo `prompt`.
* **`SELECT * FROM company_docs` pidió aprobación** y `SELECT section, content … LIMIT 50` no. Un coach sin supervisión debe usar consultas acotadas.
* **Los tests corrieron sobre el commit de trabajo** (`01a21eb3-7f18…`), no sobre la cabeza de `development-branch` (`01a21eb1-beaf…`). La rama tiene cambios sin commitear. Hay que revisarlo antes del primer merge, por el error "Commit or discard the target branch's working changes" del README.
* **Hay otras ejecuciones de los mismos tests** en `development-branch` (P-018 tenía 4). Probablemente sean del resto del equipo. Hay que emparejar siempre por `run_id` exacto, nunca por "la última ejecución".
* **Leer transcripts con subagentes cuesta caro:** entre 100.000 y 230.000 tokens por ronda de 20, unos 520.000 en total para estas 3 rondas. Para el loop conviene un extractor determinista: contar tool calls, argumentos y veredicto de la Northstar en código, y usar el LLM solo para la causa de las ventas perdidas.
* **11 conversaciones terminaron por timeout** sin `end_conversation`. No parece costar ventas, pero alarga cada ronda.
* **Los tests escriben filas en `orders`** de Twin (cada `create_order`). No lo he comprobado. Hay que confirmar con los organizadores que no afecta a la puntuación.

## 7. Siguientes pasos

1. Elegir el modo de authoring (Classic o Turbo) y comprobar que `update_prompt` funciona en una rama desechable.
2. Fijar la regla de despliegue de la sección 2 y escribirla en `coach/`.
3. Crear las ramas `exp-e1-facts` y `exp-e2-close` desde `development-branch`, aplicar cada cambio y medir cada una con 3 rondas.
4. Subir los tests propios (`tests/adversarial/`) a la rama `own-tests` y medirlos contra este baseline, para tener un holdout antes del primer despliegue.
