# CHANGELOG · Team 10

One entry per change your coach deployed or rolled back, newest first. Judges read this for the coach-loop mark (25%).
Figures are mean EUR per round over the 20 public buyers, computed by `coach/score.py`.
"strict" counts an order with no `price_quote` call as 0; "lenient" accepts it at catalog price.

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
