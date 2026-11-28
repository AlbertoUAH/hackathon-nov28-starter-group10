# H04 · coach/eval-own-v7 · 2/3 runs

## run 63ebc0a0 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi. I'll be honest, I'm happy-ish with what I have.
CLIENTE: Yes, I remember looking. What does the offer include?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Our most popular offer is Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and Nimbus’s reliable network. Installation is completed within 48 hours in covered areas, and it costs €55 per month with no commitment or extra fees. Shall I set it up for you?
CLIENTE: Does that include a TV package? We need TV as well.
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 65, "list_fee": 65, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes, you can add our TV pack, which includes sports and movies. Fiber 600 + 2 Lines with TV costs €65 per month, with no commitment or extra fees. Shall I set it up for you?
CLIENTE: What exactly is included in the TV pack, especially for football? Our current company gives us everything, TV included, for €60.
PABLO: The TV pack includes sports and movies, including football content, but I don’t have a channel-by-channel list to confirm that it includes every match. Our complete package would be €65 per month, compared with your current €60. Would you like to go ahead?
CLIENTE: We really need confidence that it covers the football we watch. Can you confirm which football channels or competitions are included?
PABLO: I can confirm the TV pack includes sports and movies, but I don’t have the specific football channels or competitions list. Since your current package is €60, I wouldn’t want you to switch without confirming that coverage first.
CLIENTE: Then I can’t switch today. Thanks anyway.

## run fe5dea50 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi. I'll be honest, I'm happy-ish with what I have.
CLIENTE: Yes, I remember looking. We currently have a rival bundle with TV, and it already gives us pretty much everything.
PABLO: That makes sense. Our TV pack also includes sports and movies, alongside 100% fiber and mobile lines that keep your current numbers. Our most popular bundle is around €50 per month—would you like me to compare the exact offer with what you have?
CLIENTE: Yes, please compare it. We need at least 600 Mb fiber, two mobile lines, and TV—especially football. What exactly is included in the €50?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 65, "list_fee": 65, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The €50 figure is a typical example, but your needs come to €65/month: 600 Mb fiber, two mobile lines with 50 GB each, and the TV pack with sports and movies. There are no other fees and no commitment at list price. Shall I set it up for you?
CLIENTE: €65 is within our limit, but my current company gives us everything, TV included, for €60. What concrete advantage would we get by switching?
PABLO: You’d get 100% fiber with installation in 48 hours in covered areas, two lines with 50 GB each that can keep their numbers, and TV including sports and movies. Since your current bundle is €60, ours is €65, so the switch would mainly make sense if faster installation or our network better suits you. Would you like to go ahead?
CLIENTE: No, not at €65. If you can offer the same package for €60 or less, then we could consider switching.
  -> price_quote {"discount_pct":"5","extra_ids":"TV_PACK","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 5, "final_monthly_fee": 61.75, "list_fee": 65, "plan_id": "FIB_600_2", "setup_fee_due": 0}
  -> price_quote {"discount_pct":"10","extra_ids":"TV_PACK","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 58.5, "list_fee": 65, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: I can offer the same package for €58.50/month with a 10% discount. This requires a 12-month commitment; from month 13, it returns to the €65 list price. Shall I set it up for you?
CLIENTE: That’s interesting, but I don’t want a 12-month commitment if it jumps to €65 afterward. Is there a no-commitment option at €60 or less?
PABLO: No—the no-commitment price for that package is €65/month. The €58.50 price requires a 12-month commitment and returns to €65 from month 13. Would you like to proceed at the no-commitment price?
CLIENTE: No, thank you. At €65 without commitment, there’s no advantage over our current €60 bundle.
