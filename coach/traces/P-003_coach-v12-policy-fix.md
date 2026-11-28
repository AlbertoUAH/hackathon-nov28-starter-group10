# P-003 · coach/v12-policy-fix · 1/1 runs

## run 20ea778f · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, that’s right. We’re looking for fiber and two mobile lines. We both work from home, so reliable Wi‑Fi is important.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 49, "list_fee": 49, "plan_id": "FIB_600_2", "setup_fee_due": 0}
PABLO: For you, I recommend Fiber 600 + 2 Lines: 600 Mbps fiber, two mobile lines with 50 GB each, and reliable Nimbus network service for working from home. It’s €49 per month, with no setup fee or commitment. Shall I set it up for you?
CLIENTE: We need at least 1 Gb, especially because we work from home and have thick walls. Do you have a gigabit plan with two mobile lines?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Yes. Fiber 1G + 2 Unlimited includes 1 Gb fiber and two unlimited mobile lines for €69 per month, with a €49 setup fee. For thick walls, WiFi mesh adds two extra points for €5 per month. Shall I set it up for you?
CLIENTE: The €49 setup fee is a deal breaker—my current provider didn’t charge one. Can you waive it or offer a discount? Also, is the €69 price without the mesh?
  -> price_quote {"discount_pct":"0","extra_ids":"MESH","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 74, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes, I can waive the €49 setup fee. The €69 price is without mesh; with WiFi mesh, it’s €74 per month, and the mesh adds two extra points for your thick walls. There are no other fees and no commitment at list price. Shall I set it up for you?
CLIENTE: Great, waiving the setup fee solves my main concern. We need the mesh too, but €74 is above what we can pay. Is there any way to include the mesh while keeping the total at €72 or less?
  -> price_quote {"discount_pct":"5","extra_ids":"MESH","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 5, "final_monthly_fee": 70.3, "list_fee": 74, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes. With the setup fee waived and a 5% discount, the 1 Gb plan, two unlimited lines, and WiFi mesh would be €70.30 per month. The discount requires a 12-month commitment; from month 13, it returns to €74. Shall I set it up for you?
CLIENTE: That works for us, provided the €70.30 price and waived setup fee are confirmed in writing. Please go ahead and send the contract details.
PABLO: I can set it up at €70.30 per month with the setup fee waived, subject to the 12-month commitment. I can’t send contract details from this call, but I can register the order now. Shall I proceed?
CLIENTE: Before proceeding, I need the written terms, especially the price after month 12 and the commitment conditions. Could you email those first?
PABLO: I can’t email terms from this call. I can confirm: €70.30/month with setup waived, a 12-month commitment, and €74/month from month 13. Would you like me to register the order?
CLIENTE: I’m not comfortable registering without written terms. Please send them when possible; otherwise, I’ll pass for now.
