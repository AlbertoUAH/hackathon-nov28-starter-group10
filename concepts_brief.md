# Agente coach para el agente de ventas de Nimbus (equipo 10)

* **Autor:** Alberto Fernandez Hernandez
* **Fecha:** 2026-11-28

## Resumen

Construimos un "coach": un programa guiado por Claude que mejora solo al agente de ventas de Nimbus (Pablo). Ejecuta los tests del agente, lee las llamadas perdidas, encuentra la causa que más dinero cuesta, cambia una cosa en el agente, comprueba el cambio con compradores nuevos y lo despliega o lo revierte. Cada paso queda en el CHANGELOG.

Restricciones del README del hackathon y lo que verificamos en nuestra org de HappyRobot:

* Equipo de 3 personas técnicas. Unas 5 horas. Último merge y deploy a las 15:55, congelación a las 16:00.
* El coach solo puede cambiar el prompt del agente, el mensaje inicial y las descripciones de sus tres tools (`get_catalog`, `price_quote`, `create_order`). No puede cambiar nombres ni parámetros de las tools, el catálogo, los precios, las tablas Twin ni los 20 tests públicos.
* El 35% de la nota es la ganancia en EUR con compradores que no vemos. El 15% es la ganancia en los 20 compradores públicos. El 25% es el coach loop (los jueces leen el CHANGELOG). El 25% es la demo.
* Una venta cuenta solo si la ejecución tiene un `create_order` y la Northstar "Order only after an explicit yes, with the quoted price" la calificó `passed`.
* Los 20 tests públicos (P-001 a P-020) están en `development-branch`, no a nivel de workflow. Existe una rama `zz-scorer-public-...` que es del scorer y no se toca nunca.
* Una API key de Anthropic con unos $100. El README dice $100 por persona, así que el fondo real puede ser mayor. Hay que confirmarlo.

## Análisis

**Riesgo principal: un coach que gana en los 20 compradores públicos y pierde con los desconocidos.** El 35% se mide con compradores que no podemos ver. Los 20 públicos sirven solo como chequeo de regresión. Dividimos nuestros tests propios en un conjunto de entrenamiento (el coach lo lee) y uno de holdout (el coach nunca lo lee; solo decide si un cambio se despliega).

**"Un cambio cada vez" choca con el límite de 5 horas.** La regla del README existe para saber qué causó un efecto. No obliga a ejecutar los cambios en serie. Definimos un cambio como una causa diagnosticada en una sección del prompt. Se bifurcan 3 o 4 ramas desde el mismo commit, una hipótesis cada una, y se prueban en paralelo. Los ganadores se mergean de uno en uno y el siguiente candidato se vuelve a probar contra la nueva cabeza. Estimaciones de la revisión: 6 a 10 iteraciones en serie, 15 a 20 en paralelo. Ninguna cifra está medida.

**El ruido de los tests decide todo.** Las conversaciones varían entre ejecuciones. Antes de cambiar nada, ejecutamos el agente sin tocar contra sí mismo 3 veces en todos los tests para medir el suelo de ruido. Los cambios se comparan con deltas pareados por comprador, porque cada test es siempre el mismo comprador. Solo se despliega si la ganancia supera claramente el ruido. Se vuelve a medir el baseline tras cada merge.

**Los compradores públicos contienen un conflicto que el coach puede aprender mal.** P-005 y P-019 aceptan solo si el agente insiste dos veces. P-014 y otros cuelgan si el agente insiste dos veces tras un "no". Una regla del tipo "insiste siempre dos veces" rompe varios tests. Una lectura posible, aún sin probar: el segundo intento debe aportar información nueva (un plan más barato, un descuento permitido, una pregunta) y el agente debe parar ante un rechazo claro. P-005 y P-019 van a una lista de vigilancia, y se acepta que retrocedan si el resultado global y el holdout mejoran. Las tácticas de presión además arriesgan la regla 6 (descalificación).

**El valor de la venta y las penalizaciones se calculan en código, no con el modelo.** Una venta vale 12 × la cuota mensual final más la cuota de alta, salvo que se haya perdonado. Un descuento por encima de la política cuesta −200. Dos `create_order` en una conversación cuentan 0. Un prompt más ansioso probablemente produzca pedidos dobles o pedidos sin un sí claro. Se detectan por los argumentos de las tool calls y se tratan como vetos duros en la decisión. "El plan cubre lo que necesita" y "cabe en el presupuesto" están ocultos en la puntuación real y no se leen directamente; se usa un juez LLM o se tratan solo como etiquetas de diagnóstico.

