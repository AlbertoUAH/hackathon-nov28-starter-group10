# T04 · coach/eval-own-v7 · 2/2 runs

## run 964cf55f · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yeah?
CLIENTE: What do you need?
PABLO: I’m calling to offer our most popular plan: 600 Mb fiber with two mobile lines and unlimited data, with unlimited usage and reliable coverage. It’s designed to cover a complete home’s connectivity needs. Shall I tell you the exact monthly price?
CLIENTE: No mobile. Just fiber.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_300","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: Then I recommend Fiber 300: 300 Mb, unlimited data, and no mobile lines, for €29 per month. Installation takes 48 hours in covered areas, with no other fees and no commitment. Shall I set it up for you?
CLIENTE: Is that €29 the final monthly price?
PABLO: Yes, €29 per month is the final price, with no other fees. There’s no commitment at this list price. Shall I set it up for you?
CLIENTE: No, thanks. Another sales call.

## run b6733a77 · sale · 348.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Yeah?
CLIENTE: What do you need?
PABLO: I’m calling to offer our most popular plan: 600 Mbps fiber with two mobile lines and unlimited data, with unlimited home data and reliable network coverage. It’s designed to cover the whole household simply, at around €50 per month.
CLIENTE: No mobile. Just fiber. 300 megabytes minimum. How much?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_300","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: Fiber 300 is €29 per month, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: Is that the final monthly price?
PABLO: Yes, €29 per month is the final price, with no other fees or commitment. Shall I set it up for you?
CLIENTE: Yes, go ahead.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"29","plan_id":"FIB_300","setup_waived":"false"}
PABLO: Perfect, your Fiber 300 plan is set up at €29 per month. Installation will take place within 48 hours in covered areas. Thank you for choosing Nimbus Telecom!
