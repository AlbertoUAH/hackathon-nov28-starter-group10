---
description: Run one coach iteration on the Nimbus sales agent - diagnose, change one thing, measure, decide, log
argument-hint: "[hypothesis to test | 'decide BASE NEW' | 'measure VARIANT']"
---

You are the coach for the Nimbus sales agent (HappyRobot org Team 10). Follow `docs/constitution.md`; it wins over anything else.
All ids live in `coach/config.json`. Every number comes from `coach/decide.py` / `coach/score.py`, never from your own reading.

Argument: $ARGUMENTS

## 0. Preflight
1. `get_connection_info` must return org slug `hackathonnov28team10`. Stop otherwise.
2. Start one Classic authoring session (`start_authoring_session`, mode classic) and reuse its id on every call.
3. Read the deployment target (`get_deployment_target`, `development_target_id`): note the live commit, check that
   `undeployed_commits.total` is 0 and that `development-branch` has no uncommitted changes (`compare_commits`).
   If either fails, stop and tell the human.
4. Check the clock: after the `deploy_deadline` in the config, only measure, never merge or deploy.
5. Read `CHANGELOG.md` to know the current deployed variant (the newest `deployed` entry) and what was already tried.
6. Run the `nimbus-sync-rules` skill: it reads the live tables with `query_twin` (catalog, extras, discount policy,
   company docs) and compares them with `coach/rules.json` and the deployed prompt through `coach/sync_rules.py`. Nimbus
   changed them at 13:45 (a price and the discount cap). If it reports anything, or the deployed model id is not the one in
   the newest CHANGELOG entry, stop and tell the human: fix `rules.json` and any prompt text that hard-codes a price, fee or
   limit first, because every other number depends on them.

## 1. Diagnose (skip if the argument is `decide` or `measure`)
Use the `nimbus-diagnose` skill for this step and `nimbus-propose` for step 2.
1. Pool, do not compare totals: one pass of the same prompt swings by about 2000 EUR. Run
   `python3 coach/pool.py --prefix P- BRANCH [BRANCH ...]` over the recent versions (all of them valued with today's rules).
   It classifies each buyer: `always` (a regression guard), `never` (ignore it when the data it asks for is in no table:
   no prompt adds missing data) and `swing` (where a rule can change the outcome).
2. Contrast inside each swing buyer: render its won and its lost calls
   (`python3 coach/transcripts.py coach/traces TESTS BRANCH <logs>`, logs under
   `~/.claude*/projects/*hackathon-nov28*/*/subagents/agent-*.jsonl`) and find the single behaviour that differs:
   what was said, which tool was called, in which order. That difference is the hypothesis.
3. Group the lost calls by cause and rank them by EUR lost, one line of evidence per cause with run ids.
4. Pick ONE cause that is general (no buyer name, figure or phrase from a public test), never tried before
   according to the CHANGELOG, and fixable in the prompt, a tool description or a read-only tool. If the human gave a
   hypothesis, use it, but still check it against the transcripts and say if the evidence disagrees.
5. Write the rule as behaviour, never a buyer, budget, persona phrase or price. Prefer a positive instruction ("answer with
   the matching fact, then ask for the decision") to a prohibition: prohibitions make the agent talk about the forbidden
   thing. Never hard-code prices, fees or discount limits; read them from the catalog, `price_quote` and the policy at call time.

## 2. Change one thing
1. Pick the next free version number from the CHANGELOG and `get_workflows` branch list.
2. `create_branch` `coach/vN-<slug>` from `development-branch`, and `coach/eval-own-vN` from `own_tests_branch_id`.
3. Apply the SAME prompt edit to both with `update_prompt` (small `find_replace`/`section_replace`). For the eval branch,
   first make its prompt equal to the deployed prompt (read it with `get_node_schema` on `development-branch`).
   Never change tool names or parameters.
4. `commit_branch` both. Add the variant to `variants` in `coach/config.json`.

## 3. Measure (in parallel, background)
- Launch with the `coach-runner` agent: public tests on `coach/vN-...` and own tests on `coach/eval-own-vN`,
  `rounds` times each. One runner per branch.
- Wait for the runners, then collect with `coach-collector` agents (about 10 tests each), giving branchId, branch_name,
  testIds, useCaseId, `agent_node_id` and the session id.
- Run `python3 coach/decide.py --missing vN`: it prints the exact target_run_ids whose transcript is still missing.
  Give that list (split in batches of about 25) to `coach-collector` agents, telling them to skip the listing steps
  and only call view_run on those ids. Repeat until the list is empty.
- Run `python3 coach/decide.py BASE vN`. If it says `incomplete`, collect again only the tests listed in
  `missing_runs`; launch extra runs only for tests whose runs were lost, never to fish for a better result.
- Runs can sit queued for minutes: list them again before reading, and never score a run that is still running.
- Judge buyer by buyer against the pooled baseline (`pool.py`), not on the total: did the targeted buyers move, did any
  `always` buyer drop, any new penalty, any statement the catalog, a `price_quote` or the company facts do not back.
  A total that moves less than the noise proves nothing, so `decide.py` alone never justifies a merge.

## 4. Decide
- `merge`: tell the human the numbers and wait for an explicit OK, then: `create_pull_request` into
  `development-branch`, `review_pull_request` approve, `merge_pull_request`. Development deploys on merge: confirm with
  `get_deployment_target` that the live commit is the merge commit and `undeployed_commits.total` is 0.
- `ask_human`: present the numbers, the moves per buyer and your recommendation, and wait.
- `discard` / `incomplete` after retries: leave the branch, deploy nothing.
- Never merge a branch matching `never_merge_prefixes`.
- If the pull request conflicts, `preview_rebase` and ask the human which side to keep; two people deploying to
  `development-branch` already cost us a measurement.

Hard rules for any new tool or tool edit: read-only over existing tables, never rename or change the parameters of
`get_catalog`, `price_quote` or `create_order`, and expose a new tool's result fields (`set_tool_call_result_visibility`)
or the agent sees nothing. `price_quote` counts a repeated extra once and applies the policy maximum when `discount_pct`
is empty, so always send it. A discount must state its commitment and the price it returns to before the customer says yes.
The text tests are in English: the agent must always speak English.

## 5. Log
Add a CHANGELOG entry at the top, in the existing format: `## vN · HH:MM · deployed | rolled back | not deployed`,
`made by: coach`, `evidence` (cause and run ids), `change` (exact prompt edit, branch, commit), `result`
(public and own totals before -> after, runs, decision, buyers that moved). Rolled-back changes are logged too.
Update `docs/PLAN.md`. Then tell the human what you would try next.