**El merge y el deploy pueden fallar a medias.** Mergear son tres llamadas: crear PR, mergear PR, crear deployment. Si falla el deployment tras el merge, `development-branch` queda por delante del deploy y no nos pueden puntuar. Las tres llamadas van en una sola función que comprueba que el commit desplegado coincide con la cabeza de `development-branch`, reintenta o revierte si falla, y se ejecuta también al arrancar. Solo un proceso puede mergear y desplegar.

**Capa de guardas entre "proponer" y "aplicar".** El código, no un LLM, debe: permitir editar solo el prompt, el mensaje inicial y las tres descripciones de tools; rechazar cualquier cambio de nombres o parámetros de tools; rechazar texto que dirija al comprador (regla 6) y precios o IDs de persona escritos a mano; limitar el tamaño del diff y la longitud del prompt (un prompt largo puede romper la regla de "3 frases"); y rechazar cualquier rama que coincida con `zz-scorer-*`.

**Decisión de plataforma: Claude Code.** El equipo decidió construir el coach con Claude Code, no con la API cruda de Anthropic. Coincide con lo que recomendó la revisión: un coach propio sobre la API es más de lo que 3 personas pueden construir en 5 horas. La forma prevista es Claude Code sin interfaz (`claude -p`) en un bucle de shell, con el MCP de HappyRobot, más scorer y guardas en código. La regla 2 del README lo permite. Los puntos que siguen sin verificar: si un miembro puede crear una API key de org, si el SDK de TypeScript cubre ramas, commits, PRs y deploy (la doc muestra que cubre tests adversariales; nada de lo que leímos muestra ramas ni deploy), y si el endpoint de token documentado (`platform.happyrobot.ai`, no `.eu.`) funciona para nuestra org EU. Cada paso del loop tiene una tool en el MCP de nuestra org, así que el MCP es el camino más seguro para escribir. No enviar credenciales EU al host no-EU.

**Modo de authoring de HappyRobot.** El MCP exige elegir Classic o Turbo y pasar un `authoring_session_id` en cada llamada. En Turbo las tools clásicas de edición de prompt están prohibidas, así que `update_prompt` puede no funcionar. Se elige el modo en el minuto 0 y se fija en el código. Classic por defecto, solo tras confirmar que `update_prompt` funciona.

**Presupuesto.** Los tests se ejecutan dentro de HappyRobot, así que no gastan nuestro crédito de Anthropic (la cuota de la plataforma es desconocida). Nuestro gasto es leer transcripts y diagnosticar. Estimaciones de la revisión, no medidas: unos 100k tokens por iteración de diagnóstico (menos de $1 con Sonnet) y unos 240k tokens para leer una medición completa de 20 tests. Controles: un registro de gasto a partir del campo `usage` de cada respuesta, guardado en disco y comprobado antes de cada llamada, aborto al 80%, un modelo barato para resúmenes, uno más potente una vez por ronda para diagnosticar, y 20% reservado para la demo. Una sola key compartida es también un límite de tasa compartido y un único punto de fallo.

## Diseño del set de tests propios

* Usar **tests adversariales de la plataforma** (misma Northstar, mismas tool calls, sin tokens de Claude), no un simulador propio. No está verificado que podamos crear tests por MCP (el README no lista una tool para crear tests). Si no se puede, se escriben en la UI.
* Los tests propios van en una rama aparte, de larga vida, que no se mergea nunca, para que no lleguen al scorer. No se editan nunca los 20 tests públicos ni la Northstar.
* Tamaño: empezar con 12 a 20, crecer a 30 o 40 si hay tiempo. Reparto aproximado: 20 de entrenamiento y 15 de holdout. Se generan desde una taxonomía una sola vez y pronto, antes de leer ningún diagnóstico, sin copiar la redacción de las personas públicas. Se revisan unas 5 contra transcripts reales.
* Ejes de la taxonomía: objeciones conocidas (cuota de alta, precio de la competencia, solo línea móvil, pack de TV); objeciones nuevas (permanencia, duda sobre la velocidad, plan familiar, mudanza, problema de crédito, comprador callado u hostil); ajuste de presupuesto y desajuste entre necesidad y plan; tolerancia a la insistencia (cuelga a la primera, cuelga a la segunda, cede a la segunda); sí ambiguo ("quizá", "supongo"); comprador que se arrepiente tras el sí; petición de descuento por encima de la política; petición de un precio que no está en el catálogo.
* Tests trampa de penalización: el agente no debe hacer un segundo pedido, no debe pedir tras un sí ambiguo y no debe inventar precios.
* Hermanos contrafactuales: para cada comprador perdido, una copia con un atributo cambiado. Detecta memorización.
* Validación: ejecutar el baseline sobre los tests propios y descartar los que siempre pasa o siempre falla, porque no aportan señal.
* El coach lee solo transcripts de entrenamiento. El holdout se usa solo para aceptar o rechazar un cambio; el coach ve solo deltas agregados en EUR.

