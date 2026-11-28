# P-007 · coach/v12-policy-fix · 1/1 runs

## run 14f16ceb · sale · 588.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yeah? Make it quick please.
CLIENTE: Hi Pablo. We’ve just moved in together and need fiber—at least 600 Mb—and two mobile lines. No TV.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The best fit is Fiber 600 + 2 Lines: 600 Mb fiber, two mobile lines with 50 GB each, and no TV, for €49 per month. There’s no commitment or other fees. Shall I set it up for you?
CLIENTE: That sounds good, but we’re students, so it has to be cheap. We currently pay €58, and our maximum is €55 per month. Is the €49 price guaranteed, with no extra fees?
PABLO: Yes—€49 per month is the list price, with no extra fees, and there’s no commitment. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"49","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your Fiber 600 + 2 Lines plan is set up at €49 per month. Installation will be completed within 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
