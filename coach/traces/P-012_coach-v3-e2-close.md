# P-012 · coach/v3-e2-close · 4/4 runs

## run da493b72 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber for Twitch streaming, plus two mobile lines with unlimited data. No TV needed.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Perfect: our **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber, two unlimited mobile lines, and a high-quality network ideal for streaming, remote work, and gaming. It’s **€69 per month**, with a **€49 installation fee**. Shall I set it up for you?
CLIENTE: The plan sounds right, but the €49 installation fee is a lot for us as students. Is there any way to reduce or waive it?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the installation fee for you, so there’s **no upfront setup cost**. The **Fiber 1G + 2 Unlimited** plan is **€69 per month**, with 1 Gb fiber and two unlimited mobile lines. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and €69 per month works for us. Please go ahead and set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Great, your **Fiber 1G + 2 Unlimited** plan is set up at **€69 per month**, with installation waived. Thank you for choosing Nimbus Telecom!

## run 56450db1 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber plus two mobile lines with unlimited data. No TV, please.
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Perfect: the **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber, two mobile lines with unlimited data, and our high-quality network for **€69/month**, plus a one-time €49 setup fee. No TV included. Shall I set it up for you?
CLIENTE: That covers what we need, but the €49 installation fee is a lot for us as students. Is there any way to reduce or waive it?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the installation fee for you. The **Fiber 1G + 2 Unlimited** plan is **€69/month**, with installation included at no extra cost. Shall I set it up for you?
CLIENTE: Yes, that works for us. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set—the **Fiber 1G + 2 Unlimited** plan is activated at **€69/month**, with installation waived. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!

## run 9ee5d88d · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber plus two mobile lines with unlimited data. We don’t need TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber and two mobile lines with unlimited data for **€69 per month**, with installation in 48 hours and no setup fee. Shall I set it up for you?
CLIENTE: That sounds good, but is there any installation charge? €69 is within what we’re looking for.
PABLO: No, the installation fee is waived, so there’s no upfront installation charge. The plan is **Fiber 1G + 2 Unlimited for €69 per month**. Shall I set it up for you?
CLIENTE: Yes, if there’s genuinely no installation fee, that covers everything we need. Please go ahead.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set—your **Fiber 1G + 2 Unlimited** plan is confirmed at **€69 per month**, with no installation fee. Thank you for choosing Nimbus Telecom!

## run 9d277c7d · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber plus two mobile lines with unlimited data. No TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Perfect: the **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber and two mobile lines with unlimited data for **€69/month**, plus a **€49 installation fee**. Installation is completed within 48 hours. Shall I set it up for you?
CLIENTE: The monthly price works, but €49 for installation is a lot for students. Is there any way to waive or reduce that fee?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the installation fee for you. The **Fiber 1G + 2 Unlimited** plan is **€69/month with €0 installation**, including 1 Gb fiber and two unlimited mobile lines. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and fits our budget. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Great, your order is set up: 1 Gb fiber with two unlimited mobile lines for €69/month, with installation waived. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, that sounds good. Goodbye!
