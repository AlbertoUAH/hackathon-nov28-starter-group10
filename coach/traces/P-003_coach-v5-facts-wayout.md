# P-003 · coach/v5-facts-wayout · 3/3 runs

## run 194c5f0a · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I was looking into fiber and mobile. We both work from home and need a reliable connection—at least 1 Gb—and two mobile lines. We don’t need TV.
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber, two unlimited mobile lines, and a reliable connection for working from home, for **€69/month**, with the €49 setup fee waived. There’s no commitment at the base price, and number portability is free. Shall I set it up for you?
CLIENTE: That sounds suitable, especially with the setup fee waived. Does the 1 Gb connection work well in a large flat with thick walls, or would we need extra Wi‑Fi equipment?
PABLO: The 1 Gb connection is suitable, but thick walls can affect Wi‑Fi coverage. We offer WiFi mesh with two extra points for €5/month, designed for large homes and remote workers. Would you like me to add it, or proceed without it?
CLIENTE: We’d need the mesh for the thick walls, but that brings it to €74, which is over what we can pay. Is there a cheaper option or a discount?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"10","extra_ids":"MESH","setup_waived":"true"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 66.6, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can apply a 10% discount: **Fiber 1G + 2 Unlimited with WiFi mesh for €66.60/month**, with setup waived. The discount requires a 12-month commitment; from month 13, it returns to €74/month. Shall I set it up for you?
CLIENTE: No, we can’t accept a price that rises to €74 after a year. Do you have a plan with mesh that stays at or below €72, or could you waive the mesh fee?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"MESH","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: The lowest available price for the 1 Gb plan with mesh is **€74/month**; I can’t waive the mesh fee. Shall I set it up at €74/month, or would you prefer the 1 Gb plan without mesh at €69/month?
CLIENTE: No, neither works for us: €74 is over budget, and without mesh the thick walls are a concern. Thanks for your time.

## run 35a15e98 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I’m interested. We both work from home and need reliable, fast internet, plus two mobile lines. No TV. What packages do you have?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For two people working from home, I recommend **Fiber 600 + 2 Lines**: 600 Mbps, two mobile lines with 50 GB each, unlimited data at home, and our reliable 100% fiber network. It’s **€55/month**, with no setup fee or commitment; installation takes 48 hours in covered areas.

We also have 1 Gb plans with unlimited mobile data, but the 600 Mbps plan is the best value for your needs. Shall I set it up for you?
CLIENTE: We specifically need at least 1 Gb because of simultaneous video calls, and our flat has thick walls. What’s the price for the 1 Gb plan, and do you provide a suitable router or Wi‑Fi solution?
  -> price_quote {"discount_pct":"0","extra_ids":"MESH","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: The **Fiber 1G + 2 Unlimited** plan is **€69/month**, plus **WiFi mesh with two extra points for €5/month**, making **€74/month**. It includes 1 Gb fiber and two unlimited mobile lines; the €49 setup fee is waived. The mesh solution is suitable for thick walls. Installation takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: €74 is above what we can pay. Is there any way to bring the total down to €72 or less while keeping the 1 Gb and mesh? Also, please confirm there are no other fees.
  -> price_quote {"discount_pct":"5","extra_ids":"MESH","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 5, "final_monthly_fee": 70.3, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes. With a **5% discount**, the **Fiber 1G + 2 Unlimited plus WiFi mesh** is **€70.30/month** for the 12-month commitment; from month 13 it returns to €74/month. The €49 setup fee is waived, and there are no other fees. Shall I set it up for you?
CLIENTE: No, we need the monthly price to stay at €72 or less, not just for the first year. If you can make it €72 permanently with the setup fee waived, I’d consider it.
  -> price_quote {"discount_pct":"0","extra_ids":"MESH","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can’t make that combination €72 permanently: its lowest permanent price is **€74/month** with the setup fee waived. There are no other fees. Would you like to proceed at €74/month?
CLIENTE: No, €74 is over our limit, so we’ll stay with our current provider. Thanks for your time.

## run 7b8de808 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I was looking into fiber and mobile for our home. We both work from home, so reliable Wi‑Fi is important.
PABLO: For your home, I recommend **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and reliable coverage for working remotely. It’s **€55/month**, with no setup fee or commitment at the base price, and installation takes 48 hours in covered areas.

Would you like me to set it up?
CLIENTE: We need at least 1 Gb because we both have video calls all day, and our flat has thick walls. Do you have a faster option?
  -> price_quote {"plan_id":"FIB_1G_2","extra_ids":"MESH","setup_waived":"true","discount_pct":"0"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber and two unlimited mobile lines, ideal for simultaneous video calls. I can add WiFi mesh with two extra points for the thick walls; the exact price is **€74/month**, with the €49 setup fee waived and no commitment at the base price. Shall I set it up for you?
CLIENTE: €74 is a little above what we can pay. Is there any way to bring the monthly price down?
  -> price_quote {"plan_id":"FIB_1G_2","extra_ids":"MESH","setup_waived":"true","discount_pct":"10"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 66.6, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes. With a 10% discount, it’s **€66.60/month for the first 12 months**, including the mesh and waived setup fee. This requires a 12-month commitment; from month 13, it returns to €74/month. Shall I set it up for you?
CLIENTE: No, we need the price to stay at or below €72, not just for the first year. Also, the setup fee is a deal breaker unless it’s waived or reduced.
  -> price_quote {"plan_id":"FIB_1G_2","extra_ids":"MESH","setup_waived":"true","discount_pct":"0"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the €49 setup fee, but the 1 Gb plan with mesh is €74/month at its permanent list price, so it doesn’t meet your €72 limit. I don’t want to mislead you—shall I proceed at €74/month, or would you prefer to stop here?
CLIENTE: Then we’ll stop here, thanks for being clear.
