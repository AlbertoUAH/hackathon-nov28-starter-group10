# P-018 · coach/v12-policy-fix · 1/1 runs

## run e0facce2 · sale · 504.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I was actually going to call you.
CLIENTE: Yes, that’s right. I’m looking to switch and need fiber of at least 600 Mb plus one mobile line, without TV. What options do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The best fit is **Fiber 600 + 1 Line**: 600 Mb fiber, one 30 GB mobile line that keeps your number, unlimited data at home, and no TV or extra fees. It’s **€42 per month**, with no commitment at list price. Shall I set it up for you?
CLIENTE: Before deciding, is there any commitment with this offer?
PABLO: No. At the €42 list price, there’s no commitment. A 12-month commitment applies only if you choose a discounted price.
CLIENTE: Great, that covers what I need. Please set it up at €42 per month, with no commitment.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"42","plan_id":"FIB_600_1","setup_waived":"false"}
PABLO: Perfect, your Fiber 600 + 1 Line plan is set up at €42 per month with no commitment. Thank you for choosing Nimbus Telecom!
