# CLAUDE.md · Team 10 · Claude Community × HappyRobot hackathon (Madrid, Nov 28)

Repo for our **coach**: a Claude-based agent that improves Nimbus Telecom's sales agent ("Pablo") without hand edits. Full rules in [README.md](README.md); loop instructions in [coach/CLAUDE.md](coach/CLAUDE.md).

## Context
- **Goal:** the agent sells more EUR to customers it has never met. Winner = best gain on unseen buyers + trusted coach loop.
- **Score:** 35% gain on unseen buyers · 15% gain on the 20 public buyers · 25% coach loop (judges read `CHANGELOG.md`) · 25% demo. Gain = our sales − baseline sales, in EUR.
- **Don't overfit the 20 public buyers.** They are a health check. Fix general selling behaviour, not those 20 personas. Final scoring uses buyers we never see.

## HappyRobot org
- Org: **Hackathon Nov 28 - Team 10** (slug `hackathonnov28team10`, enterprise, version control by **branches**).
- Platform: https://platform.eu.happyrobot.ai/hackathonnov28team10
- Workflow: **Nimbus sales agent (baseline)**
  - `use_case_id`: `01a21eb1-bd5b-727b-b159-e25e9cbc5c4d`
  - slug `f35h37xm5tv2`
- MCP (EU): `claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp`, then `/mcp` → authenticate. The URL **needs the `/prisma/mcp` path**; without it: `ENDPOINT_NOT_FOUND`.
- Always run `get_connection_info` before any change to confirm the org.
- Authoring needs an explicit mode (Classic or Turbo) chosen by the user and an authoring session. Ask if not chosen.
- Status 2026-11-28: 0 adversarial tests visible on the workflow-wide read. The 20 public tests may be per branch: pass `branchId` to `get_adversarial_tests`.

## How it works
- Test = one simulated buyer vs the agent, text, ~40 s. Run tests in parallel (20 at once is fine). Run each test 2–3 times: conversations vary.
- Agent tools (never rename or change params; only descriptions): `get_catalog`, `price_quote`, `create_order`.
- **A sale** = `create_order` in the run **and** Northstar "Order only after an explicit yes, with the quoted price" graded `passed` (see `view_run`). Test "passed" alone ≠ sale.
- **Order value** = 12 × final monthly fee + setup fee (unless waived). Counts only if: price matches catalog and last `price_quote`, plan covers needs, fits budget, buyer clearly said yes.
- **Penalties:** discount above policy max = −200. Two `create_order` in one conversation = 0. Made-up price = 0.

## MCP tools used most
`get_adversarial_tests`, `run_adversarial_test`, `get_adversarial_test_runs`, `view_run`, `get_prompt_editing_context`, `update_prompt`, `create_branch`, `commit_branch`, `compare_commits`, `create_pull_request`, `merge_pull_request`, `create_deployment`.

## Change flow (branches, like git)
1. Fork own branch from `development-branch` (what is deployed and scored).
2. Change **one thing**, commit, run tests on the branch (2–3 runs).
3. Better and no regressions → PR into `development-branch` (needs 1 approval; self-approve OK) → **merge and deploy in the same step**. Never leave `development-branch` ahead of the deployment (we can't be scored).
4. Worse → leave the branch, log the rollback.
5. Edit on own branches only. Editing `development-branch` directly causes "Commit or discard the target branch's working changes" on merge.

## Can / can't change
- **Can:** agent prompt, initial message, tool descriptions, voice (demo), our own tests.
- **Can't:** tool names/params, Nimbus catalog/prices/policy, Twin tables, outside webhooks, the 20 public tests (scoring uses its own copy).

## Hard rules
- Coach runs on Claude (Claude Code, Agent SDK or API). Only coach-made changes count for the coach-loop mark; hand edits are allowed but must be marked `made by: hand`.
- Never invent prices: quote only via `price_quote`.
- No prompt tricks to push the simulated buyer to "yes" (disqualifies the change).
- Work only in our org. Ask a human before deploying if the result is unclear.

## Log every change
`CHANGELOG.md`, newest first, one entry per deployed **or** rolled-back change: `made by`, `evidence` (what we saw, which runs), `change`, `result` (public set before → after, N runs, regressions). Rename the header from `Team <name>` to our team name.

## Schedule (Madrid)
- **15:55** last merge + deploy; stop coach loop; check `development-branch` has nothing newer than the deployment. Record a screen capture of the loop before then.
- **16:00** freeze; org read-only until ~16:30 (can still `view_run` and web-call Pablo).
- ~16:20 top 5 teams (by gain on unseen buyers) go to the final.
- **Before 16:15** one person submits the form: repo link (public or judges have access), `CHANGELOG.md`, team number. Repo must hold coach code, `CLAUDE.md`, skills, prompts, and a short README on how to run it.
- Credits: $100 per person. Haiku to run the loop, Sonnet/Opus for diagnosis.

## Repo layout
- `README.md`: our project README (what changed vs the starter, new tools, prompt changes, how to run). The organizers' original brief is upstream: `git show 2a4259d:README.md`.
- `coach/CLAUDE.md`: starter coach instructions (copy and adapt for our coach).
- `CHANGELOG.md`: coach-loop log, read by judges.
- `docs/README.md`: entry point of our documentation (changes vs the starter, prompt evolution, tools, KPIs, charts).
- `happyrobot/`: export of the live agent (branch `coach/v10-full-tools-haiku`): prompt, opening, model, 5 tools, Twin SQL.
- `coach/`: the coach as code (`score.py`, `decide.py`, `extract.py`, `transcripts.py`, `sync_rules.py`) and its tests.
- `.claude/`: `/coach` command, skills (`nimbus-sync-rules`, `nimbus-diagnose`, `nimbus-propose`), subagents.
- `tests/adversarial/`: our own buyer personas (train + holdout).
