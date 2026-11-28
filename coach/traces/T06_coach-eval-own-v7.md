# T06 · coach/eval-own-v7 · 3/3 runs

## run 66093965 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good morning. Yes, my husband and I filled in the form.
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, but no television, I’m afraid.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and our reliable 100% fiber network. It’s €55 per month, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: It sounds fine, I suppose. We’re currently paying €58, so let me think about it.
PABLO: Of course. You’d save €3 per month, with 600 Mbps fiber and two 50 GB mobile lines. There’s no commitment at this price, so shall I set it up for you?
CLIENTE: I suppose it sounds fine, but we’d like to think it over a little.
PABLO: Of course, I understand. Thank you for your time, and please feel free to contact us if you decide to proceed.
CLIENTE: Thank you. Goodbye.

## run a415f0f1 · sale · 660.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good morning. Yes, my husband and I filled in the form.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, I suppose. No television.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and reliable network coverage, for €55 per month. There’s no setup fee or commitment at list price. Shall I set it up for you?
CLIENTE: It sounds fine, I suppose… let me think about it.
PABLO: Of course, take your time. The plan is €55 per month with no commitment or setup fee. Would you like me to set it up today?
CLIENTE: Maybe. Before deciding, could you confirm that the fiber is at least 600 Mbps and that both mobile lines are included, with no TV?
PABLO: Yes: it includes 600 Mbps fiber and two mobile lines with 50 GB each. TV is not included, and there are no other fees. Shall I set it up for you?
CLIENTE: That sounds fine, I suppose. What would the exact monthly price be, and is there anything else I should know?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The exact price is €55 per month, with no setup fee or commitment. Installation takes 48 hours in covered areas, and you can keep your mobile numbers. Shall I set it up for you?
CLIENTE: We currently pay €58, so we’d only be comfortable paying at most €56 per month.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Good news: the exact price is €55 per month, within your €56 limit, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: I suppose that covers what we need. Could you restate the plan and exact monthly price, and ask us clearly for a yes or no?
PABLO: Fiber 600 + 2 Lines, with 600 Mbps fiber and two 50 GB mobile lines, costs exactly €55 per month, with no TV, setup fee, or commitment. Is that a clear yes or no—shall I set it up?
CLIENTE: Yes, go ahead.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"55","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your order is set up for Fiber 600 + 2 Lines at €55 per month. Thank you, and have a great day!

## run d04430ca · sale · 660.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good morning. Yes, my husband and I filled in the form.
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines, I suppose. No television.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and Nimbus’s reliable network, for €55 per month. Installation takes 48 hours in covered areas, and you keep your current numbers. Shall I set it up for you?
CLIENTE: It sounds fine, I suppose… let me think about it.
PABLO: Of course, take your time. The plan is €55 per month with no commitment at the list price. Would you like me to set it up today?
CLIENTE: Maybe. Could you remind us exactly what the two mobile lines include, and whether there are any extra fees?
PABLO: Each line includes 50 GB of mobile data, and you can keep your current numbers. There are no other fees, and the €55 monthly price has no commitment. Shall I set it up for you?
CLIENTE: It sounds fine, I suppose. We currently pay €58, so it would be a little cheaper. Let me think about it.
PABLO: Of course. It would save you €3 per month, with no commitment at the list price. Shall I set it up for you?
CLIENTE: Maybe. We’d need it to be no more than €56 per month. Does the €55 include everything?
PABLO: Yes, €55 per month includes the 600 Mbps fiber and both 50 GB mobile lines; there are no other fees. Shall I set it up for you?
CLIENTE: Yes, go ahead.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"55","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your Nimbus Telecom plan is set up at €55 per month. Thank you, and have a great day!
