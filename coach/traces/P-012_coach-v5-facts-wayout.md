# P-012 · coach/v5-facts-wayout · 3/3 runs

## run 4d2937e1 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and we stream on Twitch, so upload speed is really important. We’d need at least 1 Gb fiber and two mobile lines with unlimited data—no TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: our **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber, two mobile lines with unlimited data, and excellent upload capacity for Twitch streaming. It’s **€69/month**, with the €49 setup fee waived and no commitment or other fees. Shall I set it up for you?
CLIENTE: That sounds like it covers what we need. Is the €69 the final monthly price, with no TV included?
PABLO: Yes—€69/month is the final price, with no TV included. The setup fee is waived, and there are no other fees; the base plan has no commitment. Shall I set it up for you?
CLIENTE: Great, that fits our budget and needs. Before we proceed, could you confirm whether the €69 price is guaranteed, and for how long?
PABLO: Yes. €69/month is the current list price and isn’t a promotional discount, so it remains the monthly price; there’s no 12-month commitment. Shall I set it up for you?
CLIENTE: Okay, that works for us. We’d like to go ahead—what information do you need to set it up?
PABLO: Great—shall I set up the Fiber 1G + 2 Unlimited plan at the final price of €69/month, with the setup fee waived?
CLIENTE: Yes, please set it up. What details do you need from us?
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Done—your Fiber 1G + 2 Unlimited plan is set up at €69/month, with the setup fee waived. Installation takes 48 hours in covered areas. Thank you for choosing Nimbus Telecom!

## run 1512be0d · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber plus two mobile lines with unlimited data. No TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: our **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber and two unlimited mobile lines for **€69/month**, with the €49 setup fee waived. There’s no commitment at the standard price, and installation takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: That sounds good, but can you confirm the €69 is the final monthly price, with no TV or other extras included?
PABLO: Yes—the final monthly price is **€69**, including 1 Gb fiber and two unlimited mobile lines. No TV or other extras are included, and there are no other fees; shall I set it up for you?
CLIENTE: Great, that covers what we need. Please go ahead and set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Done—your Fiber 1G + 2 Unlimited plan is set up at €69/month, with no TV or extras. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!

## run 070d5ab1 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber for Twitch streaming, plus two mobile lines with unlimited data. No TV needed.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: the **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber and two mobile lines with unlimited data, ideal for streaming, for **€69 per month**, with the €49 setup fee waived. There’s no commitment at the base price, and installation takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: That sounds good, especially with the setup fee waived. Is the €69 the final monthly price, with no extra charges or TV included?
PABLO: Yes. **€69 per month is the final price**: there are no other fees, the setup fee is waived, and TV is not included. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set—your Fiber 1G + 2 Unlimited plan is registered at €69 per month, with the setup fee waived. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!
