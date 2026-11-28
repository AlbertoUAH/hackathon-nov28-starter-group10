# P-012 · coach/v12-policy-fix · 1/1 runs

## run 02e89b3a · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hey, yeah, we asked about the 1 gig plan.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re two flatmates and we stream on Twitch, so we need at least 1 Gb fiber and reliable upload speed. We’d also need two mobile lines with unlimited data, but no TV.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Our Fiber 1G + 2 Unlimited plan gives you 1 Gb fiber, reliable high-speed connectivity for Twitch streaming, and two unlimited mobile lines for €69/month. Installation is within 48 hours in covered areas, with a €49 setup fee and no other fees. Shall I set it up for you?
CLIENTE: €69 sounds good and it covers what we need. But the €49 installation fee is a lot for us as students. Is there any way to reduce or waive it?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes, I can waive the €49 setup fee, while keeping the plan at €69/month with no commitment. Shall I set it up for you?
CLIENTE: That works for us. Just to confirm: 1 Gb fiber, two unlimited mobile lines, no TV, €69 per month, and no installation fee?
PABLO: Correct: 1 Gb fiber, two unlimited mobile lines, no TV, €69 per month, and the €49 setup fee waived. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Perfect, your order is set up: 1 Gb fiber, two unlimited mobile lines, €69/month, with no installation fee. Thank you for choosing Nimbus Telecom!
CLIENTE: Thanks, goodbye!
