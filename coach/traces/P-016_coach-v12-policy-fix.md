# P-016 · coach/v12-policy-fix · 1/1 runs

## run e833f2ff · sale · 588.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, about the internet offer.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber of at least 600 Mb and two mobile lines, without TV. What would the exact monthly price be?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The exact price is €49 per month for 600 Mb fiber and two 50 GB mobile lines, with no TV and no other fees. There’s no commitment at this price. Shall I set it up for you?
CLIENTE: Before deciding, can you confirm that €49 is the final monthly price, including installation and any activation fees? And are the two mobile lines included permanently, not just as a promotion?
PABLO: Yes, €49 per month is the final price, with no installation or activation fees. The two mobile lines are included in the plan; there’s no temporary promotion mentioned. Shall I set it up for you?
CLIENTE: That covers what we need. We currently pay €57, so €49 sounds good. Please go ahead—what information do you need to set it up?
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"49","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Great, your order is set up at €49 per month for Fiber 600 with two mobile lines. Installation will be completed within 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
