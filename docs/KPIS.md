# KPIs in HappyRobot

Eleven KPIs were created for the workflow *Nimbus sales agent (baseline)* (scope `workflow_id
01a21eb1-bd5b-727b-b159-e25e9cbc5c4d`). They all read the Twin table `orders`, which `create_order` fills.

**Limit, read first:** `orders` has no branch, test or run column (`run_id` exists but is empty). Every KPI therefore
mixes the orders of every branch and test running at the same time. Use them to watch alarms and trends over a date
range (for example "since the 13:03 UTC deployment"), not to decide a merge; merges are decided with `coach/decide.py`,
which separates branches and tests.

| KPI | Measures | Good when | Value 13:03–14:00 UTC |
|---|---|---|---|
| Descuentos fuera de política (>10%) | orders with `discount_pct > 10` | 0 (each is −200 EUR) | 0 (20 before 13:03) |
| Pedidos a precio viejo (FIB_600_2 a 55 EUR) | `FIB_600_2`, no discount, fee exactly 55 | 0 | 0 (20 before) |
| Descuentos fuera de escalón (≠ 5 o 10) | discounts that are not an allowed step | 0 | 0 (2 before) |
| % descuentos con setup también perdonado | share of discounted orders that also waived the setup fee | lower | 50% |
| % Fiber 600 + 2 cerrados con descuento | discounted share of the plan that competes with BlueWave | watch with the next KPI | 4.3% |
| Pedidos Fiber 600 + 2 (plan BlueWave) | orders of `FIB_600_2` | higher | 45 |
| Descuento medio aplicado (%) | mean `discount_pct` of discounted orders | lower | 6 |
| % setup perdonado en 1 Gb | waived setup fees on 1 Gb plans | lower, but it cannot tell whether the buyer asked | ~77% |
| Cuota mensual vendida | sum of `final_monthly_fee` | higher | – |
| Pedidos | number of orders | higher | – |
| % pedidos con descuento | share of orders with a discount | lower | ~5% |

The four "must be 0" KPIs are the guardrails: discounts above policy, stale prices, invented discount steps. Since the
v12 policy fix none of them has moved.

```mermaid
flowchart LR
    CO["create_order"] --> WO["Write order"] --> T[("orders<br/>plan · extras · discount · setup_waived · fee · created_at")]
    T --> G["Guardrails (must be 0)<br/>over-policy · stale price · invalid step"]
    T --> M["Margin<br/>avg discount · discount+waiver · setup waived"]
    T --> V["Volume and value<br/>orders · monthly fee · FIB_600_2"]
```
