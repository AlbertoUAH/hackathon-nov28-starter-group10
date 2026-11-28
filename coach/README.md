# Coach · Team 10

A Claude Code coach that improves the Nimbus sales agent on HappyRobot: it reads lost calls, changes one thing in the
prompt, measures it on the public buyers and on 16 own buyers it never trains on, and lets code decide.
Rules: [`docs/constitution.md`](../docs/constitution.md). Log of every change: [`CHANGELOG.md`](../CHANGELOG.md).

## Run it

Requirements: Claude Code with the HappyRobot MCP connected (`claude mcp add --transport http happyrobot
https://mcp.platform.eu.happyrobot.ai/prisma/mcp`, then `/mcp` to sign in) and Python 3.10+.

```
/coach                          # one full iteration: diagnose, change one thing, measure, decide, log
/coach "count the lines a plan already includes before adding extras"   # test a given hypothesis
/coach decide v7 v10            # only score and decide between two measured variants
```

The coach asks a human before any merge. Merging into `development-branch` deploys automatically.

Measuring can also run as a dynamic workflow, in the background and resumable:
`/coach-measure` with args `{"variant": "v11", "base": "v7", "session": "<authoring_session_id>"}`
(script in `.claude/workflows/coach-measure.js`). It only launches, collects and scores; it never merges or deploys.

## How it works

| Step | Who | What |
|---|---|---|
| Diagnose | Claude (main model) | Reads lost calls rendered by `transcripts.py`, picks one general cause |
| Change | Claude | Edits the prompt on `coach/vN-*` and on `coach/eval-own-vN` (own buyers), commits |
| Launch | `coach-runner` (Haiku) | Starts 3 rounds of every buyer on both branches |
| Collect | `coach-collector` (Haiku) | Calls the MCP read tools; copies nothing |
| Score and decide | `decide.py` (code) | Reads the raw MCP responses from the agents' logs, values every run, applies the rule |
| Deploy | Claude, after a human OK | Pull request, approve, merge, check the live commit |
| Log | Claude | CHANGELOG entry with evidence, exact change and result |

No model transcribes a number: `extract.py` parses the tool responses straight from the subagent logs, including
the ones saved to `tool-results` files when they are large.

## Decision rule (`decide.py`)

- Public buyers decide: merge if the mean per round rises by 1300 EUR or more (the noise we measured between rounds),
  no buyer that sold 3/3 falls to 1/3 or less, and no new discount penalties. A smaller gain asks a human.
- Own buyers (`tests/adversarial/`, 10 train and 6 holdout) can only hold a merge back if they drop.
- A sale counts as the official scorer describes: one `create_order`, the Northstar graded `passed`, price equal to
  the last `price_quote` and the catalog, plan covering the buyer's needs, within budget. Value is 12 x the monthly fee
  plus the setup fee unless waived; a discount over 15% costs -200.

## Files

| File | Purpose |
|---|---|
| `config.json` | Org, branch, node and test ids; measured variants |
| `rules.json` | Catalog, policy and each buyer's needs and budget |
| `score.py` | Values a run in EUR and compares two sets of runs |
| `extract.py` | Turns MCP responses in agent logs into runs for `score.py` |
| `decide.py` | Base vs candidate on public and own buyers; prints the verdict |
| `sync_rules.py` | Checks `rules.json` and the deployed prompt against the Twin's catalog, extras and discount cap (skill `nimbus-sync-rules`) |
| `transcripts.py` | Renders calls as readable dialogue for diagnosis |
| `pool.py` | Pools every run of a buyer across versions and classifies it: always sells, never sells, swings |
| `../docs/evaluador.md` | How the deterministic evaluator works, step by step (in Spanish) |
| `traces/`, `runs/` | Rendered calls and run snapshots behind each CHANGELOG entry |
| `../.claude/commands/coach.md` | The loop, as a slash command |
| `../.claude/agents/` | The Haiku runner and collector, with only the tools they need |
| `../.claude/skills/` | `nimbus-diagnose` and `nimbus-propose`: how to find the cause and write the change, with what we learned |

Tests: `cd coach && python3 -m unittest`.
