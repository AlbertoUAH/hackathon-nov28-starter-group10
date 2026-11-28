# P-011 · coach/v4-facts · 3/3 runs

## run cac3a60e · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
PABLO: Good afternoon, you’re speaking with Pablo, a sales advisor at Nimbus Telecom. We offer 100% fiber with installation in 48 hours, and I’m calling about the fiber and mobile offers you requested.
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, but I don’t need television. What plans do you have?
  -> get_catalog {}
PABLO: For fiber and one mobile line, our most popular option is **Fiber 600 + 1 Line**: 600 Mbps, one mobile line with 30 GB, unlimited data at home, and our reliable 100% fiber network, for **€42 per month**. There’s no TV included, no setup fee, and no commitment at the standard price. Shall I set it up for you?
CLIENTE: That’s more than I’m paying now. Do you have a cheaper option with at least 300 Mbps?
  -> price_quote {"plan_id":"FIB_300","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: Yes. **Fiber 300** costs **€29 per month**, with 300 Mbps and no setup fee or commitment. It’s fiber-only, so your mobile line would remain separate. Would you like me to set up this plan?
CLIENTE: I need the mobile line included as well. What would the total monthly price be?
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"15","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The cheapest plan that includes fiber and one mobile line is **Fiber 600 + 1 Line**: 600 Mbps and 30 GB mobile data for **€35.70 per month** with a 15% discount. The discount requires a 12-month commitment; from month 13, it returns to €42. Shall I set it up for you?
CLIENTE: €35.70 fits my budget, but I’m concerned about the price rising after 12 months. My current company gives me the same for €36.
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I understand. After 12 months, the price returns to the standard **€42 per month**, so your current €36 offer is cheaper long-term. Our plan gives you 600 Mbps and 30 GB mobile data, but I don’t want to mislead you. Would you still like to take the discounted offer with its 12-month commitment?
CLIENTE: No, thank you. I’ll stay with my current provider.
PABLO: Understood. Thank you for your time, and have a great day.
CLIENTE: You too, goodbye.

## run 90c0fb0c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, but I don’t need television. What offers do you have?
  -> get_catalog {}
PABLO: You’re speaking with Pablo, a Nimbus Telecom sales advisor. For fiber and one mobile line, our best fit is **Fiber 600 + 1 Line**: 600 Mbps, 30 GB mobile data, and no commitment, for **€42/month**. Installation takes 48 hours in covered areas, and there’s no TV included. Shall I set it up for you?
CLIENTE: €42 is more than I’m paying now. My current company gives me the same for €36, so I’d need a better price.
  -> price_quote {"discount_pct":"15","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"true"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer the **Fiber 600 + 1 Line** plan for **€35.70/month**, including 600 Mbps and 30 GB mobile data. This price requires a 12-month commitment; from month 13, it returns to €42/month. Shall I set it up for you?
CLIENTE: No, I don’t want a 12-month commitment, especially if it goes up to €42 afterward. Do you have a no-commitment option at a similar price?
PABLO: The no-commitment price for Fiber 600 + 1 Line is €42/month; I don’t have a similar lower no-commitment offer. I understand—would you like to proceed at €42, or would you prefer not to continue?
CLIENTE: I’d prefer not to continue, thank you.

## run 75090c7c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, but I don’t need television.
  -> get_catalog {}
PABLO: Good afternoon, I’m Pablo, a sales advisor at Nimbus Telecom. For fiber and one mobile line without television, our popular option is **Fiber 600 + 1 Line**: 600 Mbps, one mobile line with 30 GB, unlimited data at home, and our 100% fiber network. It costs **€42 per month**, with no commitment or additional fees, and installation takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: €42 is more than I’m paying now. My current company gives me essentially the same for €36, so I’d need a better price to consider switching.
  -> price_quote {"discount_pct":"15","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"true"}
  <- quote {"discount_pct": 15, "final_monthly_fee": 35.7, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer the **Fiber 600 + 1 Line** plan for **€35.70 per month**—600 Mbps, 30 GB mobile data, and no setup fee. This discount requires a 12-month commitment; from month 13, it returns to €42. Shall I set it up for you?
CLIENTE: No, thank you. I’m not interested in a 12-month commitment, especially since the price rises afterward.
