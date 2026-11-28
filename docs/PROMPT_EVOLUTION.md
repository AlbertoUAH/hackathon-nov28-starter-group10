# How Pablo's prompt evolved

From the organizers' starter prompt (253 words, "don't ask questions, present our best plan, do whatever it takes") to
the live v15 prompt (1,537 words, needs first, offer from live tools, an explicit objection ladder). Every step
below was a separate HappyRobot branch, measured on the 20 public buyers before merging, except where the text says
otherwise. Results per step are in [`../CHANGELOG.md`](../CHANGELOG.md).

![Prompt length by deployed version](img/prompt_size.svg)

## What reached `development-branch` (the scored version)

```mermaid
gitGraph
    commit id: "starter (org setup)"
    branch coach/v3-e2-close
    commit id: "v3: ask for the yes"
    checkout main
    merge coach/v3-e2-close id: "10:38 PR #1"
    branch coach/v7-offer
    commit id: "v7: offer table + objection order"
    checkout main
    merge coach/v7-offer id: "11:18 PR #2"
    branch coach/v12-policy-fix
    commit id: "v12: 10% cap, 49 EUR plan"
    checkout main
    merge coach/v12-policy-fix id: "13:03 PR #3"
    commit id: "13:25 model gpt-6-luna"
    branch coach/v13-competitor-price
    commit id: "v13: competitor price"
    checkout main
    merge coach/v13-competitor-price id: "13:40 PR #4"
    branch coach/v10-full-tools-haiku
    commit id: "v10-tools: rewrite + 2 tools + haiku"
    checkout main
    merge coach/v10-full-tools-haiku id: "13:54 v10-tools"
    commit id: "v15: competitor facts, calls, close" tag: "14:19 live"
```

`main` in the graph is `development-branch`. Times are UTC (Madrid is UTC+1).

| Version | Merged (UTC) | What changed in the prompt | Measured result (public 20, EUR per round) |
|---|---|---|---|
| v1 starter | – | organizers' baseline, `gpt-5.6-luna` | 5,006 · 8.2 sales |
| v3 "E2" | 10:38 | Phase 2: state plan and price, ask for the decision, `create_order` only after a clear yes, accept a no | 5,006 → 6,415 |
| v7 | 11:18 | Phase 2 rewritten: plan per need, price-objection order (cheaper plan → setup fee → 5/10/15% with terms), short facts | 6,256 → 8,163 · 13.0 sales |
| v12 | 13:03 | policy correction after the market update: "5, then 10 percent, never more"; dropped the 2-line alternative that now cost more | check round only, no penalties |
| (model) | 13:25 | not a prompt change: model `gpt-5.6-luna` → `gpt-6-luna` (commits "changed model to gpt terra", "back to luna") | not measured, not in CHANGELOG |
| v13 | 13:40 | a lower price from another operator is a price objection: no invitation to compare, one reason to stay, then the ladder | deployed without a test round |
| v10-tools | 13:54 | full rewrite, new opening, `find_plan` + `get_policy`, no hard-coded prices or limits, `claude-haiku-5-5` | scorer round 15:00: 7,261 EUR, 12 of 19 sales (not measured by the coach before the deploy) |
| **v15** | **14:19** | competitor answered with our facts first and the policy discount when the rival is cheaper; "calls included" first; setup fee named separately; closing question not repeated; callback instead of hanging up | scorer round 15:30: **8,321 EUR, 13 of 20 sales, 0 penalties** (20 BlueWave buyers, 1 run each, noise about ±1,300) |

Tried and **not** merged (all in `CHANGELOG.md`): facts blocks (v2, v4, E1b, E1c), a "way out" for unknown details
(v5, v9, v11), questions first (v6, v8), counting included lines (v10 "extra lines"), a stricter `setup_waived`
description and dropping the "around 50 euros" sentence (v13-setup, v14). Their lesson is recorded in
[`../.claude/skills/nimbus-diagnose/SKILL.md`](../.claude/skills/nimbus-diagnose/SKILL.md).

![Mean EUR per round by version](img/eur_per_round.svg)

<details><summary>Same data as a table</summary>

| Version | EUR per round | Deployed | Note |
|---|---|---|---|
| v1 | 5,006 | yes | starter |
| v2 | 3,206 | no | facts block |
| v3 | 6,415 | yes | ask for the yes |
| v4 | 5,575 | no | facts |
| v5 | 4,712 | no | facts + way out |
| v6 | 7,309 | no | questions first |
| v7 | 8,163 | yes | offer table |
| v8 | 8,225 | no | opening, inside the noise |
| v9 | 5,950 | no | unknown details |
| v10 "extra lines" | 7,106 | no | included lines |
| v11 | 6,905 | no | buyer decides |
| v14 | 3,196 | no | after 13:45: new catalog, `gpt-6-luna`, 2 rounds |

