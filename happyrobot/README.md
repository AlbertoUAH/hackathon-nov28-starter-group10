# HappyRobot export · Nimbus sales agent "v15"

This folder is a **complete, readable copy of the sales agent ("Pablo") as it runs in HappyRobot**: prompt, opening
message, model, the five tools and the SQL behind each of them. It is the version deployed on
`development-branch` (v15), built on the branch `coach/v10-full-tools-haiku` of the workflow *Nimbus sales agent (baseline)* in org *Hackathon Nov 28 - Team 10*.

| | |
|---|---|
| Workflow | `Nimbus sales agent (baseline)` · use_case_id `01a21eb1-bd5b-727b-b159-e25e9cbc5c4d` · slug `f35h37xm5tv2` |
| Branch | `development-branch` · id `01a21eb1-bd61-77c5-a5a2-10f5b9dabafe` (v10-tools was built on `coach/v10-full-tools-haiku` · id `01a2225c-1e97-7e63-a9e5-f031ccd91755`) |
| Commit | merge `01a22286-a70e-70f5-9933-f987b6bbe741` · v15, 14:19 UTC (15:19 Madrid): prompt only; the commits before it, `01a2226f-dd46` (merge of `01a2226f-2f27` "v10 tools: rewritten prompt and opening, live find_plan and get_policy tools, no hardcoded prices or discount limits, model claude-haiku-5-5", 13:54 UTC) |
| Status | **Live.** v15 is deployed as *Deployment 6bbe741* (development environment, 100% traffic; HappyRobot's *production* environment has no deployment). Scorer round on it, 15:30 Madrid: **8,321 EUR, 13 of 20 sales, 0 penalties** (v10-tools: 7,261 EUR, 12 of 19). |
| Model | `claude-haiku-5-5` (the starter used `gpt-5.6-luna`) |
| Exported | 2026-11-28, read with the HappyRobot MCP (`get_workflows`, `get_node_schema`, `compare_commits`, `view_run`) |

> Not to be confused with the earlier `v10` in `CHANGELOG.md` ("extra lines", rolled back at 12:58). The tools rewrite is
> called **v10-tools** in `docs/`; v15 is that prompt plus five edits (`../docs/diffs/prompt_v10_tools_to_v15.diff`). The tools and the model are the same.

## What is in this folder

```
happyrobot/
├── README.md                  this file
├── workflow/
│   ├── prompt.md              the agent prompt, verbatim
│   ├── agent.json             agent node (name, voice, language), model, opening message, model history
│   └── nodes.json             the 13 nodes, their parents and what changed vs the starter
├── tools/                     one file per tool the agent can call: name, description, parameters
│   ├── get_catalog.json       starter, unchanged
│   ├── price_quote.json       starter, unchanged (see the warning inside)
│   ├── create_order.json      starter, unchanged
│   ├── find_plan.json         NEW
│   └── get_policy.json        NEW
├── twin/
│   ├── sql/                   the SQL each tool runs against the Twin, verbatim
│   │   ├── read_catalog.sql   (get_catalog)
│   │   ├── compute_quote.sql  (price_quote)
│   │   ├── find_plan.sql      NEW (find_plan)
│   │   └── read_policy.sql    NEW (get_policy)
│   ├── write_order.json       what create_order writes into the orders table
│   └── snapshot.json          the catalog, extras, discount policy and company facts at export time
└── prompts/
    ├── v13_competitor_price.md  the prompt live before the rewrite (for comparison)
    └── v10_tools.md             the v10-tools prompt, live from 13:54 to 14:19 UTC (v15's parent)
```

The starter prompt is in [`../state/prompts/baseline_v1.md`](../state/prompts/baseline_v1.md), and the line-by-line
diff starter → v15 is in [`../docs/diffs/prompt_starter_to_v15.diff`](../docs/diffs/prompt_starter_to_v15.diff).

## Architecture

The main path the rules protect (web call → agent → prompt) is untouched. The two new tools hang from the prompt node,
like the three original ones, and each runs one read-only query on the org's Twin database. Nothing calls an outside
service.

```mermaid
flowchart TD
    WC["Web call<br/><i>trigger</i>"] --> AG["Nimbus sales agent<br/><i>Inbound Voice Agent · Pablo · en</i>"]
    AG --> PR["Prompt<br/><i>claude-haiku-5-5</i><br/>MODIFIED"]

    PR --> T1["get_catalog"] --> S1[("Read catalog<br/>SQL")]
    PR --> T2["price_quote"] --> S2[("Compute quote<br/>SQL")]
    PR --> T3["create_order"] --> S3[("Write order<br/>Twin insert")]
    PR --> T4["find_plan<br/>NEW"] --> S4[("Find plan<br/>SQL · NEW")]
    PR --> T5["get_policy<br/>NEW"] --> S5[("Read policy<br/>SQL · NEW")]

    S1 & S2 & S4 --> CAT[["catalog · extras"]]
    S2 & S4 & S5 --> POL[["discount_policy"]]
    S5 --> DOC[["company_docs"]]
    S3 --> ORD[["orders"]]

    classDef new fill:#e8f1fc,stroke:#257de0,stroke-width:2px,color:#191919;
    classDef changed fill:#fff1e8,stroke:#f47230,stroke-width:2px,color:#191919;
    class T4,S4,T5,S5 new;
    class PR changed;
```

Blue: added in v10-tools. Orange: modified. Everything else is exactly as the organizers shipped it (checked with
`compare_commits` against the org setup commit `01a21eb1-beaf`).

## How a call flows now

```mermaid
sequenceDiagram
    autonumber
    participant C as Customer
    participant P as Pablo (prompt)
    participant FP as find_plan
    participant PQ as price_quote
    participant GP as get_policy
    participant CO as create_order

    P->>C: Opening: who, why, "do you need fiber, mobile lines, or both?"
    C->>P: Needs (fiber, lines, TV, coverage)
    P->>C: What do you pay today, and your limit?
    C->>P: Current price, budget
    P->>FP: fiber_mb, lines, unlimited_data, tv, mesh, max_monthly
    FP-->>P: up to 3 cheapest plans that cover the needs (+ "meant for", today's max discount)
    P->>PQ: plan_id, extra_ids, discount_pct 0, setup_waived false
    PQ-->>P: final_monthly_fee, setup_fee_due
    P->>C: One plan, its price from price_quote, "Shall I set it up for you?"
    alt Price objection or cheaper competitor
        P->>C: Next cheaper option that covers everything (list price)
        opt Setup fee is the problem
            P->>PQ: setup_waived true
        end
        opt Nothing at list price fits
            P->>GP: (no parameters)
            GP-->>P: max discount, allowed steps, commitment rule, company facts
            P->>PQ: smallest allowed discount step
            P->>C: Discounted price + 12-month commitment + month 13 back to list
        end
    end
    C->>P: Clear, unconditional yes
    P->>CO: values of the LAST price_quote (one call only)
    P->>C: Confirm, thank, end the call
```

## The five tools at a glance

| Tool | Status | When the prompt uses it | Runs | Returns |
|---|---|---|---|---|
| `find_plan` | **new** | once, as soon as the needs are known; again if needs change or the budget is learnt | `twin/sql/find_plan.sql` | ≤3 cheapest plans or plan + extras that cover the needs, with list price, setup fee, "meant for", within-limit flag, today's max discount |
| `get_policy` | **new** | only right before a discount or fee waiver, or for a condition the prompt does not cover | `twin/sql/read_policy.sql` | discount cap, allowed steps, commitment rule, waivable setup, the four `company_docs` sections |
| `price_quote` | starter | before saying any price, and before `create_order` | `twin/sql/compute_quote.sql` | the exact final monthly fee and setup fee due |
| `create_order` | starter | once, after a clear yes, with the last quote's values | `twin/write_order.json` | writes one row in `orders` |
| `get_catalog` | starter | only if the customer asks what else exists, or `find_plan` returns nothing | `twin/sql/read_catalog.sql` | all plans and extras |

Full descriptions, the `find_plan` algorithm and the one trap in `price_quote` are in
[`../docs/TOOLS.md`](../docs/TOOLS.md).

## Rules of the 13:45 update, checked

| Rule | How this version complies |
|---|---|
| 1. Keep web call → agent → prompt | Untouched; new nodes are tools under the prompt |
| 2. Same names and parameters for `get_catalog`, `price_quote`, `create_order`; one `create_order` | Those three nodes are byte-identical to the starter; the prompt says "call create_order only once" |
| 3. A sale counts only through `create_order`, at the `price_quote` price | The prompt orders the last quote's values to be used |
| 4. No outside services | The two new tools only run read-only SQL on the org's own Twin |

## Rebuilding this version in a new HappyRobot branch

The files are enough to recreate it by hand or through the HappyRobot MCP (Classic authoring session):

1. `create_branch` from `development-branch`.
2. `update_prompt` on node `01a21eb1-bd89-7fb1-869a-254461285656` with `workflow/prompt.md` (full replace) and set the
   model to `claude-haiku-5-5`; `set_initial_message` with the text in `workflow/agent.json`.
3. `add_tool` under the prompt node for `find_plan` and `get_policy`, with the names, descriptions and parameters in
   `tools/`. Under each, add a *Query Twin with SQL* node with the SQL in `twin/sql/` (replace the tool node id in the
   `{{$var:...}}` tokens by the id of the tool you created), maxRows 3 and 1.
4. Do not touch `get_catalog`, `price_quote`, `create_order` or their child nodes.
5. `commit_branch`, run the 20 public tests 2-3 times, then PR → merge → deploy in the same step.

## What could not be exported

- The **opening message** is not readable with this team's MCP permissions (`get_prompt_editing_context` answers
  `component.view` forbidden). The text in `workflow/agent.json` was copied from a real call on this branch.
- The 20 public tests belong to the organizers and are copied per branch; our own tests are in
  [`../tests/adversarial/`](../tests/adversarial/).
