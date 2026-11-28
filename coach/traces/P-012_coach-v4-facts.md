# P-012 · coach/v4-facts · 3/3 runs

## run d641d62d · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and we stream on Twitch, so we need at least 1 Gb fiber and two mobile lines with unlimited data. No TV.
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: Fiber 1G + 2 Unlimited gives you 1 Gb fiber, two unlimited mobile lines, and no TV for €69/month, with the €49 setup fee waived. There’s no commitment at the standard price. Shall I set it up for you?
CLIENTE: That sounds good, but can you confirm the upload speed? It’s important for our Twitch streams.
PABLO: I can confirm it includes 1 Gb fiber, but I can’t confirm the upload speed from the information available. Would you like me to set up this plan at €69/month with the setup fee waived?
CLIENTE: Without knowing the upload speed, we can’t commit yet. Could you check whether it’s symmetrical or at least has strong upload?
PABLO: I understand—it’s important for Twitch. I can’t confirm whether the connection is symmetrical or verify the upload speed, so I don’t want to guess. Since you can’t commit without that information, I won’t set up the order. Thank you for your time.
CLIENTE: Thanks for being honest. We’ll check back once you can confirm the upload speed.

## run d8f85dfa · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber for Twitch streaming, plus two mobile lines with unlimited data. No TV needed.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber and two unlimited mobile lines for **€69/month**, with the €49 setup fee waived. There’s no commitment at the list price. Shall I set it up for you?
CLIENTE: That sounds like it covers what we need. Just to confirm, is the €69 the final monthly price, with no TV or extra charges?
PABLO: Yes. €69/month is the final price for Fiber 1G + 2 Unlimited, with no TV and no other fees; the €49 setup fee is waived. Shall I set it up for you?
CLIENTE: Yes, that works for us. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Great, it’s set up: Fiber 1G + 2 Unlimited for €69/month, with installation in 48 hours in covered areas and no setup fee. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!

## run 139a0b52 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and need at least 1 Gb fiber for Twitch streaming, plus two mobile lines with unlimited data. No TV needed.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Perfect: **Fiber 1G + 2 Unlimited** gives you 1 Gb fiber and two mobile lines with unlimited data, ideal for streaming and remote use. It’s **€69/month**, with the €49 setup fee waived and no commitment. Shall I set it up for you?
CLIENTE: That sounds good, but does the €69 include everything monthly, and are there any extra charges for the two lines?
PABLO: Yes. The €69/month includes the 1 Gb fiber and both unlimited mobile lines; there are no extra charges for those lines. The €49 setup fee is waived, and there are no other fees. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and fits our budget. Please go ahead and set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Great, your **Fiber 1G + 2 Unlimited** plan is set up at **€69/month**, with the setup fee waived. Installation takes 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, that works for us.
