# Cómo juntar lo mejor de v2 y v3

Es una propuesta. La decisión de fusionar la toma `coach/score.py` y la ejecuta quien despliega.

## Lo que aporta cada una

| | v2, hechos | v3, cierre |
|---|---|---|
| Contesta permanencia, cargos y duración del descuento | Sí | No, 10 pérdidas |
| Pide la decisión y pide solo tras un sí limpio | No, 4 pedidos anulados | Sí, 0 anulados |
| Cotiza antes de pedir | A medias | Sí |

Los dos cambios tocan secciones distintas del prompt, así que se pueden sumar sin conflicto.

## Lo que ninguna arregla

1. **El callejón sin salida.** Ante un dato que no tiene, Pablo dice que no puede confirmarlo y se niega a hacer el pedido o manda al cliente a otro sitio. 13 pérdidas en v2 y 8 en v3.
2. **El plan que no cabe.** Ofrece el plan superior con descuento temporal en vez de componer uno más barato que cubra lo pedido. 8 pérdidas en v2.
3. **La apertura.** Siguen en el prompt «don't waste their time with questions» y «around 50 euros».

## Orden propuesto

| Versión | Cambio | Qué se espera ver |
|---|---|---|
| v4 | Cierre de v3 más hechos de v2, sin texto nuevo | Las 10 pérdidas por condiciones de v3 bajan y los pedidos anulados siguen en cero |
| v5 | Sustituir «say that you cannot confirm the rest» por una salida. Decir lo que sí se sabe, recordar que el plan base no tiene permanencia y pedir la decisión. Nunca negarse a hacer el pedido ni mandar al cliente a otro canal | Bajan las pérdidas por IVA, subida, canales y latencia |
| v6 | Ofrecer siempre la combinación más barata de plan y extras que cubre lo pedido, y el descuento solo como último paso | P-011, P-020 y P-003 dejan de perderse por precio |
| v7 | Apertura. Una pregunta antes de ofrecer, turnos cortos y fuera el precio de memoria | P-001, P-006 y P-008 dejan de colgar al principio |

Cada fila es una rama propia medida con 3 pasadas.

## Riesgos

- v5 no puede inventar el dato que falta. Solo cambia lo que Pablo hace después de reconocerlo.
- v6 parte de una hipótesis sin comprobar. Que fibra 300 más una línea extra salga por 37 EUR hay que verlo en un `price_quote` real.
- Todas las reglas se escriben como conducta general. Ninguna nombra a un comprador, una cifra o una frase de los 20 públicos.
