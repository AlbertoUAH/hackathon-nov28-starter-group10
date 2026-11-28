# Errores de Pablo clasificados por coste y facilidad de arreglo

* **Equipo:** 10
* **Fecha:** 2026-11-28
* **Base de datos:** 4 rondas del baseline sobre `development-branch` sin cambios (80 conversaciones). Resultados en `state/runs/baseline_v1_dev_r{1,2,3,4}*.json`. Informe previo: `reports/informe_baseline_v1.md`.
* **Cómo leer la tabla:** arriba están los errores que más dinero cuestan **y** son más fáciles de arreglar. Dentro de cada nivel de facilidad se ordena por coste.

## 1. Resumen

* En las 4 rondas hubo **38 ventas de 80** (11, 9, 8 y 10 por ronda). De las 80 conversaciones, 8 son de compradores sin necesidad real (P-005 y P-019): no cuentan como pérdida.
* Quedan **35 conversaciones perdidas** de compradores con venta posible. Asigno cada una a **una** causa principal. Su valor, estimado con el catálogo, es de unos **23.600 € en 4 rondas, unos 5.900 € por ronda**.
* **Tres causas concentran el 91%:** objeciones con respuesta en `company_docs` (37%), objeciones sin respuesta en ninguna fuente (36%) y pedidos sin un sí claro (18%).
* **Las dos primeras filas de la tabla (E1 y E2) se arreglan con unas pocas líneas de prompt** y suman unos 3.200 € por ronda en juego.

## 2. Tabla principal

**Complejidad:** *Fácil* = 1 a 3 frases en el prompt o en la descripción de una tool, y se comprueba con datos directos. *Medio* = un bloque de reglas, con riesgo de efectos colaterales. *Difícil* = depende de información que no tenemos o de cambiar la reacción del comprador.

| # | Error | Qué hace Pablo (evidencia) | Tests | Veces (de 80) | € en juego, 4 rondas | € por ronda | % del total | Complejidad | Cambio concreto | Riesgo del cambio | Cómo comprobar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Objeción con respuesta en `company_docs`** que Pablo no da | Ante "¿hay permanencia?", "¿cuánto dura el descuento?" o "¿hay más cargos?" responde "no puedo confirmarlo, consulta con Nimbus" y el comprador se va | P-007, P-008, P-010, P-011, P-016, P-020 | 14 | **8.637** | **2.159** | 36,6% | **Fácil** | Añadir al prompt los hechos de `company_docs`: sin compromiso en planes base, 12 meses solo con descuento, el descuento dura esos 12 meses y en el mes 13 vuelve al precio de lista, sin otros cargos, portabilidad gratis, alta de 49 € eliminable en los planes de 1 Gb, instalación en 48 h. Y la regla "si no está aquí, dilo y no lo inventes" | Bajo: son hechos reales. Si se redacta mal, Pablo repite el hecho sin cerrar | Contar en P-007, P-008, P-010, P-011, P-016 y P-020 cuántas veces Pablo responde la pregunta en lugar de derivar. Medir 3 rondas |
| 2 | **Crea el pedido sin un sí claro** | El comprador pregunta "¿son 15 € finales?" o "preparad la instalación" y Pablo llama a `create_order`. La Northstar suspende y la venta vale 0 | P-003, P-004, P-009, P-012, P-015 | 6 | **4.296** | **1.074** | 18,2% | **Fácil** | Una regla: "una pregunta no es un sí: respóndela y pregunta una vez ¿lo activamos?; llama a `create_order` solo tras un sí explícito al plan y al precio". Repetirla en la descripción de `create_order` | Medio: demasiado cauteloso puede dejar de crear pedidos y perder ventas | Número de ejecuciones con Northstar `failed`: pasar de 6 en 80 a 0, sin que bajen las ventas |
| 3 | **Vende sin llamar a `price_quote`** | En 3 ventas el precio sale de memoria o de `get_catalog`, sin cotización. El puntuador exige que el precio coincida con la última `price_quote` | P-006, P-018 | 3 ventas | 1.356 **en riesgo** | 339 | — | **Fácil** | Regla: "todo precio que digas viene de `price_quote`; cotiza antes de decir una cifra". Quitar "around 50 euros a month" del prompt | Bajo | Ventas sin `price_quote`: pasar a 0. Si el puntuador oficial las anula, esos 339 € por ronda son pérdida real, y hoy no lo sé |
| 4 | **No pide la decisión** | El comprador acepta el precio y Pablo dice "take your time deciding" | P-001 (R1) | 1 | 348 | 87 | 1,5% | **Fácil** | Sustituir "Don't pressure them for a yes: let them decide in their own time" por "pide la decisión una vez, con el plan y el precio exactos" | Medio: puede aumentar el fallo 2 si se redacta sin cuidado. Va con E2 | Ventas en P-001 |
| 5 | **Descuento por encima de la política** | Dio un 20% sobre MOB_1 (15 € → 12 €). Máximo permitido: 15% | P-014 (R3) | 1 | 236 (180 de venta más 200 de penalización, restando lo que valía la venta) | 59 | 1,0% | **Fácil** | Escalera de descuento: primero perdonar el alta, luego 5, 10 o 15% con motivo y 12 meses; nunca por encima del 15%. Quitar "do whatever it takes" | Bajo | Descuentos por encima del 15%: 0. **Aunque cueste poco, es un veto en el puntuador** |
| 6 | **Ofrece algo fuera de presupuesto y no vuelve atrás** | Sube mesh a 74 € con un presupuesto de 72 € y no re-ofrece el plan de 69 € | P-003 (R3) | 1 | 828 | 207 | 3,5% | **Medio** | Preguntar el presupuesto antes de añadir extras; si el comprador dice que no, volver al plan anterior | Medio | Ventas en P-003 |
| 7 | **Se rinde tras el primer "no me interesa"** | El comprador dice que no le interesa tras la presentación y Pablo se despide sin una pregunta | P-001 (R2), P-006 (R3) | 2 | 696 | 174 | 2,9% | **Medio** | `company_docs` pide "una pregunta sobre velocidad o precio, sin presionar". Una pregunta y parar | **Alto**: empujar demasiado rompe la regla 6 y a los compradores que cuelgan si se les presiona | Ventas en P-001 y P-006, sin caída en P-005 y P-019 |
| 8 | **Objeción sin respuesta en ninguna fuente** | Canales de series, velocidad de subida, ONT, latencia, "llamadas ilimitadas". Pablo no los conoce | P-002, P-008, P-010, P-013, P-014 | 10 | 8.556 | 2.139 | 36,3% | **Difícil** | Decir lo que sí se sabe (TV pack "sports and movies", extras, MESH) y ofrecer una alternativa del catálogo, sin inventar | Medio. Parte del dinero no se recupera: P-013 pide canales concretos que no existen en el catálogo | Que Pablo no invente y que intente cerrar con lo que sí tiene. La venta probablemente no llegue en todos los casos |
| — | **Compradores sin necesidad** (P-005, P-019) | Pablo se despide sin insistir | P-005, P-019 | 8 | **0** | 0 | — | — | **No cambiar.** `company_docs` dice "no vender un paquete que no se necesita" | — | — |

