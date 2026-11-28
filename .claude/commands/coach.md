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
6. Run the `nimbus-sync-rules` skill. If `coach/sync_rules.py` reports anything, or the deployed model id is not the
   one in the newest CHANGELOG entry, stop and tell the human before measuring: scores on stale rules are noise.

## 1. Diagnose (skip if the argument is `decide` or `measure`)
Use the `nimbus-diagnose` skill for this step and `nimbus-propose` for step 2.
1. Render the lost calls of the deployed variant: `python3 coach/transcripts.py coach/traces TESTS BRANCH <logs>`,
   with the subagent logs under `~/.claude*/projects/*hackathon-nov28*/*/subagents/agent-*.jsonl`.
2. Read the lost calls. Group them by cause, rank causes by EUR lost. One line of evidence per cause, with run ids.
3. Pick ONE cause that is general (no buyer name, figure or phrase from a public test), never tried before
   according to the CHANGELOG, and fixable in the prompt or a tool description. If the human gave a hypothesis, use it,
   but still check it against the transcripts and say if the evidence disagrees.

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

## 4. Decide
- `merge`: tell the human the numbers and wait for an explicit OK, then: `create_pull_request` into
  `development-branch`, `review_pull_request` approve, `merge_pull_request`. Development deploys on merge: confirm with
  `get_deployment_target` that the live commit is the merge commit and `undeployed_commits.total` is 0.
- `ask_human`: present the numbers, the moves per buyer and your recommendation, and wait.
- `discard` / `incomplete` after retries: leave the branch, deploy nothing.
- Never merge a branch matching `never_merge_prefixes`.

## 5. Log
Add a CHANGELOG entry at the top, in the existing format: `## vN · HH:MM · deployed | rolled back | not deployed`,
`made by: coach`, `evidence` (cause and run ids), `change` (exact prompt edit, branch, commit), `result`
(public and own totals before -> after, runs, decision, buyers that moved). Rolled-back changes are logged too.
Update `docs/PLAN.md`. Then tell the human what you would try next.
