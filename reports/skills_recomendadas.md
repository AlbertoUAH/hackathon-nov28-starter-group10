# Skills recomendadas para el coach

* **Fecha:** 2026-11-28
* **Repos revisados:** [anthropics/knowledge-work-plugins (sales)](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales), [TheCraigHewitt/sales-skills](https://github.com/TheCraigHewitt/sales-skills) y [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
* **Alcance:** se revisó solo el índice de cada repo, no el contenido de cada `SKILL.md`. Hay que leerlas antes de usarlas.

## Para qué las queremos

El coach no vende: lee transcripts, diagnostica por qué se pierde la venta y reescribe el prompt de Pablo, que hace llamadas B2C de unos 8 turnos. Las skills le sirven al coach como material de consulta en dos pasos:

* **Diagnosticar:** agrupar las llamadas perdidas por causa.
* **Proponer:** elegir una regla concreta para el prompt.

No se copian al prompt de Pablo.

## Recomendadas

| Skill | Enlace | Paso del coach | Por qué |
|---|---|---|---|
| `objection-handling` | [skills/objection-handling](https://github.com/TheCraigHewitt/sales-skills/tree/main/skills/objection-handling) | Proponer | El 72% del dinero perdido en el baseline se pierde en la objeción (precio, permanencia, competencia) |
| `cold-call` | [skills/cold-call](https://github.com/TheCraigHewitt/sales-skills/tree/main/skills/cold-call) | Proponer | Llamada saliente: decir quién eres y por qué en el primer turno, con turnos cortos. Coincide con lo que exigen los compradores |
| `discovery-call` | [skills/discovery-call](https://github.com/TheCraigHewitt/sales-skills/tree/main/skills/discovery-call) | Proponer | Preguntar la necesidad antes de ofrecer, el fallo más repetido (29 de 60 conversaciones) |
| `call-debrief` | [skills/call-debrief](https://github.com/TheCraigHewitt/sales-skills/tree/main/skills/call-debrief) | Diagnosticar | Analiza una llamada ya cerrada: resultado y señales de riesgo |
| `win-loss-review` | [sales/skills/win-loss-review](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales/skills/win-loss-review) | Diagnosticar | Busca patrones en las ventas perdidas. Solo como inspiración: está pensada para un CRM conectado |

Las cuatro de TheCraigHewitt tienen licencia MIT.

## No recomendadas

| Skill o repo | Motivo |
|---|---|
| [marketingskills](https://github.com/coreyhaines31/marketingskills) (casi todo) | SEO, ads y landing pages: no aplica a una llamada de venta |
| `marketing-psychology`, `offers` (marketingskills) | Urgencia, anclaje y descuentos. Riesgo de la regla 6 (convencer al comprador con trucos descalifica el cambio) y de descuentos fuera de política (−200) |
| Resto del plugin de Anthropic | Depende de CRM, email y calendario, que no tenemos |
| `negotiation`, `proposal-pricing` (TheCraigHewitt) | BATNA y anclaje no encajan con un catálogo de precio fijo y un descuento de 5, 10 o 15% |

## Cómo usarlas

1. **Leer cada `SKILL.md` antes de usarla.** Una skill son instrucciones que ejecuta un coach con permisos de merge y deploy en HappyRobot.
2. **Copiarlas al repo**, en `.claude/skills/`, anotando el commit de origen. No instalar el plugin entero. Así queda revisado lo que usa el coach y los jueces pueden verlo.
3. **Extraer una o dos reglas por cambio.** Copiar SPIN o MEDDIC entero alarga el prompt de Pablo y vuelven los monólogos (varios compradores cuelgan a partir de 3 frases seguidas).
4. **Los hechos de Nimbus mandan.** Lo que más ventas mueve son los hechos de `company_docs` (permanencia, cargos, duración del descuento), no un framework de ventas.

## Siguiente paso propuesto

Leer las cuatro skills de TheCraigHewitt y escribir dos skills propias, cortas y revisadas:

* `nimbus-diagnose`: agrupa las pérdidas por causa y EUR perdido.
* `nimbus-propose`: propone un solo cambio en el prompt, con las guardas (solo prompt, mensaje inicial y descripciones de tools; sin trucos; sin precios inventados).
