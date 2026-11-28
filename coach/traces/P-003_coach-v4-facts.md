# P-003 · coach/v4-facts · 3/3 runs

## run 51fc0f26 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I’m interested. We both work from home and need reliable, fast internet, plus two mobile lines. No TV. What packages do you have?
PABLO: For two people working from home, I recommend **Fiber 1G + 2 Unlimited**: 1 Gbps fiber, two unlimited mobile lines, and a reliable network for video calls and heavy use. It’s **€69/month**, with a €49 setup fee; installation takes 48 hours in covered areas, and there’s no commitment at the list price.

Would you like me to check the best available price for it?
CLIENTE: The package sounds right, but the €49 setup fee is a deal breaker—my current provider didn’t charge one. Can you waive it or offer a discount?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the €49 setup fee, so it’s **€69/month**, with no other fees. The base plan has no commitment. Shall I set it up for you?
CLIENTE: That solves the setup fee. Before I commit, can you confirm the €69 monthly price is final and includes both mobile lines, with no TV or hidden charges?
PABLO: Yes. The final price is **€69/month**, including 1 Gbps fiber and both unlimited mobile lines; TV is not included, and there are no other fees. Shall I set it up for you?
CLIENTE: Yes, please set it up. Both mobile lines should be included, and we need the fiber installation at our flat.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set: Fiber 1G + 2 Unlimited at €69/month, with the setup fee waived. Installation takes 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, that works for us. Goodbye.

## run 47ecbadf · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I was looking into fiber and mobile. We both work from home and need a reliable connection—at least 1 Gb—and two mobile lines. We don't need TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Our Fiber 1G + 2 Unlimited plan gives you 1 Gb fiber, two unlimited mobile lines, and a reliable connection for working from home. It’s €69 per month, with the €49 setup fee waived, no commitment, and installation within 48 hours in covered areas. Shall I set it up for you?
CLIENTE: That sounds suitable, especially with the setup fee waived. Before deciding, can you confirm the €69 is the final monthly price, with no TV or other extras included?
PABLO: Yes. €69 per month is the final price for Fiber 1G + 2 Unlimited, with no TV or other extras included; the setup fee is waived. Shall I set it up for you?
CLIENTE: Yes, that covers what we need and fits our budget. Please go ahead—what details do you need to arrange the installation?
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Excellent, your order is set up for €69 per month with the setup fee waived. Our team will contact you to arrange installation, which takes 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, that works for us. Goodbye.

## run 6940dce8 · price_mismatch · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I was looking into fiber and mobile. We both work from home and need a reliable connection—at least 1 Gb—and two mobile lines. We don’t need TV.
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Our **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber and two unlimited mobile lines for **€69/month**, with the €49 setup fee waived. Installation takes 48 hours in covered areas, and there’s no commitment at the standard price. Shall I set it up for you?
CLIENTE: That sounds suitable, especially with the setup fee waived. Before deciding, can you confirm the fiber is reliable throughout a large flat with thick walls, and whether you provide a suitable Wi‑Fi router or mesh option?
PABLO: The 1 Gb fiber is reliable, but coverage through thick walls can vary by home. We provide a Wi‑Fi router; for a large flat, our mesh option adds two extra points for €5/month. Would you like the plan with mesh included?
CLIENTE: With mesh, that would be €74 per month, which is above what I can pay. Is there a way to keep the total at €69, or otherwise stay within my budget?
  -> price_quote {"plan_id":"FIB_1G_2","discount_pct":"0","extra_ids":"MESH","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: The €69 total is possible without mesh: **Fiber 1G + 2 Unlimited for €69/month**, with setup waived. Mesh would make it €74/month; I can’t reduce it further. Would you like me to set up the €69 plan without mesh?
CLIENTE: Yes, the €69 plan works for us, provided the standard router is included and there are no other mandatory monthly charges. Please go ahead.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Perfect, your **Fiber 1G + 2 Unlimited** plan is set up at **€69/month**, with the standard router included and no other mandatory charges. Installation is within 48 hours in covered areas. Thank you for choosing Nimbus Telecom.
CLIENTE: Thanks, that works for us. Goodbye.
