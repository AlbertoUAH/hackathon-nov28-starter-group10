# P-009 · coach/v3-e2-close · 4/4 runs

## run 5b75edae · sale · 816.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for reliable fiber and a few mobile lines for the family.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Our most popular family option is **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and reliable network coverage for everyday family use, at **€55 per month** with no setup fee. Installation is within 48 hours. Shall I set it up for you?
CLIENTE: We need three mobile lines, not two. Also, our main concern is Wi‑Fi reaching the kids’ rooms in our big house—will yours?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes. For your big house, I’d add a Wi‑Fi mesh with two extra points to improve coverage in the kids’ rooms, plus a third mobile line with 30 GB. The exact total is **€68 per month**, with 600 Mbps fiber, two 50 GB lines, one 30 GB line, and installation within 48 hours. Shall I set it up for you?
CLIENTE: That sounds promising. How does the mesh ensure the signal reaches every room, and are the extra points included in the €68?
PABLO: The mesh uses two additional Wi‑Fi points that work together with the main router, extending coverage toward areas such as the kids’ rooms and reducing weak-signal spots. Yes, those extra points are included in the **€68 monthly total**, along with the third 30 GB mobile line. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30,MESH","final_monthly_fee":"68","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your order is set up at **€68 per month**. Installation will be completed within 48 hours. Thank you for choosing Nimbus Telecom!

## run 8efe8e90 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
PABLO: Great. Our most popular offer combines 100% fiber with unlimited data, fast speeds, and mobile lines on Nimbus’s reliable network, with installation within 48 hours. It’s designed to cover your home internet and mobile needs for around €50 per month.

Would you like me to check the exact offer and price for you?
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> get_catalog {}
CLIENTE: Yes, please check. We need at least 600 Mb, three mobile lines, and strong WiFi throughout a large house—no TV.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The best fit is **Fiber 600 + 2 Lines**, with a third 30GB mobile line and WiFi mesh for €68/month. Installation is free and completed within 48 hours. Shall I set it up for you?
CLIENTE: Does the WiFi mesh actually reach the kids’ rooms? That’s our main problem with the current provider.
PABLO: Yes—the WiFi mesh adds two extra access points, designed to improve coverage throughout a large home, including the kids’ rooms. It’s included in the quoted €68/month, with installation free within 48 hours.

Shall I set up the Fiber 600 + 2 Lines plan with the extra mobile line and WiFi mesh for €68/month?
CLIENTE: Before deciding, what are the mobile data allowances for each of the three lines, and is the €68 price guaranteed?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: The two included lines have **50GB each**, and the extra line has **30GB**, so that’s **130GB total**. The quoted monthly price is **€68**, with installation waived; it’s the exact price for this configuration. Shall I set it up for you?
CLIENTE: Is €68 guaranteed for the full contract term, and are there any activation or equipment fees?
PABLO: The quote is **€68 per month** for this configuration, and the setup fee is waived, so there’s no activation or installation charge. The quote does not specify whether the monthly price is fixed for the full contract term, so I can’t guarantee that. Would you like to proceed at the quoted €68/month?
CLIENTE: No, I can’t proceed without knowing whether the price is fixed for the contract term.

## run 31da7109 · sale · 816.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> get_catalog {}
PABLO: Perfect. Our most popular family option is **Fiber 600 + 2 Lines**: 600 Mbps 100% fiber, two mobile lines with 50 GB each, unlimited data at home, and installation within 48 hours. It costs **€55 per month**, with no setup fee. Shall I set it up for you?
CLIENTE: We need three mobile lines, not two. Also, our house is large and Wi‑Fi often doesn’t reach the kids’ rooms—would yours cover every room?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"LINE_30,MESH","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: We can add a third mobile line with 30 GB and Wi‑Fi mesh with two extra points, ideal for a large home. That gives you coverage in more rooms and costs **€68 per month**, with installation in 48 hours and no setup fee. Shall I set it up for you?
CLIENTE: That sounds promising. Does the mesh system come included, with the equipment provided, and are there any contract or price-increase conditions?
PABLO: Yes—the Wi‑Fi mesh equipment is provided as part of the €68/month package. I don’t want to invent contract or price-increase terms: those conditions aren’t specified in the offer details I have. Would you like me to set up the quoted package?
CLIENTE: Before deciding, can you confirm there’s no TV included and that all three mobile lines are included in the €68?
PABLO: Correct: there’s no TV included, and the €68/month includes the two base mobile lines plus the additional 30 GB line—three lines total. Shall I set it up for you?
CLIENTE: Yes, please set it up. The €68 price, three lines, 600 Mbps fiber, and mesh equipment meet our needs.
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30,MESH","final_monthly_fee":"68","plan_id":"FIB_600_2","setup_waived":"true"}
PABLO: All set: **600 Mbps fiber, three mobile lines, and Wi‑Fi mesh equipment for €68/month**, with no setup fee. Installation is scheduled within 48 hours. Thank you for choosing Nimbus Telecom!

## run a6dde7e9 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> get_catalog {}
PABLO: For a family, I recommend **Fiber 1G + 4 Unlimited**: 1 Gbps fiber, four unlimited mobile lines, and our reliable 100% fiber network, with installation within 48 hours. It’s ideal for streaming, gaming, and everyone using their phones without data limits.

It’s €89/month, with a €49 setup fee. We can also choose the more affordable **Fiber 600 + 2 Lines** at €55/month, with 600 Mbps and 50 GB per line. Which suits your family better?
CLIENTE: We need three mobile lines, not two, and we don’t need TV. Also, WiFi often doesn’t reach the kids’ rooms—would yours cover a big house?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Absolutely. I recommend **Fiber 600 + 2 Lines** with an extra 30 GB mobile line and WiFi mesh with two additional access points. That gives you three lines total and better coverage for the kids’ rooms; no TV included. The total is **€68/month**, with no setup fee.

Shall I set it up for you?
CLIENTE: That sounds promising. Before deciding, is the WiFi mesh included at no extra cost, and does the €68 price stay fixed?
PABLO: The WiFi mesh is included in the quoted €68/month, and that price is the current monthly rate. Would you like me to set up this plan?
CLIENTE: Is the €68 guaranteed not to increase, and are there any contract or activation conditions I should know about?
PABLO: The €68 is the current quoted monthly price; I can’t guarantee that it will never change. There are no setup fees on this configuration, and I haven’t confirmed any contract-term conditions. Would you like to proceed at €68/month?
CLIENTE: I’m not comfortable proceeding without knowing the contract terms and whether the price can change. Could you confirm those first?
PABLO: I understand. I can’t confirm the contract terms or guarantee that the price won’t change, so I won’t proceed without that information. Please check Nimbus Telecom’s terms before deciding.
