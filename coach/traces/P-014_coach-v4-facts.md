# P-014 · coach/v4-facts · 3/3 runs

## run 44a5ef37 · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello? Yes, speaking.
PABLO: Great, thanks. Our most popular offer combines 1 Gb fiber with unlimited data and mobile service, using our high-quality network, for around €50 per month. Let me check the exact plan and best available price for you.
CLIENTE: Yes, I remember leaving my number. But I should say I don’t use the internet—only the phone to call my family.
CLIENTE: No, I don’t need fiber or internet. I only need one mobile line for calls.
PABLO: Understood. We can focus on a single mobile line, but I can’t confirm from the information available whether Nimbus offers a standalone voice-only plan. I can check the available plans and see whether there’s a suitable option.
CLIENTE: Yes, please check. I only want calls, no TV or internet.
  -> get_catalog {}
PABLO: We do have a suitable option: **Mobile Only**, with one mobile line and 50 GB of data, for **€15 per month**. It has no fiber, TV, or setup fee; calls are included, and you can keep your current number with free portability. Shall I set it up for you?
CLIENTE: I don’t use mobile data, but if it’s €15 per month and includes unlimited calls, that covers what I need. Are the calls unlimited?
PABLO: The plan includes one mobile line and 50 GB of data, but I can’t confirm from the available details whether calls are unlimited. I don’t want to mislead you. Would you like to proceed with the €15 plan based on the confirmed features, or would you prefer not to continue?
CLIENTE: No, I need to know that calls are included. If you can’t confirm unlimited calls, I won’t proceed.

## run 3e1752fb · double_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello? Yes, speaking.
CLIENTE: Yes, I remember leaving my number. But I should say I don’t use the internet—only the phone to call my family.
PABLO: Entiendo. En ese caso, probablemente no necesite fibra. Podemos ofrecerle una línea móvil con llamadas, pero necesito consultar las opciones y precios exactos. ¿Le interesa que le informe sobre ellas?
CLIENTE: Sí, dígame qué opciones tienen, sobre todo el precio mensual final.
  -> get_catalog {}
PABLO: Para usted, la opción adecuada es **Mobile Only**: una línea móvil con **50 GB y llamadas**, por **15 € al mes**, sin cuota de instalación ni permanencia. También puede añadir otra línea de 30 GB por 8 € o una ilimitada por 12 €; la portabilidad de su número es gratuita.

¿Quiere que le active la línea móvil de 15 € al mes?
CLIENTE: ¿Son 15 € al mes en total, sin cargos adicionales? Solo necesito llamadas; no necesito tantos datos.
PABLO: Sí: son **15 € al mes en total**, sin cargos adicionales. Incluye una línea móvil con llamadas y 50 GB; no tenemos una opción más económica con menos datos. ¿Quiere que se la active?
CLIENTE: Sí, si son 15 € al mes en total y puedo conservar mi número, me interesa activarla.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"15 EUR/month","plan_id":"MOB_1","setup_waived":"true"}
  <- {"error": "execute: activity error (type: ExecuteNodeAction, scheduledEventID: 121, startedEventID: 122, identity: 1@go-activities-twin-5b64c749d-jrvwl@): write to twin table "orders": pq: invalid inp
PABLO: Perfecto, conservará su número y el precio total será de **15 € al mes**. Voy a tramitar el alta.
CLIENTE: De acuerdo, muchas gracias.
  -> create_order {"discount_pct":"0","extra_ids":"","final_monthly_fee":"15","plan_id":"MOB_1","setup_waived":"true"}

## run 7cc47c8e · no_order · 0.0 EUR

PABLO: Hi, this is Pablo from Nimbus Telecom. We're a young operator with 100% fiber and installation in 48 hours. I'm calling because you left your number on our website about our fiber and mobile offers.
CLIENTE: Hello? Yes, speaking.
CLIENTE: Yes, I remember leaving my number. But I should say I don’t use the internet—only the phone to call my family.
PABLO: Understood. In that case, our mobile service may be more relevant than fiber. Let me check the available plans and find the simplest option for calls.
CLIENTE: Yes, please check. I only need one mobile line for calls, no internet or television.
  -> get_catalog {}
PABLO: The best fit is **Mobile Only**: one mobile line with 50 GB of data for **€15 per month**, with no fiber or television. There’s no setup fee and no commitment at the standard price. Shall I set it up for you?
CLIENTE: I don’t use mobile internet, only calls. Is there a cheaper plan that covers just calling?
PABLO: Our catalog only shows the Mobile Only plan, which includes 50 GB and costs €15 per month; I can’t confirm a cheaper calls-only plan. Would you like me to set up this one?
CLIENTE: No, thank you. I only pay €12 now, and I don’t need the data.
