---
name: nimbus-diagnose
description: Diagnose why the Nimbus sales agent loses sales - render lost calls from coach logs, group them by cause, rank causes by EUR lost. Use in step 1 of /coach, before proposing any prompt change.
---

# Diagnose lost sales

Goal: one ranked list of causes, each with run ids as evidence and the EUR it costs per round. Numbers come from code,
causes from reading calls. Never diagnose from summaries written by another model.

## 1. Get the numbers (code)
```
cd coach
python3 decide.py BASE CANDIDATE          # totals, buyers that moved, missing runs
python3 decide.py --missing VARIANT       # transcripts still to fetch -> give to coach-collector
```
`BASE` is the deployed variant (newest `deployed` entry in CHANGELOG.md). With only one variant, compare it to itself.

## 2. Render the calls (code)
```
python3 transcripts.py traces P-003,P-011 coach/v7-offer
```
Without log paths it reads every subagent log of the project. Each section header says
`sale | no_order | price_mismatch | northstar | double_order | over_budget | needs_not_covered | discount_over_max`
and the EUR the scorer gave it. Read lost calls first, then one sold call of the same buyer for contrast.

## 3. Read with these questions, in this order
1. **Where did it end?** Opening (hung up in the first turns), offer, objection, closing, after the yes.
2. **What did the buyer ask that Pablo could not answer?** Quote the line.
3. **Did Pablo quote with `price_quote` before every price and before `create_order`?** A price said from memory or
   an order at a price different from the last quote scores 0 (`price_mismatch`).
4. **Did the plan fit?** Lines already included, extras not asked for, budget. Use `coach/rules.json`.
5. **Did Pablo say something untrue to win?** (e.g. "this is the final price" with a discount that ends at month 13).
   Record it even when it sold: it is a risk for the hidden buyers and for the judges.

## 4. Rank
- One cause per lost call. Cost = the EUR that buyer is worth when sold (mean of its sold runs, or the best valid plan
  from `rules.json`), divided by the runs read, so causes are per round.
- Separate **fixable in the prompt** from **not fixable** (a fact nobody has: football leagues, ping, series channels,
  upload speed). Not fixable causes are not the next change.
- Prefer causes seen in several buyers, public and own. A cause seen in one public buyer only is overfitting bait.
- **Never diagnose from the holdout (`H01`..`H06` in `tests/adversarial/personas.json`).** Count their EUR, but do not
  read their calls to pick a cause. v11 cited H04 as evidence, so that buyer no longer measures generalisation. The
  scorer's competitor buyers (`S-001`..`S-020`) are fair game: they are the new objection, not a holdout.

## 5. Output
A table: cause, buyers and run ids, EUR per round, fixable yes/no, one quoted line. Then name the ONE cause to work on
and hand it to `nimbus-propose`.

## What we already know (2026-11-28, check CHANGELOG.md for newer)
| Cause | Status |
|---|---|
| No decision asked, orders without a clear yes | Fixed by v3 (E2) |
| Price objection handled with a hidden discount | Fixed by v7: offer table, cheaper combination first, discount with its terms |
| Unknown details (ping, leagues, series channels, upload, 5G) | Not fixable in the prompt; four attempts failed (v4, v5, v9, v11). Buyers refuse without the detail even when Pablo stops talking them out |
| Extra line already included in the plan | Real (P-008, T02) but the v10 fix broke P-003; needs a narrower wording |
| Long first turns, no questions before offering | v6/v8 measured: no gain over v7 |
| Catalog or policy changed under the prompt (Fiber 600 + 2 at 49, cap 10%) | Fixed by v12; `nimbus-sync-rules` now checks it before every run. A discount above the cap scores -200 |
| Buyer quotes a cheaper competitor (BlueWave 45 EUR vs our 49) | Seen in S-007, S-010, S-011, S-016 on v7: Pablo says "may be worth comparing" or "I can't compare" and never reaches the discount steps, although 5 or 10 percent is under the competitor's price and inside the budget. v13 deployed at 14:41, not measured: check CHANGELOG.md. Read S-* calls for it, never match a price outside the catalog |
| Buyer needs data nobody has (upload speed, coverage at an address) while quoting a competitor | Not fixable: S-012, S-020. Do not count it as a BlueWave loss |
