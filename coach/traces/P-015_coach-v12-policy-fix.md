# P-015 · coach/v12-policy-fix · 1/1 runs

## run e5fb1630 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yes, hi, go ahead.
CLIENTE: Yes, I’m interested in fiber and mobile, but I don’t need TV. What packages do you have?
  -> get_catalog {}
PABLO: For fiber and mobile, our most popular option is **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, and unlimited data at home, for **€49 per month**. Installation is included within 48 hours in covered areas, and you can keep your numbers. Shall I set it up for you?
CLIENTE: I need at least 1 Gb fiber, so 600 Mbps won’t work. Do you have a gigabit option with two mobile lines?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Yes: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber and two mobile lines with unlimited data for **€69 per month**, plus a **€49 setup fee**. There’s no commitment at list price. Shall I set it up for you?
CLIENTE: The plan fits my needs, but I’m not paying a €49 setup fee—nobody charges that anymore. Can you waive it?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes, I can waive the setup fee. The plan remains **€69 per month**, with no setup charge and no commitment. Shall I set it up for you?
CLIENTE: That works for me. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set: Fiber 1G + 2 Unlimited at €69 per month, with the setup fee waived. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you, goodbye.
