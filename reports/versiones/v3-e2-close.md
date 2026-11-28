# v3 · E2, pedir la decisión

- **Rama y commit medido.** `coach/v3-e2-close`, commit `01a221a7-58ad`.
- **Fecha y hora de las pasadas.** 2026-11-28, 11.16, 11.18 y 11.19 hora de Madrid.
- **Qué cambia frente a v1.** Sustituye el párrafo del cierre. Pablo pide la decisión con plan y precio y hace el pedido solo tras un sí claro. No lleva los hechos de v2.

## Resultado

| | Base | v3 |
|---|---|---|
| Ventas válidas por pasada | 9,6 | 10 |
| EUR por pasada | unos 5.770 | unos 6.440 |
| Pedidos anulados por la Northstar | 3 en 60 | 0 en 60 |
| Pedidos sin `price_quote` | 12 en 60 | 2 de 30 |

Venden 3 de 3 P-003, P-012, P-015, P-017 y P-018.
No venden nunca P-002, P-008 y P-016.

## Qué arregla

- Cero pedidos anulados por el juez.
- Casi todos los pedidos van con cotización previa.
- P-003, P-012 y P-015 pasan de vender a veces a vender siempre.

## Qué sigue fallando

Son 20 pérdidas en 60 ejecuciones.

| Causa | Pérdidas | Ejemplo literal |
|---|---|---|
| No sabe las condiciones y manda al cliente a mirarlas | 10 | P-010, «Please check Nimbus Telecom's terms and conditions before signing up» |
| No sabe qué canales trae la tele | 5 | P-002, «Please check with Nimbus Telecom before deciding» |
| No tiene dato de latencia o de llamadas | 3 | P-008, «I can't guarantee a specific ping» |
| Monta mal el plan y se sale de presupuesto | 1 | P-008, cita 81 con tope de 75 |
| No pregunta y suelta el precio de memoria | 1 | P-006, «No need to answer anything… It's around €50 per month» |

Además marca el alta como perdonada en 22 de 30 pedidos sin que el cliente lo pida. En los planes de 1 Gb son 49 EUR regalados cada vez.

## Conclusión

El cierre funciona y es la mejor de las dos. La mitad de lo que pierde son preguntas de condiciones que los hechos de v2 ya contestan.

## Pendiente de comprobar

- 5 ejecuciones sin nota del juez cuando se leyeron, contadas como cero (P-001, P-004, P-016, P-019, P-020).
- Cifra en EUR calculada con la fórmula del README. Falta pasarla por `coach/score.py`.
- La subida sobre la base cabe dentro del ruido medido.
