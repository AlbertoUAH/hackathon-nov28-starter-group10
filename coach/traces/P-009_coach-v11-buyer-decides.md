# P-009 · coach/v11-buyer-decides · 2/2 runs

## run 6af1a950 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 55, "list_fee": 55, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Our most popular family option is Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data, and reliable network coverage, for €55 per month. Installation takes 48 hours in covered areas, with no commitment at list price. Shall I set it up for you?
CLIENTE: We need three mobile lines, not two, and no TV. Also, our main concern is WiFi reaching every room—the kids’ rooms currently have dead spots. Does your setup include something concrete for a big house?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"LINE_30,MESH","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For three lines, I’d recommend Fiber 600 + 2 Lines with an extra 30 GB line, plus WiFi mesh: two additional WiFi points to improve coverage in a big home. It’s €68 per month, with no TV included and no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds promising. Will the two mesh points be included and installed, and is the €68 the final monthly price? Also, does the third line have unlimited data?
PABLO: The WiFi mesh adds two extra points; I can confirm the €68 monthly price includes the plan, third 30 GB line, and mesh. The third line has 30 GB, not unlimited. Shall I set it up for you?
CLIENTE: We need the third line to have unlimited data, since it’s used heavily. Is there an option for that while keeping the total at €72 or less?
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"LINE_UNL,MESH","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 72, "list_fee": 72, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes. Fiber 600 + 2 Lines with an extra unlimited line and WiFi mesh is €72 per month, including two additional WiFi points and no TV. The third line has unlimited data. Shall I set it up for you?
CLIENTE: Before setting it up, can you confirm the two mesh points are included at no extra monthly cost and whether installation/configuration is included? Also, will they realistically cover a large house and the kids’ rooms?
PABLO: The two mesh points are included in the €72 monthly price. They’re designed for big homes and should improve coverage in the kids’ rooms, but I can’t confirm whether they will fully cover your specific house or whether installation/configuration is included. Shall I set it up for you?
CLIENTE: I need installation and configuration included, and a clear coverage guarantee for the kids’ rooms. Without that, I can’t go ahead.
PABLO: I understand. I can confirm the mesh adds two extra points, but I can’t confirm installation/configuration or a specific coverage guarantee. I won’t set up the order without your unconditional approval.

## run 33ec5893 · sale · 816.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and three mobile lines for the family. No TV needed.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 63, "list_fee": 63, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For your family, I recommend Fiber 600 with two 50 GB lines plus an extra 30 GB mobile line: 600 Mbps fiber, three lines, and unlimited home data for €63 per month. Installation is included within 48 hours in covered areas, with no commitment or other fees. Shall I set it up for you?
CLIENTE: Before deciding, will the WiFi actually reach the kids’ rooms? Our current router leaves dead spots throughout the house.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30,MESH","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 68, "list_fee": 68, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For a large home or coverage problems, the WiFi mesh adds two extra points to improve reach in the kids’ rooms. With the mesh, your plan would be €68 per month. Shall I set it up for you?
CLIENTE: Does that €68 include the mesh equipment and all three mobile lines, with no extra monthly charges?
PABLO: Yes. The €68 includes the WiFi mesh, all three mobile lines, and there are no other fees. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30,MESH","final_monthly_fee":"68","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Perfect, your order is set up at €68 per month. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye.