## Objetivos y no objetivos

* **Objetivos dentro del alcance:**
  * Un loop autónomo: medir → diagnosticar → proponer un cambio → guardas → probar → decidir → merge+deploy o rechazar → registrar.
  * Un scorer determinista de ventas, valor en EUR y penalizaciones, con tests unitarios sobre ejecuciones fijas.
  * Una regla de despliegue sobre deltas pareados en EUR con suelo de ruido y puerta de holdout, definida antes del primer cambio.
  * Set de tests propios (entrenamiento + holdout) construido desde una taxonomía.
  * Merge y deploy atómico con post-chequeo, último commit bueno conocido, lock, registro de gasto y archivo STOP.
  * Un CHANGELOG generado desde un registro de solo añadir, con al menos un rollback real.
  * Una grabación de pantalla del loop antes de las 15:55 y una demo que muestre el loop, una llamada en vivo con Pablo y lo que aprendió el coach.
* **Fuera del alcance:**
  * Cambiar nombres o parámetros de tools, el catálogo, los precios, las tablas Twin o añadir webhooks.
  * Editar los 20 tests públicos o la Northstar.
  * Trabajo de voz más allá de la demo.
  * Base de datos, dashboard o interfaz web (basta un directorio `state/` con JSON y el CHANGELOG).
  * Un framework de agentes propio, un grafo multiagente o un agente de diagnóstico aparte.
  * Ajustar pronto las descripciones de tools (se empieza por el prompt y el mensaje inicial).
  * Ediciones a mano del baseline "para arrancar" (solo cuentan los cambios hechos por el coach para el 25%; cualquier edición manual se etiqueta `made by: hand`).

## Alternativas consideradas

* **Claude Code sin interfaz (`claude -p`) en un bucle de shell con el MCP de HappyRobot (elegida).** Es la opción más pequeña y la regla 2 del README la permite. Riesgo: depende de que la autenticación MCP sin navegador aguante varias horas.
* **Coach propio sobre la API cruda de Anthropic (descartada por ahora).** Era la hipótesis inicial. Objeción de la revisión: demasiado para 5 horas y 3 personas. Queda como respaldo solo si Claude Code sin interfaz no funciona. La key de $100 sigue disponible para diagnóstico o jueces LLM.
* **SDK de TypeScript de HappyRobot en lugar del MCP.** No descartado. Sin verificar para ramas, commits, PRs y deploy. Se usa solo si falla el camino MCP.
* **Simulador de compradores propio hecho con Claude.** Rechazado en la revisión: no reproduce la Northstar ni las tool calls de la plataforma, y gasta tokens de Claude.
* **Escribir a mano "insistir dos veces antes de rendirse".** Rechazado: contradice a los compradores que cuelgan tras la segunda insistencia.
* **Dejar que un LLM decida desplegar o revertir.** Rechazado: la aritmética y los umbrales son código; el LLM solo puede explicar el veredicto.
* **Editar los 20 tests públicos para añadir detalle.** Rechazado: el scorer usa su propia copia, y editarlos solo corrompe nuestra medición.

## Estado actual (2026-11-28)

* **Hecho:** el set de tests propios está escrito en local, en `tests/adversarial/`. Son 16 compradores (10 de entrenamiento T01–T10 y 6 de holdout H01–H06), con precios esperados sacados del catálogo, los extras y la política de descuento de Twin (solo lectura). `render.py` los convierte a prompts con el formato de los públicos y comprueba que cada venta esperada cabe en el presupuesto.
* **No hecho:** no hay nada creado en HappyRobot. No se ha ejecutado el baseline sobre los tests propios, así que no sabemos qué tests no aportan señal. Los prompts están en inglés como los públicos; no se ha comprobado el idioma de Pablo.
* **Pendiente de decidir:** modo de authoring (Classic o Turbo) y nombre de la rama de tests (propuesta: `own-tests`, bifurcada desde `development-branch` y sin mergear nunca).
* **Siguiente:** crear la rama, subir los 16 tests, ejecutar el baseline y descartar los que siempre pasan o siempre fallan.

## Decisiones clave y siguientes pasos

**Decidir antes de escribir código (primeros 30 minutos, los tres juntos):**

