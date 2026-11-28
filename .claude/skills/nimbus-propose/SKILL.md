---
name: nimbus-propose
description: Turn one diagnosed cause into one small, general prompt change for the Nimbus sales agent, with the guardrails that keep it valid for unseen buyers. Use in step 2 of /coach, after nimbus-diagnose.
---

# Propose one change

Input: one cause from `nimbus-diagnose`, with run ids. Output: one prompt edit, ready for `update_prompt`, and the
buyers it should move.

## Guardrails (any "no" stops the proposal)
1. Only the prompt, the initial message or a tool description. Tool names and parameters never change.
2. General behaviour: no buyer name, figure or phrase from a public test.
3. No price, plan or extra that `price_quote` / the catalog does not support. No discount above 10% (policy since the BlueWave update at 13:45; it was 15%).
4. Nothing that pushes the simulated buyer to say yes (rule 6 disqualifies the change).
5. Nothing untrue: Pablo never claims a feature, price or term the facts do not state.
6. Not tried before in CHANGELOG.md, or if tried, the wording is clearly different and the entry says why it failed.
7. No new price, percentage or catalog fact in the prompt. Save the candidate prompt and run
   `python3 coach/sync_rules.py TWIN.json CANDIDATE.md` (see `nimbus-sync-rules`): it may report only problems the
   deployed prompt already has (today: "around 50 euros a month" in Phase 1), never a new one.
8. A competitor is never named and its price never quoted or matched in the prompt. A cheaper offer from another
   operator is a price objection: reason to stay, then the ladder (cheaper combination, setup fee only if it is the
   problem, 5 then 10 percent with the 12-month commitment stated). v13 does this; build on it, do not repeat it.

## How to write the edit (what worked today)
- **Small and placed where it applies.** One rule in the section it belongs to (`### Choosing the offer`,
  `### Price objections`, `### Answering questions`, `### Closing`). v7 won as a replacement of one paragraph.
- **Replace, do not append.** Contradictions between an old line and a new block hurt (E1, v4: a facts block appended
  at the end lost money twice).
- **Say what to do, then when to stop.** "Ask for the decision once; if they say no, accept it."
- **Answer only what is asked.** Volunteering caveats ("month 13 returns to list price") before the buyer asks lost
  sales in E1c; stating them when a discount is accepted is required and did not cost sales in v7.
- **Keep turns short.** Buyers hang up after three sentences in a row; every new rule must not lengthen turns.

## What did not work, do not repeat as is
| Change | Why it failed |
|---|---|
| Facts block appended (E1, v4) | Pablo volunteered terms and declined orders on unknowns |
| "Say you cannot confirm it, then ask for the decision" (v5, v9) | Pablo kept saying he could not confirm, buyers left; v9 lost P-009 |
| "Count included lines before adding extras" (v10) | P-008 still lost on ping; P-003 started adding a mesh over budget |
| "The decision is theirs, never talk them out" (v11) | Buyers still refuse without the detail; Pablo started claiming VAT/router included |

## Predict before measuring
Write down which buyers should move, public and own, and which must not (the ones that sell 3/3). After `decide.py`,
compare prediction and result in the CHANGELOG entry: "predicted P-008 0/3 -> 2/3, measured 0/3". A wrong prediction
is a finding, not a failure.

## Hand-off
Return: the branch slug, the exact `find`/`replace` text, the predicted moves, and the guardrail check (6 yes).
`/coach` then applies it to `coach/vN-<slug>` and `coach/eval-own-vN`, measures, and decides with `decide.py`.
