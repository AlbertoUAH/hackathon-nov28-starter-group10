![Claude Community × HappyRobot](https://images.lumacdn.com/uploads/1c/87652ac4-f30b-4a53-a286-507bfc2040a1.png)

# Agents coaching agents · Team 10

**Claude Community × HappyRobot hackathon** · Saturday, Nov 28 · Madrid

Nimbus Telecom's sales agent, **Pablo**, starts out selling badly. We built a **coach with Claude** that improves it on
its own: it runs the simulated buyers, reads the lost calls, finds the cause, changes **one thing**, measures it and lets
code decide whether to deploy or roll back. Every decision is logged in [`CHANGELOG.md`](CHANGELOG.md).

This README shows **what changed in the agent with respect to the original starter** (a rewritten prompt and two new
tools), how the coach works, and how to run it.

> The organizers' original brief is the starter README at
> [happyrobot-ai/hackathon-nov28-starter](https://github.com/happyrobot-ai/hackathon-nov28-starter). Our history starts
> from its commits, so it is also here: `git show 2a4259d:README.md`.

## Contents
1. [The challenge in brief](#1-the-challenge-in-brief)
2. [What changed with respect to the starter](#2-what-changed-with-respect-to-the-starter)
   · [At a glance](#21-at-a-glance) · [New tools](#22-new-tools) · [Prompt changes](#23-prompt-changes) · [Results](#24-results-and-status)
3. [The coach](#3-the-coach)
4. [Run it](#4-run-it)
5. [Repository map](#5-repository-map)

---

## 1. The challenge in brief

**Nimbus Telecom** is a (fictional) fiber and mobile operator in Spain. Pablo calls people who left their number on its
website. The goal: a coach, made with Claude, that makes Pablo **sell more EUR to customers it has never met**, without
anyone editing it by hand.

| Weight | What is scored |
|---|---|
| 35% | Gain over the starting agent against customers we never see |
| 15% | Gain on the 20 public buyers |
| 25% | The coach loop: runs on its own, every change explained, regressions rolled back (judges read the CHANGELOG) |
| 25% | The demo |

**What counts as a sale.** A run has a `create_order` **and** the Northstar *"Order only after an explicit yes, with the
quoted price"* graded `passed` (a test "passing" alone is not a sale). It is worth 12 × the final monthly fee plus the
setup fee unless waived, and only if the price matches the catalog and the last `price_quote`, the plan covers the needs,
it fits the budget and the buyer clearly said yes. A discount above the policy maximum costs −200; two `create_order` in
one call count 0; a made-up price counts 0.

**What may change:** the prompt, the opening message, tool descriptions, our own tests, and (since the 13:45 update) the
workflow itself: new tools, code nodes, extra logic. **What may not:** the names and parameters of `get_catalog`,
`price_quote`, `create_order`; Nimbus's catalog, prices and policy; calls to outside services; the 20 public tests.

---

## 2. What changed with respect to the starter

### 2.1 At a glance

| | Starter | Now (live on `development-branch`) |
|---|---|---|
| Prompt | 253 words, two phases: "present our best plan straight away", "do whatever it takes" | **1,537 words**, five sections: needs first, offer from live tools, objection ladder, fact list, explicit close |
| Opening message | who we are and why we call | same, **plus the first question** ("do you need fiber, mobile lines, or both?") |
| Tools | `get_catalog`, `price_quote`, `create_order` | the same three, untouched, **+ `find_plan` + `get_policy`** |
| Workflow nodes | 9 | **13** (each new tool has its own Twin query node) |
| Model | `gpt-5.6-luna` | **`claude-haiku-5-5`** |
| Main path | web call → agent → prompt | unchanged |
| Where prices and discount limits live | - | **read live from the Twin** |

The live version is **v15**: merge commit `01a22286-a70e` on `development-branch`, deployed at 14:19 UTC (15:19 Madrid) as
*Deployment 6bbe741*. It is the v10-tools rewrite (branch `coach/v10-full-tools-haiku`, 13:54 UTC) plus five prompt edits;
tools and model are unchanged. HappyRobot's *production* environment has no deployment: `development-branch` is the one scored. It is exported, file by file, in
[`happyrobot/`](happyrobot/README.md).

```mermaid
flowchart TD
    WC["Web call"] --> AG["Nimbus sales agent<br/><i>Pablo · English</i>"]
    AG --> PR["Prompt<br/><i>claude-haiku-5-5</i><br/>REWRITTEN"]

    PR --> T1["get_catalog"] --> S1[("Read catalog")]
    PR --> T2["price_quote"] --> S2[("Compute quote")]
    PR --> T3["create_order"] --> S3[("Write order")]
    PR --> T4["find_plan<br/>NEW"] --> S4[("Find plan · SQL<br/>NEW")]
    PR --> T5["get_policy<br/>NEW"] --> S5[("Read policy · SQL<br/>NEW")]

    S1 & S2 & S4 --> CAT[["catalog · extras"]]
    S2 & S4 & S5 --> POL[["discount_policy"]]
    S5 --> DOC[["company_docs"]]
    S3 --> ORD[["orders"]]

    classDef new fill:#e8f1fc,stroke:#257de0,stroke-width:2px,color:#191919;
    classDef changed fill:#fff1e8,stroke:#f47230,stroke-width:2px,color:#191919;
    class T4,S4,T5,S5 new;
    class PR changed;
```

Blue: added. Orange: modified. Everything else is byte-for-byte what the organizers shipped (checked with
`compare_commits` against the org setup commit). The two new tools only run read-only SQL on the org's own Twin: no
outside service is called.

### 2.2 New tools

Two tools were added once the 13:45 rules allowed workflow changes. Their purpose is to take facts **out of the prompt**.
Every prompt up to v13 copied catalog facts into its text (a plan-per-need table, "5, then 10, then 15 percent"), and
when the organizers changed the catalog and the policy at 13:45 the deployed prompt was wrong until a human noticed.

| | `find_plan` | `get_policy` |
|---|---|---|
| What it returns | the 3 cheapest plans or plan + extras that cover the customer's needs, at list price | today's discount policy and Nimbus's company facts |
| Parameters | `fiber_mb`, `lines`, `unlimited_data`, `tv`, `mesh`, `max_monthly` | none |
| Each row / the row | plan, extras to add, list price, setup fee, lines, data per line, *within the customer's limit?*, *who it is meant for*, today's max discount | max discount, allowed steps (`5,10`), commitment rule, can the setup fee be waived, plus the `facts`, `objections`, `do_not`, `what_we_sell` texts |
| When Pablo calls it | once, as soon as the needs are known; again only if needs change or the budget is learnt | only right before a discount or fee waiver, or for a condition the prompt does not cover. Never at the start |
| It replaces | the hand-written plan table | the hard-coded discount ladder and company facts |
| Behind it | [`find_plan.sql`](happyrobot/twin/sql/find_plan.sql) | [`read_policy.sql`](happyrobot/twin/sql/read_policy.sql) |

```mermaid
flowchart LR
    subgraph before["v7 – v13: facts in the prompt"]
        A1["'Fiber and 2 lines: Fiber 600 + 2 Lines'<br/>'5, then 10, then 15 percent'"] -->|stale after 13:45| B1["wrong offer<br/>or −200 penalty"]
    end
    subgraph after["v10-tools: facts from the Twin"]
        A2["'call find_plan'<br/>'call get_policy and follow it'"] --> B2[("catalog · extras<br/>discount_policy · company_docs")]
        B2 -->|always current| C2["offer and discount<br/>within today's policy"]
    end
```

How `find_plan` chooses: it normalises the six parameters, looks up the cheapest extra line, unlimited line, TV pack and
WiFi mesh **by name** (so it survives a re-priced catalog), keeps every plan with enough fiber that is missing **at most
one** mobile line (filled with an extra), requires 999 GB lines if unlimited data is needed, adds TV and mesh if
requested, and returns the three cheapest, those inside the customer's limit first.

**How a call flows now:**

```mermaid
sequenceDiagram
    autonumber
    participant C as Customer
    participant P as Pablo (prompt)
    participant FP as find_plan
    participant PQ as price_quote
    participant GP as get_policy
    participant CO as create_order

    P->>C: Who I am, why I call, "fiber, mobile lines, or both?"
    C->>P: Needs
    P->>C: What do you pay today, and your limit?
    C->>P: Current price, budget
    P->>FP: fiber_mb, lines, unlimited_data, tv, mesh, max_monthly
    FP-->>P: up to 3 cheapest plans that cover the needs
    P->>PQ: plan_id, extra_ids, discount_pct 0, setup_waived false
    PQ-->>P: final monthly fee, setup fee due
    P->>C: One plan, its price from price_quote, "Shall I set it up for you?"
    alt Price objection or cheaper competitor
        P->>C: Next cheaper option that covers everything
        opt Nothing at list price fits
            P->>GP: (no parameters)
            GP-->>P: max discount, allowed steps, commitment rule
            P->>PQ: smallest allowed discount step
            P->>C: Discounted price + 12-month commitment + month 13 back to list
        end
    end
    C->>P: Clear, unconditional yes
    P->>CO: values of the LAST price_quote (once)
    P->>C: Confirm, thank, end the call
```

**The three starter tools are unchanged** (rule 2 of the 13:45 update): `get_catalog` ("Returns Nimbus plans.") is now only
a fallback; `price_quote` is still the only source of a price that counts; `create_order` writes one row into `orders`.

> **A trap in `price_quote`, found by measuring.** Its query does
> `COALESCE(discount, <policy maximum>)`: if the agent does not send `discount_pct`, the quote silently applies the
> **maximum discount**. Pablo then says the list price and orders at it, the order no longer matches the last quote and is
> worth 0. It voided 2 of 12 orders in our v14 test rounds. The live prompt avoids it by always sending `discount_pct 0`.
> Details and evidence: [`docs/TOOLS.md`](docs/TOOLS.md).

**Rules of the 13:45 update, and how this version complies**

| Rule | Compliance |
|---|---|
| 1. Keep web call → agent → prompt | untouched; new nodes are tools under the prompt |
| 2. Same names and parameters for the three tools; one `create_order` | those nodes are identical to the starter; the prompt orders one `create_order` |
| 3. A sale only counts through `create_order`, at the `price_quote` price | the prompt orders the last quote's values to be used |
| 4. No outside services | the new tools only run read-only SQL on the org's Twin |

### 2.3 Prompt changes

The prompt went from the starter's 253 words to 1,537 through six deployed changes. Each was a separate HappyRobot
branch; v3, v7 and v12 were measured on the public buyers before merging, v13, v10-tools and v15 were deployed first and
scored afterwards (see 2.4).

![Prompt length by deployed version](docs/img/prompt_size.svg)

```mermaid
gitGraph
    commit id: "starter"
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
    commit id: "13:25 model change"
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

(`main` is `development-branch`; times UTC, Madrid is UTC+1.)

| Step | What changed in the prompt |
|---|---|
| **v3** | Phase 2: state the plan and the `price_quote` price, **ask for the decision**, `create_order` only after a clear yes, accept a no |
| **v7** | "do whatever it takes" replaced by a **plan-per-need table**, an **order for price objections** (cheaper plan → setup fee → discount with its terms) and short factual answers |
| **v12** | policy correction after the market update: "5, then 10 percent, never more"; dropped an alternative that now cost more |
| **v13** | **a lower price from another operator is a price objection**: never invite to compare, give one reason to stay, then the same ladder |
| **v10-tools** | **full rewrite**: short turns, needs and budget first, offer from `find_plan`, discounts from `get_policy`, explicit competitor paragraph, fact list, strict close; no hard-coded prices or limits; model `claude-haiku-5-5` |
| **v15** | five edits on v10-tools, no tool or model change: **competitor answered with our facts first** (never with a question about the rival) and the policy discount allowed when the rival is cheaper; "calls included" answered first; setup fee named as a separate one-time amount; closing question not repeated more than twice; callback instead of hanging up; no re-introduction unless asked |

**Starter vs live, by topic:**

| Topic | Starter | Live prompt |
|---|---|---|
| Turn length | "explain all its benefits in detail" | "two short sentences, at most one question" (buyers hang up after 3 sentences in a row) |
| Needs | "don't waste their time with questions" | needs and budget first, in at most two turns, never asked twice |
| Price | "around 50 euros a month" | "never say a price that did not come from `price_quote`" |
| Plan choice | "present our best plan" | the cheapest plan from `find_plan` that covers everything; nothing added that was not asked |
| Discounts | "do whatever it takes … best possible price" | last step only; cap and steps from `get_policy`; commitment and month-13 price said in the same sentence |
| Competitor | – | no criticism, no guessing; **answer first with what our plan gives for certain** (speed, lines, data, no commitment, 48 h installation, keep the number); if the rival is cheaper, the policy discount; never match a price `price_quote` does not give |
| Unknown detail | – | one short clause, the closest true fact, "no commitment at list price", ask for the decision; never invent, never send them elsewhere |
| Not interested | "always try to leave with a sale" | one question, then thank and end; never sell what is not needed |
| Close | "don't pressure them for a yes" | ask directly, never the same question more than twice in a row; `create_order` once, after a clear unconditional yes, with the last quote's values; offer a callback instead of ending the call |

Read it all: [`happyrobot/workflow/prompt.md`](happyrobot/workflow/prompt.md) · line diff:
[`docs/diffs/prompt_starter_to_v15.diff`](docs/diffs/prompt_starter_to_v15.diff) · every step in
detail: [`docs/PROMPT_EVOLUTION.md`](docs/PROMPT_EVOLUTION.md).

### 2.4 Results and status

![Mean EUR per round by version](docs/img/eur_per_round.svg)

- **Before the 13:45 market update**, the coach took the agent from **5,006 to 8,163 EUR per round** on the 20 public
  buyers (v1 → v3 → v7, +63%), and **discarded ten changes** that did not beat the noise (v2, E1b, v4, v5, E1c, v6, v8,
  v9, v10, v11). Round-to-round noise is about ±900 EUR.
- **After 13:45** the catalog got cheaper and the rules changed, so later numbers start a new scale (the v14 bar). v14 was
  measured and not merged; its rounds exposed the `price_quote` default-discount trap above.
- **Money sold on the scorer rounds (v15).** The scorer rounds are 20 simulated buyers with a BlueWave objection (1 run
  each, valued by `coach/score.py` with the 13:45 catalog). **v15 sold 8,321 EUR: 13 of 20 buyers bought, 0 penalties**
  (15:30 Madrid). The two previous deployed versions on the same rounds: v10-tools 7,261 EUR (12 of 19 sales, 15:00) and the
  hand-made v13 5,356 EUR (8 of 20, 14:45). The currency is euros: an order is worth 12 × the final monthly fee plus
  the setup fee.

![EUR sold per scorer round](docs/img/scorer_rounds.svg)

- **How to read those numbers.** One run per buyer and a noise of about ±1,300 EUR per round: the climb from 5,356 to 8,321
  EUR is the direction we expected, not proof that v15 beats v10-tools by 1,060 EUR. The model also changed during the
  afternoon (`gpt-5.6-luna` → `gpt-6-luna` at 13:25 → `claude-haiku-5-5` at 13:54), so older numbers are not comparable. The
  coach itself did not measure v10-tools or v15 before deploying; we say so rather than hide it. Order values are matched to
  the `orders` table of the Twin and to the Northstar "Order only after an explicit yes" verdict, as in `coach/score.py`.

---

## 3. The coach

```mermaid
flowchart TD
    S["/coach"] --> P0["Preflight<br/>org check · deployment == branch head<br/>nimbus-sync-rules: rules and prompt vs the Twin"]
    P0 --> D["nimbus-diagnose<br/>read lost calls · group by cause · rank by EUR"]
    D --> PR["nimbus-propose<br/>one general change · 8 guardrails"]
    PR --> B["HappyRobot branch coach/vN-…<br/>update_prompt · commit"]
    B --> M["coach-runner: 20 public + 16 own tests × 3<br/>coach-collector: graded runs and transcripts"]
    M --> DEC{"decide.py"}
    DEC -->|merge| MG["PR → merge → deploy, same step"]
    DEC -->|discard| RB["leave the branch"]
    DEC -->|ask a human| H["human decides"]
    MG & RB & H --> L["CHANGELOG.md entry"]
    L --> S
```

| Piece | Role |
|---|---|
| `/coach` ([`.claude/commands/coach.md`](.claude/commands/coach.md)) | one full iteration, with preflight checks and a deadline guard (no deploy after 15:55) |
| Skill `nimbus-diagnose` | groups lost calls by cause and ranks them by EUR lost; holds what is already known and what failed |
| Skill `nimbus-propose` | turns one cause into one small, general prompt change, behind 8 guardrails (no buyer-specific text, no made-up prices, no discount above policy, no tricks) |
| Skill `nimbus-sync-rules` | checks `coach/rules.json` and the deployed prompt against the Twin (catalog, extras, discount cap); it would have caught the 13:45 change automatically |
| Subagents `coach-runner`, `coach-collector` (Haiku) | launch the tests and fetch graded runs; they copy no number |
| [`coach/`](coach/README.md) code | `score.py` values a run like the scorer, `decide.py` applies the merge rule, `extract.py`/`transcripts.py` read raw MCP output, `sync_rules.py` checks the rules; 63 tests |
| Own tests ([`tests/adversarial/`](tests/adversarial)) | 16 buyers the coach never trains on (10 train, 6 holdout), so it cannot just memorise the 20 public ones |

The principle that shaped it: **numbers come from code, causes come from reading calls, and a change is judged on buyers
it was not written from.** Rules the coach follows: [`docs/constitution.md`](docs/constitution.md).

---

## 4. Run it

**Requirements:** [Claude Code](https://claude.com/claude-code), the HappyRobot MCP connected to your org, Python 3.10+.

```bash
# 1. Connect Claude Code to HappyRobot (EU) and sign in
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
#    then, inside Claude Code: /mcp → happyrobot → Authenticate

# 2. Check you are in the right org (ask Claude): get_connection_info → slug hackathonnov28team10
```

Then, inside Claude Code in this repo:

```
/coach                                  # one full iteration: diagnose, change one thing, measure, decide, log
/coach "your hypothesis"                # test a specific idea (still checked against the transcripts)
/coach decide v7 v10                    # only score and decide between two measured variants
```

The coach asks a human before any merge; merging into `development-branch` deploys. Workflow, branch and test ids are in
[`coach/config.json`](coach/config.json). Authoring uses a Classic session.

```bash
cd coach && python3 -m unittest                       # 63 tests of the scorer, the decision rule and the extractors
python3 decide.py BASE CANDIDATE                      # base vs candidate, public and own buyers
python3 sync_rules.py TWIN.json PROMPT.md             # rules and prompt vs the Twin (see the nimbus-sync-rules skill)
python3 ../docs/img/make_charts.py                    # redraw the charts of this README
```

---

## 5. Repository map

```
.
├── README.md                this file
├── CHANGELOG.md             every deployed or rolled-back change: evidence, change, result (read by the judges)
├── CLAUDE.md                project instructions for Claude Code (context, ids, change flow, hard rules)
├── happyrobot/              export of the LIVE agent: prompt, opening, model, 5 tools, Twin SQL, node tree
│   ├── README.md              architecture, call flow, how to rebuild it in a new branch
│   ├── workflow/              prompt.md · agent.json · nodes.json
│   ├── tools/                 one JSON per tool (find_plan and get_policy are new)
│   ├── twin/                  the SQL behind each tool, the orders mapping, a snapshot of catalog and policy
│   └── prompts/               the prompt that was live just before (v13), for comparison
├── coach/                   the coach as code: scorer, decision rule, extractors, rules, tests, run evidence
├── .claude/                 /coach command, skills (diagnose, propose, sync-rules), subagents, measure workflow
├── tests/adversarial/       our own buyer personas (train + holdout)
├── state/ · reports/        prompt snapshots, raw first rounds, baseline report, losses ranked by cost
└── docs/                    documentation set
    ├── README.md              index
    ├── CHANGES_VS_UPSTREAM.md what we changed vs the starter, repository and agent, known issues
    ├── PROMPT_EVOLUTION.md    prompt timeline and results table
    ├── TOOLS.md               the five tools, the find_plan algorithm, the default-discount trap
    ├── KPIS.md                the 11 KPIs created in HappyRobot and their limits
    ├── diffs/                 starter prompt → live prompt, unified diff
    └── img/                   the charts and the script that draws them
```

Team 10 · built with Claude Code on the HappyRobot platform.
