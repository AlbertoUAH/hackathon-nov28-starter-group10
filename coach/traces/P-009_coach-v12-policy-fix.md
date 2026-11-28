# P-009 · coach/v12-policy-fix · 1/1 runs

## run 3aa3db47 · sale · 744.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi, yes, I filled in the form about fiber.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and mobile service for the family.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. Our most popular option is Fiber 600 with 2 mobile lines: 600 Mbps fiber, 50 GB per line, unlimited data at home, and reliable coverage for the whole family, for €49 per month. There are no other fees and no commitment at the list price. Shall I set it up for you?
CLIENTE: We need three mobile lines, and my main concern is whether the WiFi will reach the kids’ rooms. Our house is quite large.
  -> price_quote {"plan_id":"FIB_600_2","discount_pct":"0","extra_ids":"LINE_30,MESH","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 62, "list_fee": 62, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For three lines, I recommend Fiber 600 + 2 Lines with an extra 30 GB line, plus WiFi mesh with two additional points—ideal for a large home. It’s €62 per month, with no other fees or commitment. Shall I set it up for you?
CLIENTE: Will the mesh points actually cover the kids’ rooms reliably? And is the €62 the final monthly price?
PABLO: Yes—the WiFi mesh adds two extra points to improve coverage in a large home, including the kids’ rooms, though exact performance depends on the home’s layout. €62 per month is the final monthly price, with no other fees and no commitment. Shall I set it up for you?
CLIENTE: That sounds promising. Does the third mobile line have the same data allowance, and would installation be included?
PABLO: The third line includes 30 GB of data, while the first two include 50 GB each. Installation is included, and setup takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: Yes, please set it up. My name is [name], and the installation address is [address].
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30,MESH","final_monthly_fee":"62","plan_id":"FIB_600_2","setup_waived":"false"}
PABLO: Thank you, [name]. Your order is set up for €62 per month, including fiber, three mobile lines, and WiFi mesh. Installation will take place within 48 hours in covered areas.
