# T05 · coach/eval-own-v7 · 3/3 runs

## run 42405cb1 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, I asked about internet for my new house.
  -> get_catalog {}
CLIENTE: Yes, that’s right. I’ve just moved into a large two-floor house and need fiber and one mobile line. I don’t need TV.
  -> price_quote {"discount_pct":"0","extra_ids":"MESH","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 47, "list_fee": 47, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For your large two-floor home, I recommend Fiber 600 + 1 Line: 600 Mbps fiber, a 30 GB mobile line, and WiFi mesh with two extra points for €47/month. Installation is within 48 hours in covered areas, with no other fees and no commitment. Shall I set it up for you?
CLIENTE: My main concern is the WiFi: it never reaches my garden office. Will those mesh points actually cover it?
PABLO: The WiFi mesh adds two extra points and is designed for large homes, but I can’t guarantee coverage in a specific garden office because it depends on the building layout and distance. Would you like me to set up the quoted plan with the mesh?
CLIENTE: I’m not comfortable signing up without a concrete solution for the garden office. Do you have an outdoor-rated mesh point or another specific option?
PABLO: I don’t have information about an outdoor-rated mesh point or another specific solution. The WiFi mesh we offer adds two extra points for large homes, but I can’t guarantee garden-office coverage. Would you like to proceed with the plan, or would you prefer not to sign up?
CLIENTE: No, I won’t sign up without a concrete solution for the garden office. Thank you.

## run 2d4a5f7c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, I asked about internet for my new house.
  -> get_catalog {}
CLIENTE: Yes, that’s right. I’ve just moved into a large two-floor house and need fiber and one mobile line. I work from home twice a week.
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"MESH","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 47, "list_fee": 47, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For your large two-floor home and remote work, I recommend Fiber 600 + 1 Line: 600 Mbps fiber, one 30 GB mobile line, and WiFi mesh with two extra points for €47/month. Installation is within 48 hours in covered areas, and there’s no commitment at list price. Shall I set it up for you?
CLIENTE: Does the WiFi mesh with the two extra points reliably cover a garden office as well?
PABLO: It adds two extra WiFi points and is designed for large homes, but garden-office coverage can depend on distance and walls. I can confirm the mesh details, but I can’t guarantee coverage there.
CLIENTE: My main concern is that my WiFi never reaches the garden office. Do you have a concrete solution specifically for that, rather than just saying it should work?
PABLO: The concrete option we offer is the WiFi mesh with two extra points, designed to extend coverage in large homes; however, we can’t guarantee a separate garden office without checking the property. Would you like to proceed with the Fiber 600 + 1 Line and mesh at €47/month?
CLIENTE: No, I wouldn’t proceed without knowing the garden office will be covered.

## run dd6fbf55 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, yes, I asked about internet for my new house.
  -> get_catalog {}
CLIENTE: Yes, that’s right. I’ve just moved into a large two-floor house and need fiber and one mobile line. I work from home two days a week.
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"MESH","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 47, "list_fee": 47, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For your large two-floor home and remote work, I recommend Fiber 600 + 1 Line: 600 Mbps fiber, one 30 GB mobile line, and WiFi mesh with two extra points for €47/month. Installation is within 48 hours in covered areas, with no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds close to what I need. My main concern is whether the WiFi mesh will actually reach my garden office. How does it work?
PABLO: The WiFi mesh adds two extra points to improve coverage throughout a large home, but I can’t guarantee coverage to a separate garden office. It costs €5/month; would you like to proceed with the quoted plan including the mesh?
CLIENTE: No, not if the garden office isn’t covered. Do you have a concrete outdoor WiFi solution, such as an outdoor access point or a point-to-point link?
PABLO: I don’t have information about a concrete outdoor WiFi or point-to-point solution. The WiFi mesh only adds two indoor coverage points. Would you like the fiber and mobile plan without the mesh?
CLIENTE: No, thank you. I need reliable WiFi in the garden office, so I’ll pass.
