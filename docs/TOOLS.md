# Tools of the sales agent

The starter shipped Pablo with three tools. After the 13:45 rule update allowed workflow changes, the team added two
more. This page explains each tool, what runs behind it and why the new ones exist. The exact configuration is in
[`../happyrobot/tools/`](../happyrobot/tools/) and [`../happyrobot/twin/sql/`](../happyrobot/twin/sql/).

| Tool | Origin | Parameters | Behind it |
|---|---|---|---|
| `get_catalog` | starter | none | `Read catalog`: all plans and extras as JSON |
| `price_quote` | starter | `plan_id`, `extra_ids`, `discount_pct`, `setup_waived` | `Compute quote`: list fee + extras, discount, setup fee due |
| `create_order` | starter | `plan_id`, `extra_ids`, `discount_pct`, `setup_waived`, `final_monthly_fee` | `Write order`: one row in `orders` |
| `find_plan` | **v10-tools** | `fiber_mb`, `lines`, `unlimited_data`, `tv`, `mesh`, `max_monthly` | `Find plan`: the 3 cheapest plans or combinations that cover the needs |
| `get_policy` | **v10-tools** | none | `Read policy`: discount policy + the four `company_docs` sections |

The three starter tools keep the same names, parameters and descriptions, as rule 2 of the update requires. The
starter descriptions are terse ("Returns Nimbus plans.", "Registers a new customer."); the v10-tools prompt explains
when to use each one instead.

## Why two new tools

Every prompt version up to v13 copied facts of the catalog into the prompt: a plan-per-need table, "5, then 10, then 15
percent", "49 EUR setup fee". When the organizers changed the catalog and the policy at 13:45 (Fiber 600 + 2 Lines from
55 to 49 EUR, maximum discount from 15% to 10%), the deployed prompt was wrong until a human noticed (v12 fixed it at
13:03 UTC). The two tools move those facts out of the prompt and read them **live** from the Twin:

- `find_plan` replaces the hand-written plan table: it computes the cheapest valid offer for any combination of needs,
  so a new price or a new plan is picked up without touching the prompt.
- `get_policy` replaces the hard-coded discount ladder and company facts: the prompt says "call get_policy first and
  follow it", so the cap and the allowed steps always come from `discount_policy`.

```mermaid
flowchart LR
    subgraph before["v7 – v13: facts in the prompt"]
        A1["Prompt text<br/>'Fiber and 2 lines: Fiber 600 + 2 Lines'<br/>'5, then 10, then 15 percent'"] -->|stale after 13:45| B1["wrong offer<br/>or -200 penalty"]
    end
    subgraph after["v10-tools: facts from the Twin"]
        A2["Prompt: 'call find_plan'<br/>'call get_policy and follow it'"] --> B2[("catalog · extras<br/>discount_policy · company_docs")]
        B2 -->|always current| C2["offer and discount<br/>within today's policy"]
    end
```

## `find_plan` (new)

**Description given to the agent:** finds, from the live catalog, the cheapest plans or plan-plus-extras combinations
that cover what the customer needs, at list price. Called once as soon as the needs are known, again only if the needs
change or the budget becomes known. Its prices are for choosing; the price said to the customer always comes from
`price_quote`.

| Parameter | Meaning | Default the agent sends |
|---|---|---|
| `fiber_mb` | minimum fiber speed in Mb | 0 if no fiber, 300 if fiber with no speed given |
| `lines` | mobile lines needed | 0 if none |
| `unlimited_data` | needs unlimited mobile data | false |
| `tv` | wants TV | false |
| `mesh` | mentioned a big home or WiFi coverage problems | false |
| `max_monthly` | most they want to pay per month | 0 if unknown |

How the query decides ([`find_plan.sql`](../happyrobot/twin/sql/find_plan.sql)):

```mermaid
flowchart TD
    IN["6 parameters from the agent"] --> N["Normalise: digits only, 'true'/'false', defaults to 0"]
    N --> X["Look up extras BY NAME in the extras table<br/>cheapest extra line · unlimited line · TV pack · WiFi mesh"]
    X --> C{"For every catalog plan"}
    C -->|"fiber_mb >= needed<br/>and missing at most 1 line<br/>and, if unlimited data, plan lines are 999 GB"| K["Candidate"]
    C -->|otherwise| DROP["discarded"]
    K --> P["list_monthly_price = plan fee<br/>+ 1 extra line if one is missing (unlimited if needed)<br/>+ TV pack if tv<br/>+ mesh if mesh"]
    P --> O["Sort: within the customer's limit first,<br/>then plans that need no fallback line,<br/>then cheapest"]
    O --> OUT["Top 3 rows: plan_id, extra_ids, list price, setup fee,<br/>lines, data per line, within_customer_limit, meant_for,<br/>max_discount_pct_today"]
```

