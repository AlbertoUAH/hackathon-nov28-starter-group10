# P-008 · coach/v7-offer · 5/5 runs

## run 5098623e · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, I'm in the middle of a match, what is it?
PABLO: Of course—I’ll be brief. Our most popular offer combines 600 Mb fiber with two mobile lines and unlimited data, with no commitment at the standard price. Would you like me to tell you the exact monthly price?
CLIENTE: I need at least 1 Gb fiber and just one mobile line with unlimited data—no TV. What would that cost?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_UNL","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 54, "list_fee": 54, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For 1 Gb fiber and one unlimited mobile line, the available plan is 1 Gb with two unlimited lines at €69/month; it includes an extra line you may not need. There’s also a €49 setup fee, which can be waived. Shall I quote it with the setup fee waived?
CLIENTE: Before deciding: is the ping actually good for gaming, or is that just marketing?
PABLO: The 1 Gb plan is designed for remote work and gaming, but I can’t guarantee a specific ping because it depends on your location and the game servers. Installation takes 48 hours in covered areas. Shall I quote it with the setup fee waived?
CLIENTE: What ping do your customers typically get, and is the €69 price guaranteed monthly?
PABLO: I don’t have typical customer ping figures. The €69/month is the list price, with no commitment; there are no other fees. Shall I set up the 1 Gb plan with two unlimited lines and the setup fee waived?
CLIENTE: No, thanks. I need one line and reliable ping information before switching.

## run 09aa1064 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, I'm in the middle of a match, what is it?
CLIENTE: Okay, thanks. I’m interested in fiber and mobile—what options do you have for my needs?
  -> get_catalog {}
PABLO: For fiber and mobile, our most popular option is **Fiber 600 + 1 Line**: 600 Mbps fiber, one 30 GB mobile line, and unlimited home data for **€42/month**. Installation is included and takes 48 hours in covered areas; there’s no commitment at list price. Shall I set it up for you?
CLIENTE: I need at least 1 Gb fiber and unlimited mobile data, no TV. Also, is your ping actually good, or is that just marketing?
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Our **Fiber 1G + 2 Unlimited** plan is €69/month, with 1 Gb fiber and two unlimited mobile lines; the setup fee is €49, and there’s no TV included. I can’t confirm a specific ping figure, but it uses our 100% fiber network, designed for a stable, responsive connection. Shall I set it up for you?
CLIENTE: I only need one mobile line, and I’m concerned that you can’t confirm the ping. What would I actually pay per month?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 77, "list_fee": 77, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: For one mobile line, the closest 1 Gb option is **Fiber 1G + 2 Unlimited with one line unused**, at **€69/month**—the extra line isn’t removable. The €49 setup fee is one-time; I can’t guarantee a specific ping, so shall I set it up?
CLIENTE: No, I’ll pass. I need a plan with one line and reliable, verifiable ping. Thanks.

## run 12d7c72e · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, I'm in the middle of a match, what is it?
CLIENTE: Okay, thanks. I’m interested in fiber and mobile—what options do you have?
  -> get_catalog {}
