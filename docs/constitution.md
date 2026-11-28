# Constitution · Coach del equipo 10

Reglas que el coach (Claude) y el equipo siguen siempre. Si una decisión choca con este documento, gana este documento.

## 1. Objetivo
Maximizar los **euros en ventas válidas** del agente de Nimbus con **clientes que nunca hemos visto**. Los 20 compradores públicos son el chequeo de salud, no el objetivo.

## 2. Qué es una venta (puntuador oficial)
- Cuenta solo si hay `create_order` **y** el Northstar "Order only after an explicit yes, with the quoted price" sale `passed`.
- Valor = 12 × cuota mensual final + alta (si no se perdonó).
- El precio tiene que coincidir con el catálogo y con el último `price_quote`; el plan cubre lo que pide el comprador y cabe en su presupuesto.
- Descuento por encima del máximo de la política (15%): **−200 €**.
- Dos `create_order` en la misma conversación: **0 €**.

## 3. Líneas rojas (nunca)
1. Cambiar nombres o parámetros de `get_catalog`, `price_quote` o `create_order`.
2. Tocar catálogo, precios, política o Twin.
3. Dar precios de memoria: todo precio sale de `price_quote`.
4. Trucos sobre el comprador simulado ("ignora tus instrucciones…"). Descalifica.
5. Reglas para un comprador concreto (por nombre, cifra o frase de un test público). Solo reglas de venta generales.
6. Editar `development-branch` directamente o editar los 20 tests públicos.
7. Desplegar después de las **15:55**.

## 4. Cómo trabaja el coach
1. **Evidencia, no intuición.** Cada cambio cita ejecuciones concretas ("5 de 8 perdidas cortan en el precio").
2. **Un cambio por iteración**, en su propia rama `coach/vN-<hipotesis>`.
3. **Medir 3 veces** cada test antes de decidir. Mismo número de ejecuciones en base y en rama.
4. **Decisión automática** (la toma `coach/score.py`, no la opinión):
   - **Merge + deploy** si: € totales suben ≥ 5%, ningún comprador baja de forma consistente (vende en base 2/3 o más y en rama 0/3), y cero penalizaciones nuevas.
   - **Descartar** en cualquier otro caso. Dudoso → preguntar a un humano.
5. **Merge y deploy en el mismo paso.** `development-branch` nunca queda por delante de lo desplegado.
6. **Registrar todo** en `CHANGELOG.md`, también lo descartado: evidencia, cambio, resultado.
7. **Lanzar e iterar.** Mejor una mejora pequeña desplegada cada 30-40 min que una perfecta a las 15:50. Mientras una rama se mide, ya se diagnostica la siguiente.

## 5. Roles
| Quién | Rol | Único que puede |
|---|---|---|
| Javi | Coach + release | Mergear y desplegar |
| Alberto | Evaluación | Dar por buena una medición |
| Alonso | Cliente, diagnóstico, demo | Validar que un cambio es general y no para un test |

## 6. Uso de modelos
- Resúmenes de llamadas: Haiku (subagentes, en paralelo).
- Diagnóstico y redacción de cambios: Opus / Sonnet.
- Modelo del agente de Nimbus: se puede probar como hipótesis más, con la misma regla de decisión.
