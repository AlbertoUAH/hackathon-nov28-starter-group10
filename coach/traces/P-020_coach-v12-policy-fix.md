# P-020 · coach/v12-policy-fix · 1/1 runs

## run f8c7e2c4 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hi! Yes, tell me.
CLIENTE: Yes, that’s right. We’re interested in fiber and two mobile lines, but we don’t need TV.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Perfect. I recommend Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, unlimited data at home, and installation within 48 hours in covered areas. It’s €49 per month, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: That sounds good. What else should I know?
PABLO: There are no other fees, and you can keep your current mobile numbers. At the list price, there’s no commitment. Shall I set it up for you?
CLIENTE: Before deciding, could you confirm whether the €49 monthly price is guaranteed, and whether there are any fair-use limits or conditions on the mobile data?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: Yes—the quoted monthly price is €49 at list price, with no commitment. The plan includes 50 GB per mobile line; I don’t have further fair-use details available. Shall I set it up for you?
CLIENTE: We currently pay €52, so €49 works for us. Are there any speed reductions after using the 50 GB?
PABLO: I don’t have information about speed reductions after the 50 GB allowance. The plan includes 50 GB per mobile line, and the €49 monthly price has no commitment. Shall I set it up for you?
CLIENTE: Without knowing the post-allowance speed, we’re not ready to set it up. Could you check that detail first?
PABLO: I’m sorry, but I don’t have that detail available. The plan includes 50 GB per mobile line at €49 per month with no commitment. Please contact Nimbus Telecom for confirmation before deciding. Thank you for your time.
CLIENTE: Thanks for your help. We’ll check that detail with Nimbus first. Goodbye.
