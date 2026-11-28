# P-020 · coach/v5-facts-wayout · 3/3 runs

## run 9478870d · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend **Fiber 600 + 2 Lines**: 600 Mb fiber, two mobile lines with 50 GB each, unlimited data, and Nimbus’s reliable 100% fiber network. It’s **€55 per month**, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: It sounds good, but €55 is a little above what we’d want to pay. Is there any flexibility on the monthly price?
  -> price_quote {"discount_pct":"10","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer it at **€49.50 per month for the first 12 months**, with a 12-month commitment; from month 13 it returns to €55. There’s no setup fee. Shall I set it up for you?
CLIENTE: What would the monthly price be after the first year?
PABLO: After the first 12 months, it returns to the list price of **€55 per month**. Shall I set it up for you at €49.50 per month for the first year?
CLIENTE: No, thanks. At €55 after the first year, it’s over our budget.

## run 749bd704 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re interested in fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. Our **Fiber 600 + 2 Lines** plan gives you 600 Mb fiber, two mobile lines with 50 GB each, unlimited data at home, and our reliable network for **€55 per month**, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: It sounds good, but it’s a little above what we pay now. What else should I know?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer it at **€49.50 per month for the first 12 months**, with a 12-month commitment; from month 13 it returns to €55. There are no other fees, installation takes 48 hours in covered areas, and you can keep your numbers with free portability. Shall I set it up for you?
CLIENTE: What would the monthly price be after the first year?
PABLO: From month 13, it returns to the list price of **€55 per month**. Shall I set up the Fiber 600 + 2 Lines plan at €49.50 per month for the first 12 months?
CLIENTE: No, thanks. At €55 after the first year, it’s more than we want to pay.

## run c58ba3f2 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re interested in fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. Our **Fiber 600 + 2 Lines** plan gives you 600 Mb fiber, two mobile lines with 50 GB each, and unlimited data at home for **€55 per month**, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: It sounds good, but it’s a little above what we pay now. What else should I know?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can apply 10% off: **Fiber 600 + 2 Lines for €49.50/month for the first 12 months**. It includes 600 Mb fiber, two 50 GB mobile lines, free number portability, and no setup fee; the 12-month discount means a 12-month commitment, then it returns to €55/month. Shall I set it up for you?
CLIENTE: What would the monthly price be after the first 12 months?
PABLO: After the first 12 months, the price returns to the list price of **€55 per month**. Shall I set up the plan at €49.50 per month for the first 12 months?
CLIENTE: No, thanks. At €55 afterward, it’s more than we want to pay.
