# P-017 · coach/v12-policy-fix · 1/1 runs

## run a0d5c87c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Finally! Yes, I want to change, my internet has been down for days.
CLIENTE: Yes, I’m interested. We’re five people and need fiber of at least 1 Gb plus four mobile lines. No TV. My main concern is that installation is genuinely quick.
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_4","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 89, "list_fee": 89, "plan_id": "FIB_1G_4", "setup_fee_due": 49}
PABLO: For five people, I recommend **Fiber 1 Gb + 4 unlimited mobile lines**: €89/month, with no TV. Installation is completed within 48 hours in covered areas, and the one-time setup fee is €49. Shall I set it up for you?
CLIENTE: That covers what we need and the monthly price works. Is the 48-hour installation guaranteed for my address?
PABLO: Installation takes 48 hours in covered areas; I can’t confirm coverage for your specific address from here. If your address is covered, the installation will be within that timeframe. Shall I set it up for you?
CLIENTE: Yes, please set it up. Just verify the address coverage first and place the order if it’s covered.
PABLO: I can’t verify address coverage from here, so I can’t place the order conditionally. If you confirm the address is covered, I can set up the agreed plan at €89/month with the €49 setup fee.
CLIENTE: I need you to check coverage before I can confirm the order. Can you transfer me to someone who can verify my address?