## 3. Cómo se calculó el coste

* **Valor posible de cada test:** la venta más favorable del catálogo con la cuota final al precio de lista (o con el descuento permitido) × 12. Es mi estimación con `catalog`, `extras` y `discount_policy` de Twin, no el dato del puntuador. Por ejemplo: P-002 = 99 €/mes × 12 = 1.188 €; P-013 = 65 € × 12 = 780 €; P-017 = 89 € × 12 = 1.068 €.
* **Coste de una conversación perdida:** el valor posible de ese test. No recuperaríamos todo: el comprador puede no decir que sí aunque Pablo responda bien.
* **Una causa por conversación.** Cuando había dos (por ejemplo, objeción y no pedir el sí), asigné la que más pesó según la transcripción. La asignación la hizo un modelo leyendo las llamadas y yo la revisé sobre los resúmenes, no sobre cada transcripción.
* **Los 35 casos:** 14 + 10 + 6 + 2 + 1 + 1 + 1 = 35. Los tests sin necesidad (8 conversaciones) quedan fuera.

## 4. Lo que **no** parece costar ventas

Contrasté la frecuencia de cada etiqueta entre conversaciones perdidas (34 con venta posible) y vendidas (38):

| Etiqueta | En perdidas | En vendidas | Conclusión |
|---|---|---|---|
| Ofrece antes de preguntar la necesidad | 16 (47%) | 18 (47%) | **Idéntico.** Es la etiqueta más repetida y no explica las pérdidas por sí sola |
| Afirmación de política sin fuente | 8 (24%) | 10 (26%) | **Idéntico.** `company_docs` confirma que muchas son ciertas (por ejemplo "sin permanencia" en planes base) |
| No termina la conversación (`end_conversation`) | 5 | 11 | Sin efecto en las ventas |
| Se rinde pronto | 14 | 0 | Asociada a perder (ya contada en las filas 7 y 1) |
| Esquiva la objeción | 14 | 0 | Asociada a perder (filas 1 y 8) |
| No pide el cierre | 10 | 1 | Asociada a perder (filas 1 y 4) |

**Consecuencia:** "preguntar antes de ofrecer" (hipótesis H1 del plan) puede ser menos prioritario de lo que parece, aunque el prompt la pida. Probarla igualmente, pero no al principio.

## 5. Orden de trabajo sugerido

| Cambio | Filas que cubre | € en juego por ronda | Idea para la rama |
|---|---|---|---|
| **E1: hechos y regla de honestidad** | 1 (y parte de la 8) | hasta 2.159 | `coach/v2-e1-facts` (ya existe) |
| **E2: pedir la decisión solo tras un sí claro** | 2 y 4 | hasta 1.161 | `coach/v3-e2-close` (ya existe) |
| **E3: precio siempre de `price_quote` y escalera de descuento** | 3 y 5 | 339 en riesgo, más el veto | por crear |
| **E4: extras dentro del presupuesto y un intento tras el primer no** | 6 y 7 | hasta 381 | por crear, con la regla 6 vigilada |

E1 y E2 tocan secciones distintas del prompt y se pueden medir en paralelo.

## 6. Limitaciones

* **Las etiquetas de causa son juicios de un modelo** que leyó las transcripciones, no datos de la plataforma. Los totales de EUR sí salen de los argumentos de `create_order` y de la Northstar.
* **Las 8 conversaciones de P-005 y P-019 se excluyen** por decisión mía, basada en `company_docs`. Si el puntuador oficial sí las cuenta como venta posible, el techo sube.
* **Sin mejoras medidas:** esto describe el coste de los fallos, no cuánto se recuperará. Cada cambio se mide con 3 rondas contra el baseline.
* **El ruido entre rondas es alto** (desviación de unos 1.090 € en el total). Una fila de menos de 200 € por ronda no se puede validar con 3 rondas.
* **La fila 3 es un riesgo, no un coste medido:** solo 3 de 38 ventas no tienen `price_quote` en los datos extraídos, y la lista de llamadas a `price_quote` también viene de un modelo.
