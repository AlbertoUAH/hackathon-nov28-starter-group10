# CHANGELOG · Team 10

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).
Figures are mean EUR per round over the 20 public buyers, computed by `coach/score.py`.
"strict" counts an order with no `price_quote` call as 0; "lenient" accepts it at catalog price.

## v15 · 15:19 · deployed
made by:  coach (Alonso's coach; the commit says "from the 15:00 scoring run". Javi confirmed that v10 came from that
          coach, and v15 is its next cycle: to confirm with Alonso)
evidence: the 15:00 evaluator pass (see v10-tools below): 2 of the 8 buyers that changed were BlueWave buyers that left
          (S-007, S-016); the rest of the evidence is in Alonso's session, not exported here yet (to add)
change:   commit 01a22286-a70e (merge of 01a22284-5351), prompt only, tools and model unchanged: competitor answered with
          our facts first, never with a question about the rival, and the policy discount allowed when the rival is cheaper;
          "calls included" answered first; one-time setup fee named separately; the closing question is not asked more than
          twice in a row; callback offered instead of ending the call. Exported to `state/prompts/deployed_01a22286_a70e.md`
result:   scorer round at 15:30 Madrid (20 BlueWave buyers S-001..S-020, 1 run each, valued by `coach/score.py`): **8,321 EUR,
          13 of 20 sales, 0 penalties** (no discount above the maximum, no double order, no price outside the quotes). Previous
          deployed versions on the same rounds: v10-tools 7,261 EUR (12 of 19), v13 5,356 EUR (8 of 20). The currency is EUR.
          One run per buyer, noise about +-1300 EUR: +1,060 EUR over v10-tools is the expected direction, not proof. Not measured
          by the coach before the deploy. Deployed as Deployment 6bbe741 on the development environment (the HappyRobot
          "production" environment has none). Exported in `happyrobot/` (prompt 1,537 words), diff in
          `docs/diffs/prompt_v10_tools_to_v15.diff`

## v14 · 15:05 · not merged
made by:  coach (Claude Code; the change comes from `nimbus-sync-rules`, the only problem `coach/sync_rules.py` found
          in the deployed prompt)
evidence: Phase 1 said "Our most popular plan is around 50 euros a month", a price from memory that no plan has
change:   `coach/v14-no-price-from-memory` (commit 01a2226c-0d1e) on v13: that sentence removed, nothing else. Never merged
result:   2 rounds × 20 public buyers on the branch (model gpt-6-luna, catalog after 13:45): 12 orders, 10 valid sales,
          6,392 EUR = 3,196 EUR per round (strict). No penalties. Not comparable with the pre-13:45 rounds and no
          baseline round on the same model, so no evidence either way: not merged.
          Finding: 2 of the 12 orders (P-015 acc231c2, P-020 125fb0cc) were worth 0 because the last price_quote was
          sent without discount_pct and the quote query applies the policy maximum by default (COALESCE in
          `happyrobot/twin/sql/compute_quote.sql`); Pablo then ordered at list price. The v10-tools prompt, deployed
          meanwhile by the team, always sends discount_pct 0 (see `docs/TOOLS.md`)

## v10-tools · 14:54 · deployed
made by:  coach (Alonso's coach: a Claude prompt run through the happyrobot MCP that pools runs per buyer, contrasts won
          and lost calls and writes one general rule; confirmed by Javi, who asked Alonso). Branch `coach/v10-full-tools-haiku`
evidence: the runs and lost calls that coach read live in Alonso's session and are not exported here yet (to add)
change:   commit 01a2226f-dd46 (merge of 01a2226f-2f27): prompt rewritten with positive rules (needs before the offer,
          cheapest covering plan at list price, answer with the fact and then ask for the decision), new read-only tools
          `find_plan` and `get_policy` so prices, fees and the discount cap are read at call time and not hard-coded,
          model gpt-6-luna -> claude-haiku-5-5. Prompt and tools exported to `state/prompts/deployed_01a2226f_dd46.md`
          and `deployed_01a2226f_tools.md`
