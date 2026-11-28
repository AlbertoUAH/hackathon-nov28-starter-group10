# P-009 · coach/v5-facts-wayout · 3/3 runs

## run 336143bb · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> get_catalog {}
PABLO: For a family, I recommend **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and our reliable 100% fiber network. It’s **€55 per month**, with no setup fee or commitment. Installation takes 48 hours in covered areas.

Would you like me to set it up for you?
CLIENTE: We need three mobile lines, not two. Also, my main concern is whether the WiFi will reach the kids’ rooms in our big house.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Then I’d add a third mobile line with 30 GB and WiFi mesh with two extra points, designed for big homes. The total is **€68 per month**, with 600 Mbps fiber, two 50 GB lines plus the extra 30 GB line, and no setup fee or commitment.

Shall I set it up for you?
CLIENTE: Will the mesh points actually cover the kids’ rooms, and is €68 the final monthly price with no TV included?
PABLO: The mesh includes two extra WiFi points and is designed for big homes, but I can’t guarantee coverage of specific rooms. Yes, **€68/month is the final price**, with no TV pack included; there are no other fees and no commitment.

Shall I set it up for you?
CLIENTE: That sounds suitable, but I’d need confidence the kids’ rooms will be covered. Can you confirm the mesh points can be placed near those rooms?
PABLO: The WiFi mesh includes two extra points for big homes, but I don’t have confirmed information about their exact placement or guaranteed coverage of specific rooms. The total remains **€68/month**, with no TV included and no other fees.

Would you like me to set it up for you?
CLIENTE: I’m not comfortable proceeding without knowing whether the kids’ rooms will be covered. Thanks anyway.

## run 6f2e2948 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
CLIENTE: Yes, that’s right. We’re looking for reliable fiber and mobile service for the family.
  -> get_catalog {}
PABLO: Perfect. For a family, I recommend **Fiber 600 + 2 Lines**: 600 Mbps reliable fiber, two mobile lines with 50 GB each, unlimited data at home, and free number portability. It’s **€55/month**, with no setup fee and no commitment at the standard price. Would you like me to set it up for you?
CLIENTE: We need three mobile lines, not two. Also, my main concern is Wi‑Fi coverage: the kids’ rooms are in a big house where Wi‑Fi currently doesn’t reach. Do you provide mesh or extra Wi‑Fi coverage?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes. We offer Wi‑Fi mesh with two extra points, ideal for a large home, for €5/month. For your third line, I’d add a 30 GB line for €8/month; portability is free. **Fiber 600 + 2 Lines with the extra 30 GB line and mesh costs €68/month**, with setup waived and no commitment. Shall I set it up for you?
CLIENTE: €68 sounds within range, but I work from home on Fridays, so I need confidence the mesh will cover every room. Is the €68 the final monthly price, with no TV or other required add-ons?
PABLO: Yes, €68/month is the final price for Fiber 600 + 2 Lines, the extra 30 GB line, and Wi‑Fi mesh. There are no required add-ons or other fees; TV is optional. The mesh includes two extra points, though I can’t guarantee coverage in every room. Shall I set it up for you?
CLIENTE: I understand no one can guarantee every room, but can you confirm the two mesh points are included and that you’ll help position or configure them to address the kids’ rooms?
PABLO: The two mesh points are included in the €68/month price. I can confirm the mesh is designed for large homes, but I don’t have information about installation or configuration assistance. Shall I set up the €68/month plan for you?
CLIENTE: I’m not comfortable proceeding without knowing whether setup support is included. Could you check that before we sign up?
PABLO: I understand. I don’t have confirmed information about setup-support services; what I can confirm is that the two mesh points are included for €5/month, with no other required fees. Would you like to proceed with the €68/month plan?
CLIENTE: No, not without setup support confirmed.

## run c560dd48 · sale · 816.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> get_catalog {}
PABLO: For a family, I recommend **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and our reliable 100% fiber network. It’s **€55 per month**, with no setup fee and no commitment at the standard price; installation takes 48 hours in covered areas.

Would you like me to set it up for you?
CLIENTE: We need three mobile lines, not two. And our main concern is whether the WiFi will reach the kids’ rooms in our big house.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Then I recommend **Fiber 600 + 2 Lines** with an extra 30 GB mobile line and WiFi mesh with two additional points—ideal for a big home and three lines. The total is **€68 per month**, with no setup fee; installation takes 48 hours in covered areas.

Shall I set it up for you?
CLIENTE: That sounds closer. Does the €68 include all three mobile lines and the two mesh points, with no extra monthly charges?
PABLO: Yes. The **€68 per month includes the two base mobile lines, the extra 30 GB line, and WiFi mesh with two additional points**; there are no other monthly charges. Would you like me to set it up?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30,MESH","final_monthly_fee":"68","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your order is set up for **€68 per month**, including three mobile lines and the two mesh points. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you, goodbye.
