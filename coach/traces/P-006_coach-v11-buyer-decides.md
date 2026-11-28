# P-006 · coach/v11-buyer-decides · 1/2 runs

## run bbfe447f · sale · 348.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Mm... hello? Who is it?
CLIENTE: Ah, yes. I only need fiber for streaming—no mobile or TV. What options do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_300","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 29, "list_fee": 29, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: For fiber only, I recommend Fiber 300: 300 Mbps, unlimited data, ideal for streaming, for €29 per month. Installation is included and takes 48 hours in covered areas, with no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds suitable, but I’m not paying more than I pay now. What’s the final monthly price, including any fees?
PABLO: The final price is €29 per month, with no additional fees. There’s no commitment at this list price. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"29","plan_id":"FIB_300","setup_waived":"false"}
PABLO: Perfect, your Fiber 300 plan is set up at €29 per month. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!
