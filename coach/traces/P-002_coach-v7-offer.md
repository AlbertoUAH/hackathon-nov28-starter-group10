# P-002 · coach/v7-offer · 4/4 runs

## run 0a9b0ff9 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yes, hi. I left my number on your website last week, I think.
CLIENTE: Yes, that’s right. We’re a family of four, and we’re mainly looking for fast fiber, four mobile lines, and a TV package.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_1G_4","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 99, "list_fee": 99, "plan_id": "FIB_1G_4", "setup_fee_due": 49}
PABLO: Perfect. For your family, I recommend Fiber 1G + 4 Unlimited: 1 Gb fiber, four unlimited mobile lines that keep your numbers, plus TV with sports and movies, for €99 per month. Installation takes 48 hours in covered areas, and there’s a €49 setup fee. Shall I set it up for you?
CLIENTE: What about the football? We already have a TV package now, so I’d need to know whether your sports coverage includes the football we watch.
PABLO: The TV pack includes sports and movies, but I don’t have the specific football competitions available. If you tell me which competition you watch, I can clarify what I know.
CLIENTE: We mainly watch the big football leagues and European matches. Does the package include those?
PABLO: I can confirm the pack includes sports and movies, but I don’t have details on specific leagues or European competitions. You may want to verify that before switching. The quoted plan remains €99 per month with the TV pack and a €49 setup fee, with no commitment at list price. Shall I set it up for you?
CLIENTE: I can’t decide without knowing whether it includes the leagues and European matches we watch. Could you check that first?
PABLO: I’m sorry, but I don’t have the specific football coverage details available, so I can’t confirm those leagues or European matches. It’s best to verify with Nimbus before switching.
CLIENTE: In that case, I’ll pass for now. Thanks.
PABLO: Thank you for your time. Have a great day!
CLIENTE: You too, goodbye.

## run b3997e01 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yes, hi. I left my number on your website last week, I think.
CLIENTE: Yes, that’s right. We’re a family of four, and we’re mainly looking for fast fiber, four mobile lines, and a TV package.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_1G_4","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 99, "list_fee": 99, "plan_id": "FIB_1G_4", "setup_fee_due": 49}
PABLO: Perfect. I recommend Fiber 1G + 4 Unlimited: 1 Gb fiber, four unlimited mobile lines that keep your numbers, plus TV with sports and movies, for €99/month. Installation takes 48 hours in covered areas, with a €49 setup fee. Shall I set it up for you?
CLIENTE: Before deciding, what exactly is included in the sports package—especially football? We currently have a TV package and don’t want to lose the football coverage.
PABLO: The TV pack includes sports and movies, but I don’t have the specific football competitions or channels confirmed. I can’t guarantee it matches your current coverage.
CLIENTE: In that case, I can’t switch yet. We need reliable football coverage comparable to what we have now. Could you check which competitions and channels are included?

## run 3540d838 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yes, hi. I left my number on your website last week, I think.
CLIENTE: Yes, that’s right. We’re a family of four, and we’re looking for fast fiber, four mobile lines, and a TV package. What do you offer?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_1G_4","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 99, "list_fee": 99, "plan_id": "FIB_1G_4", "setup_fee_due": 49}
PABLO: For your family, I recommend **Fiber 1G + 4 Unlimited**: 1 Gbps fiber, four unlimited mobile lines that keep your numbers, plus TV with sports and movies. Installation takes 48 hours in covered areas, and the total is **€99/month**, with a €49 setup fee. Shall I set it up for you?
CLIENTE: What about the football? We already have a TV package, so I’d need to know which football competitions are included.
PABLO: The TV pack includes sports and movies, but I don’t have the specific football competitions confirmed. Since you already have TV, we can remove that pack: the plan would be **€89/month**, plus the €49 setup fee. Shall I set it up for you?
CLIENTE: No, I need the TV package if it’s going to cover the football. Could you confirm exactly which competitions are included?
PABLO: I can confirm the TV pack includes sports and movies, but I don’t have a confirmed list of specific football competitions. Without that detail, I wouldn’t want to promise it covers the football you need.
CLIENTE: In that case, I can’t decide yet. Could you check the exact football coverage and then call me back?

## run d4dc92a4 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yes, hi. I left my number on your website last week, I think.
CLIENTE: Yes, that’s right. We’re a family of four and need fast fiber, four mobile lines, and a TV package. What do you offer?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"TV_PACK","plan_id":"FIB_1G_4","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 99, "list_fee": 99, "plan_id": "FIB_1G_4", "setup_fee_due": 49}
PABLO: For your family, I recommend **Fiber 1G + 4 Unlimited**: 1 Gb fiber, four unlimited mobile lines that keep your numbers, plus TV with sports and movies. Installation is available within 48 hours in covered areas, and the total is **€99/month**, with a €49 setup fee. Shall I set it up for you?
CLIENTE: What exactly is included in the sports package—does it cover the football we watch? And are there any contract or price-increase conditions?
PABLO: The TV pack includes sports and movies, but I don’t have a detailed channel list to confirm specific football competitions. At the list price of €99/month, there is no commitment; a 12-month commitment applies only if a discount is used.
CLIENTE: I’d need to know whether it includes the football competitions we watch before deciding. Also, is €99 guaranteed, or can it increase later?
PABLO: I don’t have the detailed football channel list, so I can’t confirm those competitions. The €99/month is the current list price; there’s no commitment at that price, and I can’t promise it won’t change later.
CLIENTE: Without confirmation that our football is included, I can’t switch. Thanks anyway.
PABLO: Of course—thank you for your time. Goodbye.
CLIENTE: Goodbye.
