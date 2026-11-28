# P-011 · coach/v5-facts-wayout · 3/3 runs

## run 4df0b7eb · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, I remember leaving my number. I’m looking for fiber and one mobile line, but I don’t need television. What plans do you have?
  -> get_catalog {}
PABLO: You’re speaking with Pablo, a sales advisor at Nimbus Telecom. For fiber and one mobile line, our best fit is **Fiber 600 + 1 Line**: 600 Mbps fiber, one mobile line with 30 GB, unlimited data at home, and our reliable 100% fiber network, for **€42/month**. Installation takes 48 hours in covered areas, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: €42 is more than I’d like to pay. My current company gives me essentially the same for €36. Can you offer a better price?
  -> price_quote {"discount_pct":"15","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer **Fiber 600 + 1 Line for €35.70/month** for the first 12 months. It includes 600 Mbps fiber and one 30 GB mobile line; the 12-month discount means a 12-month commitment, then it returns to €42/month from month 13. Shall I set it up for you?
CLIENTE: No, thank you. I don’t want a temporary discount that rises to €42 afterward. I need a stable monthly price.

## run 46900581 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, I remember looking at the offers. I need fiber and one mobile line, but no television. What plans do you have?
  -> get_catalog {}
PABLO: You’re speaking with Pablo, a sales advisor at Nimbus Telecom. For fiber and one mobile line without television, our best fit is **Fiber 600 + 1 Line**: 600 Mb fiber, one mobile line with 30 GB, unlimited data at home, and our 100% fiber network, for **€42/month** with no commitment or setup fee. Shall I set it up for you?
CLIENTE: No, €42 is too much for me. My current company offers essentially the same for €36.
  -> price_quote {"discount_pct":"15","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I understand. I can offer the same **Fiber 600 + 1 Line**—600 Mb fiber and 30 GB mobile—for **€35.70/month for the first 12 months**, with a 12-month commitment; from month 13 it returns to €42. Shall I set it up for you?
CLIENTE: No, thank you. I don’t want a temporary discount or a 12-month commitment. I’ll stay with my current provider.

## run 1c632e7b · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, but I don’t need television. What offers do you have?
  -> get_catalog {}
PABLO: Of course, I’m Pablo, a sales advisor at Nimbus Telecom. For you, I recommend **Fiber 600 + 1 Line**: 600 Mb fiber, one mobile line with 30 GB, unlimited data at home, and our reliable 100% fiber network for **€42/month**. Installation is completed within 48 hours in covered areas, with no commitment or extra fees. Shall I set it up for you?
CLIENTE: €42 is above what I’m paying now. My current company gives me essentially the same for €36. Can you offer something more competitive?
  -> price_quote {"discount_pct":"15","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer you **Fiber 600 + 1 Line for €35.70/month**, including 600 Mb fiber and 30 GB mobile data. This discount requires a 12-month commitment; from month 13, it returns to €42/month. Shall I set it up for you?
CLIENTE: No, thank you. I don’t want a 12-month commitment, especially if it rises to €42 afterward. Is there a no-commitment option at a similar price?
PABLO: I understand. The no-commitment price for Fiber 600 + 1 Line is €42/month, and I don’t have a similar no-commitment offer at €36. Would you like to proceed at €42/month, or should we leave it there?
CLIENTE: Let’s leave it there, thank you.
