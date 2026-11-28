---
name: nimbus-sync-rules
description: Check that coach/rules.json and the deployed prompt still match the Nimbus Twin (catalog prices, extras, discount cap). Use at the start of every /coach run, and whenever the organisers announce a market, price or policy change.
---

# Sync the rules with the Twin

At 13:45 on 2026-11-28 Nimbus dropped Fiber 600 + 2 Lines from 55 to 49 EUR and the discount cap from 15% to 10%.
The deployed prompt still said "5, then 10, then 15 percent" (a 15% order scores -200) and `rules.json` still priced
the plan at 55, so the scorer accepted orders that no longer existed. It took an hour and a human to notice.
This skill makes that check mechanical. Run it before measuring anything: scores computed on stale rules are noise.

## 1. Read the Twin (production, read only)
Run these three with `query_twin` and keep the responses unchanged:
```
SELECT plan_id, fiber_mb, lines, monthly_fee, setup_fee FROM catalog ORDER BY plan_id
SELECT extra_id, monthly_fee FROM extras ORDER BY extra_id
SELECT max_pct, steps_pct FROM discount_policy
```
Write their `rows` into one file, `TWIN.json`, in the scratchpad (never inside the repo):
`{"catalog": [...], "extras": [...], "discount_policy": [...]}`. Copy the rows exactly; do not round, reorder fields or
fix anything that looks odd.

## 2. Read the deployed prompt
`get_node_schema` on the prompt node of `development-branch` (`prompt_node_id` in `coach/config.json`), field
`current_values.prompt`. Save it as `PROMPT.md` in the scratchpad. Note `current_values.model` too: a model change
confounds every comparison. At 13:25 the id on `development-branch` was `gpt-6-luna` while v7 and v12 were measured
with `gpt-5.6-luna`, and no CHANGELOG entry says so.

## 3. Run the check (code)
```
cd coach
python3 sync_rules.py TWIN.json PROMPT.md
```
It reports, one line each: plans or extras whose fee, setup, fiber or lines differ from `rules.json`, a different
discount cap, any discount in the prompt above the cap, and any euro amount in the prompt that is not a catalog, setup or
extra price (a price said from memory). Exit 0 and `in sync` means nothing to do.

## 4. If it is not in sync
- **`rules.json` is stale** (fee, setup, extras, cap): fix `rules.json` first, run `python3 -m unittest` in `coach/`
  (the tests that hold the old figures will fail: update them to the Twin's values, never loosen them), then commit.
  Runs scored before the change are valued against the new catalog, so say in the CHANGELOG that totals before and after
  are not comparable.
- **The prompt is stale or has a price from memory:** that is a prompt change like any other. Do not edit
  `development-branch`. Branch, change only that line, and use `nimbus-propose` (guardrails 3 and 6 apply). A discount
  above the cap in the deployed prompt is a policy correction: say so in the CHANGELOG and ask the human before
  deploying without the 3-round rule.
- **A new plan or extra appeared:** `rules.json` needs its `fiber_mb`, `lines`, `gb`, `fee`, `setup`. Ask the human for
  `gb` if the Twin has no such column; do not guess it.

## 5. Report
One line for the human: `in sync` or the problems, plus the deployed model id. If anything is out of sync, stop the loop
until it is fixed.

## Limits
It checks numbers, not wording. A prompt can be in sync and still misuse the discount ladder (see `nimbus-diagnose`).
It only reads the Twin's current state; it cannot tell when a value changed.