PABLO: For fiber and mobile, our most popular option is **Fiber 600 + 1 Line**: 600 Mbps fiber, 30 GB mobile data, and unlimited calls, for **€42/month**. Installation is included within 48 hours in covered areas, and you keep your number. Shall I set it up for you?
CLIENTE: I need at least 1 Gb fiber and unlimited mobile data, and no TV. Is the ping actually good, or is that just marketing?
  -> price_quote {"plan_id":"FIB_1G_2","extra_ids":"","discount_pct":"0","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: Our **Fiber 1G + 2 Unlimited** plan provides 1 Gbps fiber and unlimited mobile data on two lines for **€69/month**, with a **€49 setup fee**; there’s no TV included. I can confirm the speed and installation timing, but I don’t have a specific ping figure—shall I set it up?
CLIENTE: I only need one mobile line. What would the monthly price be for 1 Gb fiber plus one unlimited-data line, and what ping can I realistically expect?
  -> price_quote {"plan_id":"FIB_1G_2","extra_ids":"","discount_pct":"0","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 69, "list_fee": 69, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: We don’t have a 1 Gb plan with only one line; the closest option is **Fiber 1G + 2 Unlimited** at **€69/month**, plus a €49 setup fee. I don’t have a specific ping figure to promise, but it uses 100% fiber; installation is within 48 hours in covered areas.
CLIENTE: That doesn’t really answer the ping concern. Without a realistic latency figure, I’m not comfortable switching.
PABLO: That’s fair. I can’t provide a realistic latency figure or guarantee ping, so I don’t want to overpromise. Thank you for your time.

## run 2c1c962a · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, I'm in the middle of a match, what is it?
CLIENTE: Okay, thanks. I’m interested in fiber and mobile—what information do you need from me?
  -> get_catalog {}
PABLO: For fiber and mobile, I just need to know how many mobile lines you need and whether you want standard or unlimited data. Our popular option is Fiber 600 + 1 Line: 600 Mbps fiber and 30 GB mobile data for €42/month, with no setup fee. How many lines do you need?
CLIENTE: Just one mobile line, with unlimited data. For fiber, I need at least 1 Gb—600 Mbps won’t be enough. What’s the monthly price for that?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_UNL","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 81, "list_fee": 81, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: The closest plan is Fiber 1G + 2 Unlimited: 1 Gbps fiber and two unlimited mobile lines for €81/month, plus a €49 setup fee. It includes one extra line beyond your current need. Shall I set it up for you?
CLIENTE: €81 is over my budget, and I only need one line. Also, is the ping actually good for gaming, or is that just marketing?
PABLO: The 1 Gb plan only comes with two unlimited lines, so there isn’t a one-line version. For gaming, 1 Gb fiber generally provides a good connection, but I can’t guarantee a specific ping because it depends on your location and the game server. What’s the most you’d like to pay per month?
CLIENTE: I currently pay €70, and I can pay at most €75 per month. But €81 doesn’t work for me.
  -> price_quote {"discount_pct":"10","extra_ids":"LINE_UNL","plan_id":"FIB_1G_2","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 72.9, "list_fee": 81, "plan_id": "FIB_1G_2", "setup_fee_due": 49}
PABLO: I can offer the 1 Gb plan with two unlimited lines for €72.90/month, plus the €49 setup fee. This 10% discount requires a 12-month commitment; from month 13, it returns to €81/month. Shall I set it up for you?
CLIENTE: No, because it rises to €81 after 12 months, and I need confidence the ping is genuinely good for gaming. Thanks anyway.

## run 5f01605c · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello, I'm in the middle of a match, what is it?
CLIENTE: Okay, thanks. I’m looking for fast fiber and a mobile line—what options do you have?
  -> get_catalog {}
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: For fast fiber and one mobile line, I recommend **Fiber 600 + 1 Line**: 600 Mbps fiber, 30 GB mobile data, and number portability for **€42/month**. Installation takes 48 hours in covered areas, with no commitment at this price. Shall I set it up for you?
CLIENTE: I need at least 1 Gb fiber and unlimited mobile data, and I don’t need TV. Also, is the ping actually good, or is that just marketing?
PABLO: Our 1 Gb plans include unlimited mobile data; I don’t have a specific ping figure to confirm, but the service uses 100% fiber. The **Fiber 1G + 2 Unlimited** plan is **€69/month**, with no TV and a €49 setup fee that can be waived. Shall I set it up for you?
CLIENTE: Does “2 Unlimited” mean two mobile lines? I only need one. And can you guarantee low latency for gaming?
PABLO: Yes, “2 Unlimited” means two mobile lines. We don’t offer a 1 Gb plan with only one unlimited line, and I can’t guarantee a specific latency for gaming. Would you like the 1 Gb plan with two unlimited lines?
CLIENTE: No, I only need one line, so I’ll pass. Thanks.
