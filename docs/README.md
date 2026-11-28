# Team 10 · documentation

Claude Community × HappyRobot hackathon, Madrid, 28 Nov 2026. We built a **coach** (Claude Code + skills + scripts)
that improves **Pablo**, Nimbus Telecom's sales agent in HappyRobot, by reading lost calls, changing one thing at a
time, measuring it on simulated buyers and logging every decision. The root [`README.md`](../README.md) now
summarizes our work; the organizers' original text is in the starter repo and in this history (`git show 2a4259d:README.md`). Everything we added is described here in detail.

## Start here

| If you want to… | Read |
|---|---|
| see what we changed with respect to the original starter | [CHANGES_VS_UPSTREAM.md](CHANGES_VS_UPSTREAM.md) |
| read the live agent: prompt, opening, model, tools, SQL | [../happyrobot/README.md](../happyrobot/README.md) |
| understand the two new tools and the `price_quote` trap | [TOOLS.md](TOOLS.md) |
| follow how the prompt evolved and what each step earned | [PROMPT_EVOLUTION.md](PROMPT_EVOLUTION.md) |
| see every coach decision with its evidence | [../CHANGELOG.md](../CHANGELOG.md) |
| run the coach | [../coach/README.md](../coach/README.md) and `/coach` in [../.claude/commands/coach.md](../.claude/commands/coach.md) |
| know what the HappyRobot KPIs measure | [KPIS.md](KPIS.md) |

## The system in one picture

```mermaid
flowchart LR
    subgraph CC["Claude Code (this repo)"]
        CMD["/coach command"] --> SK["skills<br/>nimbus-sync-rules<br/>nimbus-diagnose<br/>nimbus-propose"]
        CMD --> AGT["subagents (Haiku)<br/>coach-runner<br/>coach-collector"]
        CMD --> PY["coach/*.py<br/>score · decide · extract · sync_rules"]
        PY --> LOG["CHANGELOG.md"]
    end
    subgraph HR["HappyRobot (org Team 10)"]
        BR["branches coach/vN-…"] --> DEV["development-branch<br/>deployed & scored"]
        TST["20 public + 16 own<br/>simulated buyers"]
        TW[("Twin<br/>catalog · policy · orders")]
        DEV --> PABLO["Pablo<br/>prompt + 5 tools"]
        PABLO --> TW
    end
    SK -- "HappyRobot MCP:<br/>update_prompt, commit, PR, deploy" --> BR
    AGT -- "run tests, read runs" --> TST
    TST --> PABLO
```

## Results so far

![Mean EUR per round by version](img/eur_per_round.svg)

After the update the deployed versions sold, per scorer round of 20 buyers (1 run each): v13 5,356 EUR, v10-tools 7,261 EUR, **v15 8,321 EUR** (13 of 20 sales, 0 penalties).

![EUR sold per scorer round](img/scorer_rounds.svg)

The coach took the agent from 5,006 to 8,163 EUR per round on the public buyers before the 13:45 market update (v1 →
v3 → v7), and discarded ten changes that did not beat the noise (v2, E1b, v4, v5, E1c, v6, v8, v9, v10, v11). After 13:45 the catalog got cheaper and the rules
changed, so later numbers start a new scale. Details and the table behind the chart: [PROMPT_EVOLUTION.md](PROMPT_EVOLUTION.md).

## Files in this folder

| File | Content |
|---|---|
| `CHANGES_VS_UPSTREAM.md` | repository and agent diff against the starter, the coach loop, known issues |
| `PROMPT_EVOLUTION.md` | timeline of merges, section-by-section comparison, results chart |
| `TOOLS.md` | the five tools, the `find_plan` algorithm, the default-discount trap |
| `KPIS.md` | the eleven KPIs created in HappyRobot and their limits |
| `diffs/prompt_starter_to_v15.diff`, `diffs/prompt_v10_tools_to_v15.diff` | unified diffs: starter prompt vs the live v15 prompt, and v10-tools vs v15 |
| `img/` | the charts (SVG) and `make_charts.py` to regenerate them |
| `PLAN.md`, `constitution.md`, `concepts_brief.md` | the team's plan for the day, the coach's rules, early design notes |
