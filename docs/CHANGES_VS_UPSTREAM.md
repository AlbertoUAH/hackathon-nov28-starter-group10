# What Team 10 changed with respect to the original starter

**Upstream:** [happyrobot-ai/hackathon-nov28-starter](https://github.com/happyrobot-ai/hackathon-nov28-starter). Its four
commits (`1ec55e2` … `2a4259d`, Pedro Latasa, 25–27 Nov) are the root of this repository's history, so every comparison
below is `git diff 2a4259d HEAD` plus, for the agent itself, a comparison of the HappyRobot workflow against the
organizers' setup commit `01a21eb1-beaf` ("Org setup: Twin SQL restored, tool results exposed, northstar, 20 public
tests").

There are two products here, and both changed:

```mermaid
flowchart LR
    subgraph UP["Upstream starter"]
        U1["README.md<br/>challenge brief"]
        U2["CHANGELOG.md<br/>empty template"]
        U3["coach/CLAUDE.md<br/>coach instructions to adapt"]
        U4["HappyRobot workflow<br/>3 tools · 253-word prompt · gpt-5.6-luna"]
    end
    subgraph T10["Team 10"]
        R1["README.md · rewritten:<br/>our changes, tools, prompts, run"]
        R2["CHANGELOG.md · 15+ entries"]
        R3["CLAUDE.md (root) + coach/ code, tests, skills, agents"]
        R4["HappyRobot workflow v15<br/>5 tools · 1,537-word prompt · claude-haiku-5-5<br/>exported to happyrobot/"]
    end
    U1 --> R1
    U2 --> R2
    U3 --> R3
    U4 --> R4
```

## 1. The sales agent (HappyRobot)

| Part | Starter | Now (v15, live) | Where |
|---|---|---|---|
| Nodes | 9 | 13 | [`happyrobot/workflow/nodes.json`](../happyrobot/workflow/nodes.json) |
| Prompt | 253 words, 2 phases | 1,537 words, style rules + 5 sections | [`happyrobot/workflow/prompt.md`](../happyrobot/workflow/prompt.md), [diff](diffs/prompt_starter_to_v15.diff) |
| Opening message | introduce Nimbus and why you call | same, plus "do you need fiber, mobile lines, or both?" | [`happyrobot/workflow/agent.json`](../happyrobot/workflow/agent.json) |
| Model | `gpt-5.6-luna` | `claude-haiku-5-5` | same |
| Tools | `get_catalog`, `price_quote`, `create_order` | the same three, unchanged, **plus `find_plan` and `get_policy`** | [`happyrobot/tools/`](../happyrobot/tools/), [`docs/TOOLS.md`](TOOLS.md) |
| Twin queries | Read catalog, Compute quote, Write order | the same three, unchanged, **plus Find plan and Read policy** | [`happyrobot/twin/sql/`](../happyrobot/twin/sql/) |
| Voice / language | Pablo HR, English | unchanged | `agent.json` |
| Main path | web call → agent → prompt | unchanged (rule 1) | – |

Verified with `compare_commits` between the organizers' setup commit and the branch head: the only changes are
*Prompt modified* and *find_plan, Find plan, get_policy, Read policy added*.

How it got there, step by step, with the measured effect of each step: [`PROMPT_EVOLUTION.md`](PROMPT_EVOLUTION.md).

## 2. The repository

`git diff --shortstat 2a4259d HEAD` before the documentation commit: 140 files changed, 139 added, 1 modified (CHANGELOG).

| Path | Status | What it is |
|---|---|---|
| `README.md` | **rewritten** | the organizers' brief replaced by ours: the challenge in brief, what changed vs the starter (new tools, prompt changes, charts), the coach, how to run it, repository map. The original is `git show 2a4259d:README.md` |
| `coach/CLAUDE.md` | unchanged | the organizers' coach template; our adapted version is the root `CLAUDE.md` |
| `CHANGELOG.md` | **modified** | filled in: every deployed or rolled-back change, with evidence and result (judges read it) |
| `CLAUDE.md` | added | project instructions for Claude Code: context, scoring, HappyRobot ids, change flow, hard rules, schedule |
| `coach/` | added | the coach as code: `score.py` (values a run like the scorer), `decide.py` (merge / discard / ask), `extract.py` and `transcripts.py` (read raw MCP output), `sync_rules.py` (checks rules vs the Twin), `rules.json`, `config.json`, 5 test files (57 tests) |
| `coach/runs/`, `coach/traces/` | added | scored runs per variant and readable transcripts of lost calls, the evidence behind each CHANGELOG entry |
| `.claude/commands/coach.md` | added | `/coach`: one full iteration (preflight → diagnose → change one thing → measure → decide → log) |
| `.claude/skills/` | added | `nimbus-diagnose`, `nimbus-propose`, `nimbus-sync-rules` |
| `.claude/agents/` | added | `coach-runner` (launches test runs) and `coach-collector` (fetches graded runs), both on Haiku |
| `.claude/workflows/` | added | `coach-measure.js` |
| `tests/adversarial/` | added | 16 own buyer personas (10 train, 6 holdout) and their HappyRobot test ids |
| `state/` | added | prompt snapshots (`state/prompts/`) and raw run results of the first rounds |
| `reports/` | added | baseline report, losses ranked by cost and ease, recommended sales skills, per-version result sheets |
| `docs/` | added | `PLAN.md`, `constitution.md`, `concepts_brief.md`, and this documentation set |
| `happyrobot/` | added | the export of the live agent described in section 1 |

## 3. The coach loop (what the judges score at 25%)

```mermaid
flowchart TD
    S["/coach"] --> P0["Preflight<br/>org check · deployment == branch head<br/>nimbus-sync-rules: rules.json and prompt vs Twin"]
    P0 --> D["nimbus-diagnose<br/>read lost calls · group by cause · rank by EUR"]
    D --> PR["nimbus-propose<br/>one general change · 8 guardrails"]
    PR --> B["HappyRobot branch coach/vN-…<br/>update_prompt · commit"]
    B --> M["coach-runner: 20 public + 16 own tests × 3<br/>coach-collector: graded runs + transcripts"]
    M --> DEC{"decide.py"}
    DEC -->|merge| MG["PR → merge → deploy same step"]
    DEC -->|discard| RB["leave branch"]
    DEC -->|ask_human| H["human decides"]
    MG & RB & H --> L["CHANGELOG.md entry"]
    L --> S
```

## 4. Known issues at export time

| Issue | Effect | Status |
|---|---|---|
| `price_quote` applies the maximum discount when `discount_pct` is omitted (`COALESCE` in `compute_quote.sql`) | the order no longer matches the last quote and is worth 0 (2 of 12 orders in the v14 rounds) | v10-tools prompt always sends `discount_pct 0`; the tool itself cannot be changed (rule 2) |
| `orders` has no branch or run column | KPIs mix all branches | documented in [`KPIS.md`](KPIS.md) |
| Model changed at 13:25 UTC without a CHANGELOG entry (`gpt-5.6-luna` → `gpt-6-luna`), then to `claude-haiku-5-5` with v10-tools | results before and after are not comparable | recorded here and in `happyrobot/workflow/agent.json` |
| v10-tools (13:54 UTC) and v15 (14:19 UTC) were deployed before the coach measured them | the only numbers are the scorer rounds (7,261 and 8,321 EUR, 1 run per buyer, noise about ±1,300) | both have a CHANGELOG entry now; the coach's own evidence is in its author's session |
| Opening message not readable with the team's MCP permissions | exported from a real call instead | `happyrobot/workflow/agent.json` |
