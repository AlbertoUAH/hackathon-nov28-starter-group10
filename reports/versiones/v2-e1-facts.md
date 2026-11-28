# v2 · E1, hechos de Nimbus

- **Rama y commit medido.** `coach/v2-e1-facts`, commit `01a221a7-57cb`.
- **Fecha y hora de las pasadas.** 2026-11-28, 11.16, 11.18 y 11.19 hora de Madrid.
- **Qué cambia frente a v1.** Añade al final del prompt una sección con los hechos de `company_docs` y la regla de no inventar. El resto del prompt no se toca.

## Resultado

| | Base | v2 |
|---|---|---|
| Ventas válidas por pasada | 9,6 | 7 |
| EUR por pasada | unos 5.770 | unos 4.070 |
| Pedidos anulados por la Northstar | 3 en 60 | 4 en 60 |
| Pedidos sin `price_quote` | 12 en 60 | 6 de 25 |

Venden 3 de 3 P-007 y P-018.
No venden nunca P-002, P-008, P-011, P-013 y P-020.

## Qué arregla

- Ninguna pérdida por la pregunta de permanencia. En la base era la causa principal.
- P-007 pasa de 2 de 5 a 3 de 3.

## Qué sigue fallando

Son 28 pérdidas en 60 ejecuciones.

| Causa | Pérdidas | Ejemplo literal |
|---|---|---|
| El cliente pregunta un dato que no está en los hechos y Pablo se bloquea | 13 | P-012, «I won't place the order without confirmation» |
| Ofrece un descuento temporal en vez de un plan que quepa en el presupuesto | 8 | P-011, «your current €36 plan may be better value» |
| Hace el pedido sin un sí limpio | 4 | P-015, pedido tras «If the €69 price is guaranteed, I'm ready to proceed» |
| Se rinde al primer «no me interesa» | 3 | P-001, «Understood. Thank you for your time. Goodbye.» |

Los datos que faltan son IVA incluido, velocidad de subida, canales de la tele, latencia y garantía de cobertura del mesh.

## Conclusión

Los hechos funcionan donde llegan, pero la regla «Never invent an answer» no dice qué hacer después, y Pablo cancela él mismo la venta. Sola no mejora la base. Necesita el cierre de v3 y una regla para el dato que falta.

## Pendiente de comprobar

- 5 ejecuciones sin nota del juez cuando se leyeron, contadas como cero (P-002, P-004, P-014, P-017, P-020).
- Cifra en EUR calculada con la fórmula del README. Falta pasarla por `coach/score.py`.