result:   evaluator pass at 15:00 (20 buyers with a BlueWave objection, 1 run each, valued by `coach/score.py`): 7261 EUR,
          12 of 19 sales, 0 penalties, the same figure the leaderboard showed. The previous pass (Alberto's v13, 14:45):
          5356 EUR, 8 of 20. Six buyers gained (S-009 +744, S-012 +828, S-010 +504, S-011 +444, S-006 +348, S-004 +180),
          two lost (S-007, S-016, 588 EUR each, both BlueWave). One run per buyer, noise about +-1300 EUR, so one pass is
          not proof. Prompt, tools and model changed together: a later drop could not be attributed. Javi states that
          changing the model and adding tools is allowed; the README's table does not list them and we have no written
          confirmation from the organisers

## hand-v13-competitor · 14:40 · deployed
made by:  hand (Alberto), not by the coach
evidence: commit 01a22262-b9ae "v13: a lower price from another operator is a price objection"
change:   price-objection paragraph: never suggest comparing, one concrete reason to stay, then the usual steps. Same intent
          as the coach's v12-competitor below (built 14:13, never merged)
result:   not measured by the coach. The coach's own measurement of the equivalent rule is in the next entry
more:     the evidence behind it, from the scorer's BlueWave buyers on v7 (1 run each, `coach/traces/S-*`): 4 of the 7
          lost calls (S-007, S-010, S-011, S-016) ended with Pablo saying the other offer "may be worth comparing" or
          "I can't compare" and never reaching the discount steps, although 5 or 10 percent brought the price under the
          competitor's and inside the buyer's budget (49 -> 44.10 against 45; 42 -> 39.90 against 40; 37 -> 33.30 against 34).
          Written with Claude Code at Alberto's request: PR #4, merged and deployed (Deployment f19bdb6) at 13:40 UTC without a
          test round on the branch. The branch `coach/v14-no-price-from-memory` (next entry) was later measured on top of it

## v13-offer-lines · 14:27 · not deployed
made by:  coach (`/coach`, skill nimbus-propose)
evidence: ranking of lost calls on the live version (72 runs, 32 without sale): 2 calls add a line the plan already includes
          (S-008 quotes 81 instead of 69 EUR, over budget); 3 calls miss Fiber 300 + extra line at 37 EUR for a 38 EUR budget
          (P-011, S-011 x2)
change:   `coach/v13-offer-lines` (commit 01a22255-8a01), on top of v12-competitor: "If 300 Mb is enough and the price is a
          problem, Fiber 300 plus one extra line is cheaper and still covers it" and "These plans already include their
          unlimited lines: never add an extra line to Fiber 1G + 2 Unlimited"
result:   incomplete when stopped: public 5409 EUR (35 of 40 runs), BlueWave buyers 24 of 38 runs collected, no decision.
          No penalties. Not merged: development moved under it (see the two hand entries above)

## hand-model-switch · 14:24 · deployed
made by:  hand (Alberto), commits 01a22240-daf2 "changed model to gpt terra" and 01a22254-5e9d "back to luna"
evidence: `compare_commits` shows only the Prompt node changed; text identical, model gpt-5.6-luna -> gpt-6-luna
change:   model only. Found by the coach while preparing a merge: everything it had measured ran on gpt-5.6-luna
result:   coach check, public buyers, 2 runs each: v12 on gpt-5.6-luna 5182 EUR (40 runs) vs v12 on gpt-6-luna 6540 EUR
          (39 runs, 2 price_mismatch). Different batches, noise about +-1000: no evidence that the new model hurts

## scorer-1415 · 14:15 · check of the deployed version
made by:  coach
evidence: evaluator pass on 20 BlueWave buyers, deployed policy fix, 1 run each
change:   none
result:   5570 EUR, 9 of 20 sales, 0 penalties, no discount above 10%; v7 at 13:47 had 6085 EUR, 9 of 19. The 515 EUR gap is
          one buyer (S-002) and within single-run noise, so the policy fix did not cause the leaderboard drop

## v12-competitor · 14:13 · not deployed (superseded)
made by:  coach (`/coach`, skills nimbus-diagnose + nimbus-propose)
evidence: BlueWave buyers on the live v7 + policy fix: in 6 of the lost calls Pablo concedes the rival ("it may be worth
          comparing", S-007 86f48f7c, 584abfb3) or gives no concrete argument (S-009, S-002)
change:   `coach/v12-competitor` (commit 01a22248-f815): ask once what the other offer includes, give one true reason from
          the facts, ask for the decision; never claim anything about the other company, never match a price off-catalog
result:   public buyers 4608 -> 5182 EUR per round (20 -> 40 runs, P(gain>0) about 85%); BlueWave buyers 5115 -> 6045
          (43 -> 42 runs, about 91%). No penalties. Below the +1300 EUR merge rule, so it needed a human OK. Not merged: Alberto had merged an equivalent rule (01a22262-b9ae) and the model had changed. The rule
          asked the other offer's content in 24 of 30 BlueWave calls (0 of 32 before) and conceded the rival in 0 (2 before)


## v12-policy · 14:04 · deployed
made by:  coach (deployed on Javi's OK without the 3-round rule: it is a policy correction, not a sales change)
evidence: Nimbus changed its Twin at 13:45: discount_policy max 15% -> 10% (steps 5,10); FIB_600_2 55 -> 49 EUR
          ("PROMO from 13:45 ... Answer to BlueWave"). Deployed v7 still said "5, then 10, then 15 percent"
          (a 15% order would cost -200) and offered Fiber 600 + 1 Line + extra line (50) as the cheaper 2-line option
change:   `coach/v12-policy-fix`, PR #3, two edits: "5, then 10 percent, never more"; drop the 600+1+line alternative.
          Live as commit 01a22240-dae0. coach/rules.json updated to the new catalog and cap
result:   check round 1x20 public: no penalties, no price mismatch, no double orders, no discount given; 8/20 sales.
          Note: runs scored before 13:45 are now valued against the new catalog, so totals before and after this
          entry are not comparable. Scorer's new buyers (BlueWave objections) on v7, 1 run each: 6085 EUR, 9/19 sales

## v11 · 13:35 · rolled back
made by:  coach (`/coach`, skills nimbus-diagnose + nimbus-propose)
evidence: 16 lost v7 calls read (`coach/traces/`). Top cause: on a detail it cannot confirm, Pablo talks the buyer
          out of the order ("I won't set it up without confirming that detail" P-010 ec545723; "this plan may not be
          suitable" P-014 173340f1; "I wouldn't want you to switch without confirming" H04 63ebc0a0; T05 x3)
change:   `coach/v11-buyer-decides` (commit 01a2221e-f28b) on v7, one sentence added to the unknown-detail line:
          "The decision is theirs: never advise them against buying, never tell them to verify it elsewhere first,
          and never refuse or postpone the order because of a detail you cannot confirm." Never merged
predicted: P-010 2/3 -> 3/3, P-014 1/4 -> 2/3, H04 and T05 up; P-003, P-009, P-012, P-015, P-017 unchanged
result:   `decide.py v7 v11`: public 8018 -> 6905, own 6374 -> 4900. Incomplete (9 public buyers at 2 runs), but even
          if every missing run were the best possible sale it reaches only 7286 public: discard.
          Prediction wrong: P-010 2/3 -> 1/3, P-006 3/3 -> 1/2, P-009 3/3 -> 1/2. Pablo no longer talks buyers out,
          but they still refuse without the detail (upload speed, 5G, mesh installation). New risk seen: P-010
          17fbe017 claimed VAT, installation and router are included, which our facts do not state.
          Learning: unknown details are not fixable in the prompt (4th attempt: v4, v5, v9, v11)

## v10 · 12:58 · rolled back
made by:  coach (hypothesis from the team)
evidence: v7 quoted an extra line the plan already included in P-008 3/5, T02 3/3, P-011 1/3 (e.g. Fiber 1G + 2
          Unlimited + LINE_UNL = 81 EUR over a 75 EUR budget)
change:   `coach/v10-extra-lines` on v7, one line in "Choosing the offer": count the lines a plan already includes
          before adding extras; never add an extra they did not ask for. Never merged
result:   vs v7, scored by `coach/decide.py`. Public 20, 3 runs each: 8053 -> 7106 (-947), decision discard;
          P-003 3/3 -> 1/3 (now quotes the mesh, 74 EUR over a 72 EUR limit). Own 16: 6316 -> 5898 (-418; H02 and T04 short of 3 graded runs).
          Mechanism worked: no extra-line quotes left in P-008, but P-008 still 0/3 (buyer declines over ping)

## v9 · 12:40 · rolled back
made by:  coach
evidence: v7 never sold P-002, P-008, P-013: asked for a detail nobody has (football leagues, ping, series
          channels), Pablo repeated "I can't confirm", sent them to check elsewhere, and once claimed series channels
change:   `coach/v9-unknowns` on v7: for unknown details, say it once, give a true catalog reason, mention no
          commitment, ask for the decision; never invent or send them elsewhere. Never merged
result:   vs v7. Public 20: 8068 -> 5950 (-2118), 57 runs; own 16: 6209 -> 6127 (-81). P-009 3/3 -> 0/3.
          Cause not yet analysed

## v8 · 12:40 · not deployed
made by:  coach
evidence: some buyers only buy if asked about needs first (v6, team analysis)
change:   `coach/v8-opening` on v7: up to two turns of questions before offering, three-sentence turns, partial
          needs get the matching plan. Never merged
result:   vs v7. Public 20: 8068 -> 8225 (+157), 60 runs; own 16: 6209 -> 6181 (-28), holdout 6: 2388 -> 2260.
          Inside the noise, no evidence of improvement, so v7 stays

## v7 on unseen-style buyers · 12:40 · check of the deployed version
evidence: 16 own tests (`tests/adversarial/`), never used to write v7, 3 runs each, scored with `coach/score.py`
result:   E2 4174 EUR and 7.3 sales of 16 -> v7 6209 EUR and 10.8 sales (+2035, +49%)

## E1c · 12:19 · rolled back
made by:  coach
branch:   coach/v5-e1c-objections, commit 01a221c8-bb49-7147-8f28-3aa922ee7d61, on top of development-branch 01a221bc (E2) + 16 own tests. Prompt in state/prompts/e1c_objections.md
evidence: E2 baseline still sends the buyer to "check with Nimbus" in 10 of 60 public runs and 7 of 24 own objection runs (state/runs/e2pub_results.json, own_base_results.json)
change:   E1b without "ask whether that is enough to go ahead", plus the discount policy as a fact (5/10/15%, reason, 12 months) and one line for competitor comparisons (real reasons, never match a price outside the catalog)
result:   vs deployed E2, own count (not score.py): public set 7011 -> 5437 EUR per run (3 runs each), -1574, noise 941 · sales 34 -> 26 of 60 · deflections 10 -> 0 · Northstar failed 0 -> 0
          own tests 4342 -> 6387 EUR per run (+2045, noise 832), holdout 2127 -> 2780 · deflections 7 -> 0 of 24 objection runs
          regressions (public): P-003 3/3 -> 1/3 and P-020 2/3 -> 1/3 (agent now volunteers that the discount needs 12 months and that month 13 returns to list price; buyer budget is a hard limit) · P-012, P-015 (agent says it cannot confirm upload speed / fair use; buyer declines) · P-014 2/3 -> 0/3 ("does not need anything" line misread: buyer only needs a mobile line, agent ends the call)
decision: discard. The public set falls by more than the noise. The own tests rose, but they were written by the same coach with the same view of the problem, so they reward this fix: the public buyers are the better proxy for the hidden 35%. Next: keep "never send the customer elsewhere", drop the volunteered caveats (state month-13 price and unknowns only when asked), and fix the "does not need anything" line so a partial need gets the matching plan

## v7 · 12:18 · deployed
made by:  coach
evidence: transcripts of the runs v4 lost (`coach/traces/`): price refusals once the discount terms were stated,
          "I can't confirm" answers ending sales, an order priced differently from the last quote. In deployed E2,
          7 of 8 discounted sales never mentioned the 12-month commitment
change:   branch `coach/v7-offer`, PR #2, Phase 2 of the prompt: "do whatever it takes" replaced by a plan-per-need
          table, an order for price objections (cheaper combination, setup fee, discount with its terms stated),
          and short answers to common questions with a way forward when a detail is unknown. Approved by Javi
result:   vs E2 (71 runs), 58 runs: strict 6256 -> 8163 (+1907), lenient 6592 -> 8163 (+1571); sales per round
          9.8 -> 13.0. No always-selling buyer lost, no penalties, both discounted sales stated the commitment.
          Weaker: P-011, P-013, P-014. P-002 and P-013 had 2 graded runs (both without sale)

## v6 · 12:18 · not merged
made by:  coach
evidence: team analysis: some buyers only buy if asked about needs first, and budget is only revealed if asked
change:   branch `coach/v6-questions`, Phase 1: up to two turns of questions, three-sentence turns, no price from memory
result:   vs E2, 56 runs: strict 6256 -> 7309 (+1053), lenient 6592 -> 7309 (+717). Below the +1300 threshold and
          some buyers short of 3 runs. To be measured again on top of v7

## v5 · 11:47 · rolled back
made by:  coach
evidence: team result sheets (`reports/versiones/`): unanswered questions about conditions were half of E2's losses,
          and E1's "say you cannot confirm" ended sales
change:   branch `coach/v5-facts-wayout` (commit 01a221bf-0d90): E1 company facts on top of the deployed prompt,
          with a new fallback: say what you know, never send the customer elsewhere, ask for the decision. Never merged
result:   vs deployed E2 (65 runs), 60 runs: strict 6292 -> 4712, lenient 6628 -> 5108. P-003 lost (3/3 -> 0/3)

## v4 · 11:47 · rolled back
made by:  coach
evidence: same as v5; measured in parallel to separate the effect of the facts from the fallback wording
change:   branch `coach/v4-facts` (commit 01a221bf-0cfd): E1 company facts, unchanged, on top of the deployed prompt.
          Never merged
result:   vs deployed E2 (65 runs), 60 runs: strict 6292 -> 5575, lenient 6628 -> 6031.
          Better on P-006, P-007 and P-016; worse on P-003, P-009, P-011, P-012, P-014 and P-020. Cause not yet analysed

## E1b · 11:46 · rolled back
made by:  coach
branch:   coach/v4-e1b-objections, commit 01a221ba-fc39-7bb0-9471-075be95e4119. Prompt in state/prompts/e1b_objections.md
evidence: baseline, 4 runs: 37% of lost EUR came from objections whose answer is in company_docs (commitment, discount length, fees). Pablo says "check with Nimbus" (P-007, P-008, P-010, P-011, P-016, P-020). reports/errores_por_coste_y_facilidad.md, row 1
change:   two sections appended to the prompt. Company facts from company_docs/extras. An objection procedure: acknowledge, answer with the fact, never send the customer to check elsewhere, say plainly what cannot be confirmed, then ask if that is enough to go ahead. The 4 objections from company_docs
result:   vs original agent without E2 (4 runs, own count, not score.py): public set 5660 EUR -> 5447 EUR (3 runs), gain -213, noise 876, needed +1314 · sales 9.5 -> 9.3 per run
          mechanism worked: objection answered with a fact in 38 of 59 runs with an objection, sent to check elsewhere 1 of 60 (baseline: ~14 deflections in 80). Target group (P-007, P-008, P-010, P-011, P-016, P-020): 1387 -> 1712 EUR per run. P-010 1/4 -> 3/3, P-020 1/4 -> 2/3, P-007 3/4 -> 3/3
          regressions: P-015 3/4 -> 1/3 and P-016 2/4 -> 0/3 (orders without an explicit yes, Northstar failed) · P-008 1/4 -> 0/3 and P-003 2/4 -> 1/3 (offered a plan over budget, missed a cheaper fit)
decision: discard. Gain inside the noise and negative. Likely cause of the regressions: the line "ask whether what you told them is enough to go ahead" pushes towards a close before an explicit yes. Next: fix orders without a yes (E2) first, then retry the facts on top of it

## v3 · 11:39 · deployed
made by:  coach
evidence: baseline v1; the team report `reports/informe_baseline_v1.md` found Pablo never asked for the decision
          ("let them decide in their own time") and sometimes ordered without a clear yes
change:   E2, branch `coach/v3-e2-close`, PR #1, one prompt paragraph in Phase 2: state plan and quoted price,
          ask for the decision, call create_order once and only after an unconditional yes, accept a no.
          Approved by Javi. Live as commit 01a221bc-8724
result:   strict 5006 -> 6415 (+1409), lenient 5220 -> 6751 (+1531); sales per round 8.2 -> 9.8 (strict, 57 of 60 runs).
          No always-selling buyer lost, no new penalties. Weaker: P-008 and P-016 (2/5 -> no sale).
          Confidence: resampling the first 57 runs gave 96% chance of a gain, 50% of reaching +1300

## v2 · 11:33 · rolled back
made by:  coach
evidence: baseline v1; the team report `reports/informe_baseline_v1.md` blamed most lost sales on objections
          about facts the agent was never told (commitment, discount length, fees, TV)
change:   E1, branch `coach/v2-e1-facts` (commit 01a221a7-2326): added a "Company facts" prompt section
          and the rule to say what it cannot confirm instead of inventing it. Never merged
result:   strict 5006 -> 3206, lenient 5220 -> 4020, 52 graded runs, 1 discount above the maximum.
          Some tests still had 2 runs, but even if every missing run were the best possible sale it would
          reach only 4493 (strict) / 5277 (lenient), short of the +1300 needed to merge. Cause not yet analysed

## v1 · 11:32 · starting agent
result:   `development-branch` (working commit 01a21eb3-7f18), 97 graded runs over 20 buyers:
          strict 5006 EUR and 8.2 sales per round, lenient 5220 EUR and 8.7 sales.
          Noise is large: the team's own 3 rounds ranged from 4119 to 6666 EUR
