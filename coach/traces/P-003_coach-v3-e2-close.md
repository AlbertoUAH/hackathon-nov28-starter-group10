# P-003 · coach/v3-e2-close · 4/4 runs

## run cab5786b · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
CLIENTE: Yes, I was looking into fiber and mobile for our home. We both work from home, so we need a reliable connection.
  -> get_catalog {}
PABLO: For two people working from home, I recommend **Fiber 1G + 2 Unlimited**: 1 Gbps fiber, unlimited data on both mobile lines, and our reliable 100% fiber network, installed within 48 hours. It’s **€69/month**, plus a €49 setup fee. Would you like me to set it up?
CLIENTE: The monthly price sounds reasonable, but the €49 setup fee is a deal breaker. My current provider didn’t charge one.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I understand. I can waive the setup fee, so you’ll pay **€69/month with no setup charge** for Fiber 1G + 2 Unlimited. Shall I set it up for you?
CLIENTE: Yes, that works for us. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Perfect, your Fiber 1G + 2 Unlimited plan is set up at €69/month with the setup fee waived. Thank you, and have a great day!
CLIENTE: Thanks, you too.

## run 2d624854 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, that's right. We both work from home and need reliable fiber for video calls, plus two mobile lines. We don't need TV.
PABLO: Our best fit is **Fiber 1G + 2 Unlimited**: 1 Gbps fiber, two unlimited mobile lines, and reliable capacity for simultaneous video calls and remote work. Installation is within 48 hours. It’s **€69/month**, plus a €49 setup fee. Shall I set it up for you?
CLIENTE: The plan sounds suitable, but the €49 setup fee is a deal breaker. My current provider didn't charge one.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I can waive the setup fee, so you’ll pay **€69/month with no upfront charge**. Shall I set it up for you?
CLIENTE: That resolves my concern. Before I agree, can you confirm there are no TV charges or other mandatory monthly fees, and that both mobile lines are included?
PABLO: Yes. The **€69/month** includes 1 Gbps fiber and **two unlimited mobile lines**. There are **no TV charges or other mandatory monthly fees**, and the setup fee is waived. Shall I set it up for you?
CLIENTE: Yes, please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: All set: your **Fiber 1G + 2 Unlimited** plan is registered at **€69/month**, with the setup fee waived. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you. Goodbye.

## run f205e182 · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I’m interested in fiber and two mobile lines. We both work from home, so we need a reliable connection—at least 1 Gb. No TV, please.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Perfect: our **Fiber 1G + 2 Unlimited** plan gives you 1 Gb fiber and two unlimited mobile lines for **€69/month**, with a **€49 installation fee**. Shall I set it up for you?
CLIENTE: The monthly price works, but the €49 installation fee is a deal breaker. My current provider didn’t charge one.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: I understand. I can waive the installation fee, so it’s **Fiber 1G + 2 Unlimited for €69/month, with installation included**. Shall I set it up for you?
CLIENTE: That solves the fee issue. Before I agree, will the Wi‑Fi reach reliably across a large flat with thick walls, especially for simultaneous video calls?
PABLO: The 1 Gb connection is well suited to simultaneous video calls, but thick walls and a large flat can affect Wi‑Fi coverage. For reliable reach, we can add a Wi‑Fi mesh with two extra points for €5/month. Would you like that included?
CLIENTE: I’d rather not add anything that raises the price. Is the standard router included, and can we try it first without committing to the mesh?
PABLO: Yes, the standard router is included. You can try it first without adding the mesh; if coverage isn’t sufficient, you can add it later for €5/month. The offer remains **Fiber 1G + 2 Unlimited for €69/month, with installation waived**. Shall I set it up for you?
CLIENTE: Yes, that covers what we need: €69 per month, installation waived, standard router included, and no TV. Let’s set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Great, your order is set up: **Fiber 1G + 2 Unlimited for €69/month**, with installation waived, standard router included, and no TV. Thank you for choosing Nimbus Telecom!

## run e16cbfcb · sale · 828.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: I've got five minutes before a meeting, go ahead.
  -> get_catalog {}
CLIENTE: Yes, I’m interested in fiber and two mobile lines. We both work from home, so reliable coverage is important.
PABLO: Our most popular fit is **Fiber 600 + 2 Lines**: 600 Mbps fiber, two mobile lines with 50 GB each, and Nimbus’s reliable 100% fiber network, installed within 48 hours. It’s **€55 per month** with no setup fee. Shall I set it up for you?
CLIENTE: We need at least 1 Gb, especially with both of us on video calls. Do you have a gigabit option with two mobile lines?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 0}
PABLO: Yes: **Fiber 1G + 2 Unlimited** gives you 1 Gbps fiber and two unlimited mobile lines, ideal for simultaneous video calls and remote work. With the setup fee waived, it’s **€69 per month**. Shall I set it up for you?
CLIENTE: That sounds suitable. Just to confirm, is the €69 the final monthly price, with no TV included? And are there any installation or setup charges?
PABLO: Correct: **€69 per month is the final price**, with no TV included. The €49 setup fee is waived, so there are no installation or setup charges. Shall I set it up for you?
CLIENTE: Yes, that meets our needs. Please go ahead and set it up.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"69","plan_id":"FIB_1G_2","setup_waived":"true"}
PABLO: Perfect, your **Fiber 1G + 2 Unlimited** plan is set up at **€69 per month**, with no setup charge. Thank you for choosing Nimbus Telecom!
CLIENTE: Thank you, goodbye.
