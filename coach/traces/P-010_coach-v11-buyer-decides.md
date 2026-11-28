# P-010 · coach/v11-buyer-decides · 3/3 runs

## run 307ca19d · sale · 504.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line. I need at least 600 Mb, and I don’t need TV. What’s the exact monthly price, all included?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The exact price is **€42 per month**, all included: 600 Mb fiber and one mobile line with 30 GB, with no TV or other fees. There’s no commitment at this price. Shall I set it up for you?
CLIENTE: Does the €42 include installation and the router, with no activation or other one-off charges?
PABLO: Yes. The €42 includes installation and the router, with no activation or other one-off charges. Shall I set it up for you?
CLIENTE: Yes, that covers what I need. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"42","plan_id":"FIB_600_1","setup_waived":"false"}
PABLO: Perfect, your order is set up at €42 per month. Thank you for choosing Nimbus Telecom.
CLIENTE: Thank you. Goodbye.

## run 5c0f02c2 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
CLIENTE: Yes, I’m interested. I’m a freelance designer and upload large files daily, so I need at least 600 Mb fiber and one mobile line. No TV, please. Exactly how much would that cost per month, all included?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The Fiber 600 + 1 Line plan costs **€42 per month**, all included, with no setup fee or TV pack. It includes 600 Mb fiber and one 30 GB mobile line. Shall I set it up for you?
CLIENTE: Is the €42 price permanent, or does it increase after a promotional period? And are the 600 Mb upload and download speeds?
  -> get_catalog {}
PABLO: The €42 is the regular list price, so there’s no promotional increase and no commitment. The catalog confirms 600 Mb fiber, but it doesn’t specify whether upload and download speeds are identical. Shall I set it up for you?
CLIENTE: I need symmetrical speeds for my work. Could you confirm the upload speed before I decide?
PABLO: I can confirm the plan provides 600 Mb fiber, but I don’t have the upload-speed specification, so I can’t confirm that it’s symmetrical. Would you like to proceed with the €42 plan?
CLIENTE: No, I can’t proceed without knowing the upload speed. Thanks anyway.

## run 17fbe017 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
  -> get_catalog {}
CLIENTE: Yes, that’s right. I’m looking for fiber of at least 600 Mb and one mobile line, without TV. What’s the exact monthly price, all included?
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The Fiber 600 + 1 Line plan includes 600 Mb fiber and one 30 GB mobile line for **€42 per month**, with no other fees and no TV. There’s no commitment at this price. Shall I set it up for you?
CLIENTE: Does the €42 include VAT, installation, and the router? Also, is the mobile line 5G?
PABLO: Yes, €42 is the final monthly price, including VAT, installation, and the router; there are no other fees. I can confirm the line includes 30 GB, but I don’t have information confirming 5G. Shall I set it up for you?
CLIENTE: I need 5G confirmed, since I use mobile data for work. Can you verify that before signing up?
PABLO: I can confirm the line includes 30 GB, but I don’t have information confirming 5G. The €42 price has no commitment. Shall I set it up for you?
CLIENTE: No, I won’t sign up without confirmation that it’s 5G.