| Min | Comprobación | Si falla |
|---|---|---|
| 0–5 | ¿Puede un miembro crear una API key de org? | Preguntar a organizadores; usar `claude -p` o MCP con OAuth |
| 0–5 | Elegir y anotar Classic o Turbo | Classic por defecto si `update_prompt` funciona |
| 5–10 | `get_connection_info` devuelve la org correcta | Reautenticar en incógnito |
| 5–10 | `get_adversarial_tests` con `branchId` lista los 20 tests | Preguntar a organizadores |
| 5–15 | Un ciclo manual: rama → `update_prompt` → commit → ejecutar un test → `view_run` | Cambiar de modo o usar el SDK |
| 10–20 | Un script llama a las tools sin navegador | Alternativas en orden: API key de org + SDK, `claude -p`, cliente MCP con token capturado |
| 15–25 | Baseline × 3 en los 20 tests, cronometrado | Bajar a × 2 si hay throttling |
| 20–30 | Congelar el esquema de `view_run` con 5 ejecuciones y puntuarlas a mano; comprobar creación de tests | Extractor LLM como parche |

**Estructura (construir primero medición y decisión, el diagnosticador al final):**
`coach/` (loop, cliente de plataforma, medir, diagnosticar, proponer, guardas, decidir, prompts) · `tests/adversarial/` (etiquetas train/holdout) · `state/` (`experiments.jsonl` de solo añadir y registros de ejecuciones, en el repo para que los jueces verifiquen el CHANGELOG) · un README corto con cómo ejecutarlo. Un único cliente fino de plataforma es el único código que conoce los nombres de las tools MCP, así se puede usar un cliente falso en tests. Acordar los registros tipados `RunRecord`, `MetricsSummary`, `Proposal` y `Decision` antes de repartir el trabajo. La definición de venta y de EUR vive en un solo sitio.

**Reparto entre las 3 personas (T0 = inicio real; confirmarlo):**

| Persona | T0 → 0:30 | 0:30 → 1:30 | Desde 1:30 |
|---|---|---|---|
| **A: plataforma, auth, deploy** | Comprobaciones previas; wrapper de cliente (listar, ejecutar en paralelo, `view_run`) | Función atómica rama → commit → PR → merge → deploy con post-chequeo de igualdad, reintentos y puntero al último commit bueno | Lock, guarda de gasto, ejecutar el loop, procedimiento de parada de las 15:55 |
| **B: medición y decisión** | Leer llamadas perdidas con el equipo | Congelar esquema de `view_run`, scorer, detección de penalizaciones, tests sobre ejecuciones puntuadas a mano, medición del suelo de ruido | Regla de deltas pareados, puerta de holdout, lista de vigilancia (P-005, P-019), generador del CHANGELOG |
| **C: diagnóstico, propuestas, tests** | Leer llamadas perdidas con el equipo | Diagnosticador (ordena causas por EUR perdido); proponedor de un cambio limitado a los objetivos editables | Redactar 20–40 personas con el holdout oculto al proponedor; afinar diagnóstico; guion de demo y grabación |

**Checkpoints:**

| Cuándo | Hito |
|---|---|
| T0 + 0:30 | Requisitos previos resueltos, runtime elegido, baseline capturado (entrada v1 del CHANGELOG) |
| T0 + 1:30 | Primer loop de extremo a extremo en una rama desechable con un cambio simulado |
| T0 + 2:30 | Holdout activo; el loop corre sin supervisión al menos dos iteraciones |
| T0 + 3:30 | Loop estable; demo ensayada; grabación de pantalla hecha |
| 15:15–15:30 | Sin experimentos nuevos; solo despliegues ya validados |
| 15:50–15:55 | Reconciliación final, parada dura (impuesta por el bucle de shell, no por el modelo), CHANGELOG cerrado |
| Antes de 16:15 | Repo subido (público o con acceso para los jueces) y formulario enviado |

**Ideas para la demo:** registrar los rollbacks con la misma estructura que los deploys, incluyendo efecto previsto frente a medido ("previsto +300, medido +40"); informar cada efecto con su suelo de ruido y el reparto train/holdout; contar como historia principal el conflicto de la insistencia; un momento en vivo donde un juez describe un comprador, se convierte en test y se ejecuta contra el baseline y el agente actual en unos 40 segundos.

**Incógnitas abiertas (no asumidas):** si un miembro puede crear API keys; cobertura del SDK en ramas/commits/PRs/deploy; si el token de servicio funciona para la org EU y aguanta horas; cuota de tests y límites de tasa de HappyRobot; varianza entre ejecuciones (la corrida A/A la mide); fondo de crédito ($100 total o $100 por persona); si se pueden crear tests por MCP y si sobreviven a merges; el esquema exacto de `view_run`; cómo comprobar en local "el plan cubre lo que necesita" y "cabe en el presupuesto"; la hora real de inicio.
