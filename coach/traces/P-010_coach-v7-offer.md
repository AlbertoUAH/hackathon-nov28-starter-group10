# P-010 · coach/v7-offer · 3/6 runs

## run ec545723 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
CLIENTE: Yes, I’m interested. I’m a freelance designer and upload large files daily, so I need at least 600 Mb fiber and one mobile line. No TV, please. What’s the exact monthly price, all included?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The Fiber 600 + 1 Line plan is €42 per month, all included, with no setup fee or TV. It includes 600 Mb fiber and a 30 GB mobile line. Shall I set it up for you?
CLIENTE: Does the €42 stay fixed, and are there any minimum-term or extra charges? Also, is the 600 Mb upload speed or download only?
PABLO: At the list price, there’s no minimum commitment and no other fees; the €42 monthly price remains the listed price. The 600 Mb refers to the fiber speed, but I can’t confirm whether it is upload, download, or both. Shall I set it up for you?
CLIENTE: I need the upload speed confirmed, since that’s essential for my work. Could you verify that before setting it up?
PABLO: I can confirm the plan includes 600 Mb fiber, but I don’t have verified information on whether that speed applies to uploads. I won’t set it up without confirming that detail.
CLIENTE: Understood. Please don’t set it up until the upload speed is verified. Could you send me the exact terms or have someone confirm them?
PABLO: I can’t send additional terms or arrange a separate confirmation from here. The information I can verify is that the plan includes 600 Mb fiber, €42/month, no commitment at list price, and no extra fees. I won’t set it up without upload-speed confirmation.
CLIENTE: Then I can’t proceed—upload speed is essential for me. Thank you, goodbye.

## run 4e1a7b90 · sale · 504.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, but I don’t need TV. What speeds and prices do you offer?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For fiber and one mobile line, I recommend Fiber 600 + 1 Line: 600 Mbps, 30 GB mobile data, and unlimited fiber data for €42/month. Installation takes 48 hours in covered areas, and there are no other fees or commitment at list price. Shall I set it up for you?
CLIENTE: Is the €42 the exact final monthly price, all included? And does it include the router and installation?
PABLO: Yes, €42 per month is the exact final price, with no other fees. The router and installation are included; installation takes 48 hours in covered areas. Shall I set it up for you?
CLIENTE: That covers what I need. Before I decide, is there any minimum contract period or cancellation fee?
PABLO: At the €42 list price, there is no minimum commitment or cancellation fee. Shall I set it up for you?
CLIENTE: Yes, please set it up. What information do you need from me?
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"42","plan_id":"FIB_600_1","setup_waived":"false"}
PABLO: All set: Fiber 600 + 1 Line at €42 per month, with no commitment. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye.

## run e232cb3a · sale · 504.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, you're calling about the fiber offer?
CLIENTE: Yes, that’s right. I’m looking for fiber and one mobile line, without TV. I upload large files daily, so I need at least 600 Mb. What’s the exact monthly price, all included?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: The Fiber 600 + 1 Line plan is €42 per month, all included, with 600 Mb fiber and 30 GB mobile data. There are no other fees and no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds suitable. Just to confirm: is the €42 price guaranteed, with no installation or activation fees, and does it include the mobile line?
PABLO: Yes—€42 per month includes the 600 Mb fiber and one mobile line with 30 GB; there are no installation or activation fees, and the price is the list price with no commitment. Shall I set it up for you?
CLIENTE: Yes, please set it up. What information do you need from me?
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"42","plan_id":"FIB_600_1","setup_waived":"false"}
PABLO: All set—the Fiber 600 + 1 Line plan is registered at €42 per month. Thank you for choosing Nimbus Telecom.
CLIENTE: Great, thank you. Goodbye.