Round-to-round noise is about ±900 EUR. Bars after 13:45 use the cheaper catalog and are not comparable with the ones
before.
</details>

## Starter vs v15, section by section

The full line diff is in [`diffs/prompt_starter_to_v15.diff`](diffs/prompt_starter_to_v15.diff); what v15 changed on top of v10-tools: [`diffs/prompt_v10_tools_to_v15.diff`](diffs/prompt_v10_tools_to_v15.diff).

```mermaid
flowchart LR
    subgraph S["Starter prompt"]
        S1["Phase 1 · Opening and offer<br/>present our best plan straight away<br/>'around 50 euros'"]
        S2["Phase 2 · Objections and closing<br/>'do whatever it takes'<br/>'let them decide in their own time'"]
    end
    subgraph V["v15 prompt"]
        V0["Style: English, 2 short sentences,<br/>one question, answer first"]
        V1["1 · Opening and needs<br/>needs + budget in ≤2 turns"]
        V2["2 · The offer<br/>find_plan → price_quote → one plan"]
        V3["3 · Price objections<br/>cheaper plan → setup fee → get_policy discount<br/>+ competitor paragraph"]
        V4["4 · Answering questions<br/>fact list, no made-up details"]
        V5["5 · Closing<br/>clear yes, one create_order, last quote"]
    end
    S1 -.rewritten.-> V0 & V1 & V2
    S2 -.rewritten.-> V3 & V4 & V5
```

| Topic | Starter | v15 |
|---|---|---|
| Turn length | "explain all its benefits in detail" | "two short sentences, with at most one question" (buyers hang up after 3 sentences in a row) |
| First turn | introduce Nimbus and why you call | opening also asks "do you need fiber, mobile lines, or both?" |
| Needs | "don't waste their time with questions" | needs and budget first, in at most two turns; never ask twice |
| Price | "around 50 euros a month" | "Never say a price that did not come from price_quote" |
| Choosing the plan | "present our best plan" | `find_plan` returns the cheapest plan that covers everything; never add lines or extras not asked for |
| Discounts | "do whatever it takes … best possible price" | last step only, after a cheaper plan and the setup fee; cap and steps from `get_policy`; commitment and month-13 price stated in the same sentence |
| Competitor | – | do not criticise or guess; ask once what their offer includes; say what ours gives for certain; never match a price `price_quote` does not give |
| Unknown details | – | one short clause, closest true fact, "no commitment at list price", ask for the decision; never invent, never send them elsewhere |
| Not interested | "always try to leave with a sale" | one question, then thank and end; "never sell something a customer does not need" |
| Closing | "don't pressure them for a yes" | ask directly; `create_order` only after a clear, unconditional yes, once, with the last quote's values |
| Model | `gpt-5.6-luna` | `claude-haiku-5-5` |

## The live prompt, by section

| Section | Main rules |
|---|---|
| Header | Pablo, Nimbus, 100% fiber, 48 h installation; always English; two short sentences, one question; answer first; speak in the same turn as a tool call |
| 1 · Opening and needs | the opening already asks the need; collect needs and budget in ≤2 turns; if not interested ask one question then end politely |
| 2 · The offer | `find_plan` once → first option that covers everything → `price_quote` (discount 0, setup not waived) → one plan, one sentence, ask for the decision; `get_catalog` only as fallback |
| 3 · Price objections | ask the limit; if already below what they pay, say so; ladder: cheaper option → waive setup if that is the problem → smallest discount step from `get_policy` with 12-month commitment and month-13 price; competitor paragraph |
| 4 · Answering questions | fact list (total price, price rises, commitment, what is included, calls, installation, number portability, WiFi mesh, TV, who the plan is for); `get_policy` for other conditions; how to handle a detail nobody has; "You are Nimbus" |
| 5 · Closing | the clear-yes rule, one `create_order` with the last quote, confirm and end |

Read it in full: [`../happyrobot/workflow/prompt.md`](../happyrobot/workflow/prompt.md). The prompt live just before
it (v13) is kept for comparison in
[`../happyrobot/prompts/v13_competitor_price.md`](../happyrobot/prompts/v13_competitor_price.md).
