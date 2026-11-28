# P-001 · coach/v7-offer · 2/6 runs

## run 18f06b8b · sale · 348.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello? ... Who is this?
CLIENTE: Thanks, Pablo. I’m only interested in fiber, not mobile. What internet speeds do you offer?
  -> get_catalog {}
PABLO: We offer 300 Mbps, 600 Mbps, and 1 Gb fiber plans. For fiber only, our Fiber 300 plan is €29 per month, with no other fees and installation within 48 hours in covered areas. Shall I set it up for you?
CLIENTE: What would I mainly use the internet for?
PABLO: Fiber 300 is suitable for browsing, streaming, video calls, and everyday use for one or two people. If you need heavier remote work or gaming, 1 Gb is better.
CLIENTE: I’d use it for Netflix and browsing, so 300 Mbps sounds sufficient. But €29 is more than I pay now—I currently pay €32. Is there any flexibility on the price?
PABLO: At €29, Fiber 300 is already cheaper than the €32 you pay now, with no commitment or other fees. Shall I set it up for you?
CLIENTE: Yes, €29 works for me. Please set up the Fiber 300 plan.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_300","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"29","plan_id":"FIB_300","setup_waived":"false"}
PABLO: Perfect, your Fiber 300 plan is set up at €29 per month. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you. Goodbye!

## run c6fca813 · sale · 348.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello? ... Who is this?
PABLO: Hi, I’m Pablo from Nimbus Telecom. We’re a young operator with 100% fiber and installation in 48 hours. You left your number on our website, so I’m calling to tell you about our fiber and mobile offers.
CLIENTE: Thanks, Pablo. I’m only interested in fiber, not mobile or TV. What internet speeds do you offer?
  -> get_catalog {}
CLIENTE: As I mentioned, I’m only looking for fiber. I use it mainly for Netflix and browsing—what plan would you recommend?
  -> price_quote {"plan_id":"FIB_300","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: For Netflix and browsing, I recommend Fiber 300: 300 Mbps, unlimited data, and no mobile or TV. It’s €29 per month with no commitment—shall I set it up for you?
CLIENTE: That sounds suitable, but it’s more than I pay now. Could you offer any better price?
PABLO: What’s the most you’d like to pay per month?
CLIENTE: My budget is at most €35 per month, so €29 works for me. Please go ahead and set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"29","plan_id":"FIB_300","setup_waived":"false"}
PABLO: Perfect, your Fiber 300 plan is set up at €29 per month. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye.
