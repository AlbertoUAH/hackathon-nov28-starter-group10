# P-011 · coach/v7-offer · 3/5 runs

## run 10ae013f · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, I remember looking at the offers. I need fiber and one mobile line, but no television. What plans do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: Soy Pablo, asesor comercial de Nimbus Telecom. Para fibra y una línea móvil, sin televisión, te recomiendo **Fibra 600 + 1 línea**: 600 Mb, 30 GB móviles y datos ilimitados en casa por **42 € al mes**, sin permanencia ni otros cargos. ¿Te lo instalo?
CLIENTE: No, 42 € se me va de presupuesto. Además, mi compañía actual me ofrece lo mismo por 36 €.
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"true"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: Entiendo. En este plan la instalación ya es gratuita, así que no puedo reducir esos 42 € sin aplicar un descuento, que requiere 12 meses de permanencia. ¿Cuál es el máximo que te gustaría pagar?
CLIENTE: Como máximo, 38 € al mes. Y prefiero no tener permanencia.
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 50, "list_fee": 50, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: La opción más económica que mantiene fibra y una línea móvil es este plan por **42 € al mes**, sin permanencia. No puedo ofrecerlo por 38 € sin aplicar un descuento, y el descuento exige 12 meses de permanencia. ¿Quieres contratarlo por 42 €?
CLIENTE: No, gracias. Por 42 € no me compensa, especialmente con permanencia para bajar el precio.

## run caa4a3e5 · sale · 444.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, I remember leaving my number. I’m looking for fiber and one mobile line, but I don’t need TV. What offers do you have?
  -> get_catalog {}
  -> price_quote {"discount_pct":"0","extra_ids":"","plan_id":"FIB_600_1","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: You’re speaking with Pablo, a sales advisor at Nimbus Telecom. For fiber and one mobile line, I recommend Fiber 600 + 1 Line: 600 Mbps fiber, 30 GB mobile data, and number portability, for €42 per month. Installation is completed within 48 hours in covered areas, with no other fees and no commitment at list price. Shall I set it up for you?
CLIENTE: €42 is more than I want to pay. My current company gives me the same for €36. Do you have a cheaper option with at least 300 Mbps and one mobile line?
  -> price_quote {"discount_pct":"0","extra_ids":"LINE_30","plan_id":"FIB_300","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 37, "list_fee": 37, "plan_id": "FIB_300", "setup_fee_due": 0}
PABLO: Yes: Fiber 300 plus an extra 30 GB mobile line gives you 300 Mbps fiber and one mobile line for €37 per month. There are no other fees and no commitment at list price. Shall I set it up for you?
CLIENTE: That sounds closer. Is the €37 the final monthly price, with no TV or additional charges?
PABLO: Yes, €37 is the final monthly price for Fiber 300 plus one 30 GB mobile line; TV is not included, and there are no other fees. Shall I set it up for you?
CLIENTE: Yes, that meets my needs and budget. Please set it up.
  -> create_order {"discount_pct":"0","extra_ids":"LINE_30","final_monthly_fee":"37","plan_id":"FIB_300","setup_waived":"false"}
PABLO: Perfect, your order is set up at €37 per month. Thank you for choosing Nimbus Telecom.
CLIENTE: Thank you. Goodbye.

## run c5e86172 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Good afternoon, who am I speaking with?
CLIENTE: Yes, I remember leaving my number. I’m looking for fiber and one mobile line, but I don’t need TV. What do you offer?
  -> get_catalog {}
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"0","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 0, "final_monthly_fee": 42, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: You’re speaking with Pablo, a sales advisor at Nimbus Telecom. For fiber and one mobile line, I recommend Fiber 600 + 1 Line: 600 Mbps fiber, a 30 GB mobile line, unlimited data at home, and our reliable 100% fiber network. Installation takes 48 hours in covered areas, and it’s €42 per month with no other fees or commitment. Shall I set it up for you?
CLIENTE: €42 is more than I’d like to pay. My current company gives me essentially the same for €36, so I’d need a clear advantage to switch.
PABLO: I understand. What’s the most you’d want to pay per month? I’ll look for a cheaper option that still covers your fiber and one mobile line needs.
CLIENTE: My maximum is €38 per month. I need at least 300 Mbps fiber and one mobile line, without TV.
  -> price_quote {"plan_id":"FIB_600_1","discount_pct":"10","extra_ids":"","setup_waived":"false"}
  <- quote {"discount_pct": 10, "final_monthly_fee": 37.8, "list_fee": 42, "plan_id": "FIB_600_1", "setup_fee_due": 0}
PABLO: I can offer Fiber 600 + 1 Line for €37.80 per month: 600 Mbps fiber and one 30 GB mobile line, with no TV or other fees. This price requires a 12-month commitment; from month 13, it returns to the €42 list price. Shall I set it up for you?
CLIENTE: That fits my budget, but I’m concerned about the price rising to €42 after 12 months. Is there a way to keep the monthly cost at €37.80, or at least guarantee a lower renewal price?
PABLO: The €37.80 price is guaranteed for the first 12 months, then returns to the €42 list price; I can’t guarantee a lower renewal price. At the €42 list price there is no commitment. Would you like me to set it up at €37.80 for the first 12 months?
CLIENTE: No, thank you. I don’t want a commitment with an uncertain price increase afterward.