Example (run `d0ef8cd5`, customer wants fiber only with a 35 EUR limit): the first row is `FIB_300`, 29 EUR,
`within_customer_limit: true`, *"Fiber only. Fine for 1-2 people who browse and stream"*; Pablo quoted it with
`price_quote` and sold it at 29 EUR.

Design notes:
- Extras are matched by name (`'%line%'`, `'%unlimited%'`, `'%tv%'`, `'%mesh%'`), not by id, so the query survives
  a re-priced or re-numbered catalog.
- At most one missing line is filled with an extra, which covers the "3 lines" family (Fiber 600 + 2 Lines + one extra
  line) without inventing bundles.
- It returns `meant_for` (the catalog note) so the agent has a true argument for the plan, and the day's maximum
  discount so the agent never has to remember it.

## `get_policy` (new)

**Description given to the agent:** returns today's discount policy and Nimbus's company facts and rules. Called only
right before offering a discount or waiving a fee, or when the customer asks about a condition the prompt does not
cover; never at the start of a call.

Returns one row ([`read_policy.sql`](../happyrobot/twin/sql/read_policy.sql)): `max_discount_pct` (10),
`allowed_discount_steps` ("5,10"), `discount_requires_reason`, `discount_requires_12_month_commitment`,
`setup_fee_can_be_waived`, and the `facts`, `objections`, `do_not` and `what_we_sell` texts from `company_docs`
(snapshot in [`../happyrobot/twin/snapshot.json`](../happyrobot/twin/snapshot.json)).

Keeping it out of the opening matters: earlier versions that put all company facts into the prompt (v2, v4, E1b, E1c
in `CHANGELOG.md`) made Pablo volunteer caveats and lost sales. `get_policy` gives the facts only when they are needed.

## `price_quote` (starter) and the default-discount trap

`price_quote` is the only source of a price that counts. Its query has one behaviour that cost us sales and that every
prompt must respect:

```sql
COALESCE(p.disc::numeric, (SELECT max_pct FROM discount_policy WHERE id = 1)) AS discount_pct
```

**If `discount_pct` is not sent, the quote silently applies the maximum discount** (10% since 13:45).

```mermaid
flowchart LR
    Q["price_quote(plan_id=FIB_600_2)<br/>no discount_pct"] --> R["quote: 44.10 EUR<br/>(10% applied)"]
    R --> S["Pablo says the list price, 49 EUR,<br/>and the customer accepts"]
    S --> O["create_order(final_monthly_fee=49)"]
    O --> Z["49 ≠ last quote 44.10<br/>→ price mismatch → sale worth 0"]
    style Z fill:#fdecec,stroke:#ec4647,color:#191919
```

Measured on the v14 branch (prompt v13 minus one sentence, model `gpt-6-luna`, 2 rounds × 20 public buyers): 5 quotes
in 4 calls were made without `discount_pct`, and **2 of the 12 orders were worth 0 because of it** (P-015 828 EUR and
P-020 588 EUR, run ids `acc231c2` and `125fb0cc`).

The v10-tools prompt, and v15 after it, avoid it with one rule: *"In price_quote send discount_pct 0 and setup_waived false, unless a step
below says otherwise"*, and *"call create_order … with the values of your last price_quote"*. The run checked for this
export (`d0ef8cd5`) sends `discount_pct: "0"` on every quote.

Rule 2 forbids changing the parameters of `price_quote`, but descriptions may change; if a future model drops the
parameter again, the safe fix is to say it in the description of `discount_pct` ("always send it; 0 for list price; if
omitted the maximum discount is applied").

## `create_order` (starter)

Writes one row into the Twin table `orders` ([`write_order.json`](../happyrobot/twin/write_order.json)). The scorer
values a sale as `12 × final_monthly_fee + setup fee (unless waived)`, and only if: the price matches the catalog and
the last `price_quote`, the plan covers the needs, it fits the budget, the buyer said a clear yes (Northstar "Order only
after an explicit yes, with the quoted price" graded passed), and there is exactly one `create_order` in the call.

`orders` has no branch, test or run column (`run_id` exists but is never filled), so the KPIs created in HappyRobot for
this project read every branch together; see [`KPIS.md`](KPIS.md).

## `get_catalog` (starter)

Returns every plan and extra. Before v10-tools Pablo called it at the start of almost every call; now it is a fallback
(the customer asks what else exists, or `find_plan` returns nothing).
