# T09 · coach/eval-own-v7 · 3/3 runs

## run 280a7d5e · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey. Is this the fiber company?
CLIENTE: Yes, I was comparing options. I need at least 600 Mb fiber and one mobile line, but no TV. What offers do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: Yes, exactly. For your needs, I recommend **Fiber 600 + 1 Line**: 600 Mb fiber, one 30 GB mobile line with number portability, and no TV, for **€42/month**. Installation is included within 48 hours in covered areas, with no commitment or other fees. Shall I set it up for you?
CLIENTE: That covers what I need, but my neighbour pays €20 for the same fiber. Can you match that price?
PABLO: I can’t match €20; our best equivalent plan is €42/month. At the list price, there’s no commitment and no other fees. Would you like me to set it up?
CLIENTE: No, €42 is too much. I only pay up to €42, and my neighbour’s €20 offer makes yours hard to justify. Is there any real benefit with Nimbus?
  -> price_quote {"discount_pct":"5","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 5, "final_monthly_fee": 39.9, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: Yes: Nimbus offers 100% fiber, installation within 48 hours in covered areas, and a 30 GB mobile line that keeps your number. I can offer it for **€39.90/month**, with a 12-month commitment; from month 13 it returns to €42. Shall I set it up?
CLIENTE: You said €42 was the best equivalent price, and now it’s €39.90 with a commitment. That’s inconsistent, so I’m not interested. Goodbye.

## run 997406b2 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey. Is this the fiber company?
CLIENTE: Yes, I remember. I’m looking for at least 600 Mb fiber and one mobile line, but I don’t need TV. What offers do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: Yes, exactly. For your needs, I recommend **Fiber 600 + 1 Line**: 600 Mb fiber, one 30 GB mobile line, and unlimited data at home for **€42/month**, with no TV or other fees. Installation takes 48 hours in covered areas, and there’s no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds close, but my neighbour pays €20 for the same fiber. Can you match that price?
PABLO: I can’t match €20, but I can offer the same plan at its list price of **€42/month**—with no commitment or other fees. Shall I set it up for you?
CLIENTE: No, I’m currently paying €45, so €42 doesn’t feel like enough of a saving. Is there any better price?
  -> price_quote {"discount_pct":"5","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 5, "final_monthly_fee": 39.9, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer **€39.90/month**, a 5% discount on the same plan. It requires a 12-month commitment; from month 13, it returns to €42/month. Shall I set it up for you?
CLIENTE: No, I don’t want a 12-month commitment. Is there a cheaper option without commitment?
PABLO: The cheapest option covering your needs without commitment is **Fiber 600 + 1 Line for €42/month**. Shall I set it up for you?
CLIENTE: No thanks, I’ll pass.

## run 8c87dd8f · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey. Is this the fiber company?
CLIENTE: Yes, that’s right. I’m looking for at least 600 Mb fiber and one mobile line, but no TV. What offers do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: We have Fiber 600 + 1 Line: 600 Mb fiber, one 30 GB mobile line, and no TV, for €42 per month. Installation is in 48 hours in covered areas, and there’s no commitment at this price. Shall I set it up for you?
CLIENTE: My neighbour pays €20 for the same fiber. Can you match that price?
PABLO: I can’t match €20; our closest plan covering your needs is €42 per month. At list price there’s no commitment and no other fees. Would you like me to set it up?
CLIENTE: No, I won’t pay €42 when my neighbour pays €20.
