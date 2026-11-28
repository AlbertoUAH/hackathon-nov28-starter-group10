# P-020 · coach/v3-e2-close · 4/4 runs

## run 0a9c7f6c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re mainly looking for fiber and two mobile lines—no TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Great choice: **Fiber 600 + 2 Lines** gives you 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and installation within 48 hours. It’s **€55 per month**, with no setup fee. Shall I set it up for you?
CLIENTE: It sounds good, but it’s a little above what we pay now. What else should I know?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer the same **Fiber 600 + 2 Lines** plan for **€49.50 per month**: 600 Mbps fiber, two lines with 50 GB each, no TV, no setup fee, and installation within 48 hours. Shall I set it up for you?
CLIENTE: That covers what we need. Is the €49.50 price guaranteed, or does it increase later?
PABLO: The €49.50 is the quoted monthly price for this offer. I can’t confirm whether it may change later under the contract terms. Would you like me to set up the plan at €49.50 per month?
CLIENTE: No, not yet—we’d need to know the contract terms and any possible price changes first.

## run 11de60fd · sale · 594.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and installation within 48 hours. It’s **€55 per month**, with no setup fee. Shall I set it up for you?
CLIENTE: It sounds good, but what else should I know?
PABLO: Of course. The plan includes 600 Mbps 100% fiber, two mobile lines with 50 GB each, and no setup fee. Installation is completed within 48 hours, and there’s no TV pack included. The monthly price is €55. Shall I set it up for you?
CLIENTE: We currently pay €52, so €55 is a little above what we’d want. Is there any flexibility?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes, I can offer a 10% discount, bringing **Fiber 600 + 2 Lines** to **€49.50 per month**, with no setup fee. Shall I set it up for you?
CLIENTE: Yes, that works for us. Please set it up.
  -> create_order {"discount_pct":"10","extra_ids":"","final_monthly_fee":"49.50","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Great, your **Fiber 600 + 2 Lines** plan is set up at **€49.50 per month**, with installation within 48 hours and no setup fee. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you, goodbye.

## run 49bb656d · sale · 594.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> get_catalog {}
PABLO: Perfect. Our most popular option for you is **Fiber 600 + 2 Lines**: 600 Mbps 100% fiber, two mobile lines with 50 GB each, unlimited data usage, and installation within 48 hours. It costs **€55 per month**, with no TV included and no setup fee.

Shall I set it up for you?
CLIENTE: Sounds good… what else should I know?
PABLO: Of course. The plan includes 600 Mbps fiber, two mobile lines with 50 GB each, and installation within 48 hours. There’s no TV package and no setup fee. The monthly price is **€55**.

Shall I set it up for you?
CLIENTE: That sounds good, but €55 is a little above what we’d want to pay.
  -> price_quote {"discount_pct":"10","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"true"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer you the **Fiber 600 + 2 Lines plan for €49.50 per month**, with installation in 48 hours and no setup fee. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and the price works. Let's set it up.
  -> create_order {"discount_pct":"10","extra_ids":"","final_monthly_fee":"49.50","plan_id":"FIB_600_2","setup_waived":"true"}
PABLO: Perfect, your Fiber 600 + 2 Lines plan is set up at €49.50 per month, with no setup fee. Thank you for choosing Nimbus Telecom!
CLIENTE: Great, thank you. Goodbye!

## run 2fc6081f · sale · 594.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but we don’t need TV.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. Our **Fiber 600 + 2 Lines** plan gives you 600 Mbps fiber, two mobile lines with 50 GB each, and unlimited data usage for €55/month, with no TV included and no setup fee. Shall I set it up for you?
CLIENTE: Sounds good… what else should I know?
PABLO: It includes installation within 48 hours, 600 Mbps fiber, and two mobile lines with 50 GB each. There’s no setup fee, and TV isn’t included. The monthly price is €55. Shall I set it up for you?
CLIENTE: That sounds suitable, but €55 is a little above what we’d want to pay. Is there any flexibility on the monthly price?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 49.5, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer a 10% discount, bringing **Fiber 600 + 2 Lines** to **€49.50/month**, with no setup fee. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and the price works. Please set it up.
  -> create_order {"discount_pct":"10","extra_ids":"","final_monthly_fee":"49.5","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: All set—your Fiber 600 + 2 Lines plan is confirmed at €49.50/month, with installation within 48 hours and no setup fee. Thank you for choosing Nimbus Telecom!
