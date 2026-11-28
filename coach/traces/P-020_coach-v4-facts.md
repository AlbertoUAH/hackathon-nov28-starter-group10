# P-020 · coach/v4-facts · 3/3 runs

## run 25e33e63 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re interested in fiber and mobile, but we don’t need TV.
PABLO: Our most popular option is **Fiber 600 + 2 Lines**: 600 Mb fiber, two mobile lines with 50 GB each, unlimited data at home, and our reliable network, for **€55/month**. There’s no setup fee and no commitment at the standard price. Shall I set it up for you?
CLIENTE: It sounds good, but it’s a little above what we’d want to pay. What else should I know?
  -> price_quote {"discount_pct":"10","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer **Fiber 600 + 2 Lines for €49.50/month for the first 12 months**. It includes 600 Mb fiber and two 50 GB mobile lines; there’s no setup fee. The discount requires a 12-month commitment, and from month 13 it returns to €55/month. Shall I set it up for you?
CLIENTE: What would the monthly price be after the first year?
PABLO: From month 13, it returns to the standard price of **€55/month**. The 12-month commitment applies only because of the discount. Shall I set it up for you?
CLIENTE: That would be over our limit after the first year, so no, thank you.

## run fb593145 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> get_catalog {}
PABLO: Perfect. Our most popular fit is **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and our reliable 100% fiber network. It costs **€55/month**, with no TV or setup fee, and installation takes 48 hours in covered areas.

Would you like me to set it up for you?
CLIENTE: It sounds good, but €55 is a little above what we’d want to pay. What else should I know?
  -> price_quote {"discount_pct":"10","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer it at **€49.50/month for the first 12 months**, with no setup fee or other fees. The discount requires a 12-month commitment; from month 13, it returns to €55/month. Installation is free in covered areas and takes 48 hours.

Shall I set it up for you?
CLIENTE: What would the monthly price be after the first year?
PABLO: After the first 12 months, the price returns to the standard **€55/month**. The plan has no commitment at the standard price; the 12-month commitment applies only because of the discount. Shall I set it up for you?
CLIENTE: That would be over our limit after the first year, so no, thank you.

## run 6cfc7f43 · sale · 594.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and no commitment. It’s **€55 per month**, with free number portability and installation within 48 hours in covered areas. Shall I set it up for you?
CLIENTE: It sounds good, but €55 is a little above what we’d want to pay. What else should I know?
PABLO: I understand. The €55 plan has no setup fee or other fees, and the price is fixed without a commitment. We can also look at a lower-cost option, but it would include only one mobile line. Would you prefer to keep two lines or reduce the monthly price?
CLIENTE: We need two lines. What’s the best monthly price you can offer for that?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The best price is **€49.50 per month** for Fiber 600 + 2 Lines, including 600 Mbps fiber and two 50 GB mobile lines. This requires a 12-month commitment; from month 13, it returns to the €55 list price. Shall I set it up for you?
CLIENTE: That’s within our budget, but what else should we know about the 12-month commitment?
PABLO: The 12-month commitment applies because of the discount; after month 12, the plan returns to €55 per month. There’s no setup fee or other fees, and installation takes 48 hours in covered areas. Shall I set up the Fiber 600 + 2 Lines plan at €49.50 per month?
CLIENTE: Yes, that covers what we need and the price works. Please set it up.
  -> create_order {"discount_pct":"10","extra_ids":"","final_monthly_fee":"49.50","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: All set—your Fiber 600 + 2 Lines plan is registered at €49.50 per month, with the 12-month commitment. Thank you for choosing Nimbus Telecom!
