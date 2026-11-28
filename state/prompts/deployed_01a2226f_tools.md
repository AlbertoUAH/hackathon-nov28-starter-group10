# Tools on development-branch at commit 01a2226f-dd46 (exported 14:58 Madrid, read-only)

The three original tools are unchanged in name; their descriptions are still the baseline ones.
`find_plan` and `get_policy` were added by Alonso's coach at 14:54 (each backed by an action node:
"Find plan", "Read policy"). The node inspector truncates their descriptions, shown below as far as it returned them.

| Tool | Node id | Description (as exported) |
|---|---|---|
| get_catalog | 01a21eb1-bd89-7fb1-869a-254c1cf19b23 | Returns Nimbus plans. |
| price_quote | 01a21eb1-bd89-7fb1-869a-254a7c60daef | Gets the final price for a plan, applying the available discount. |
| create_order | 01a21eb1-bd89-7fb1-869a-2549bfc35c60 | Registers a new customer. |
| find_plan | f95a3768-2fa0-4eea-a29b-e111ad8b5c6b | Finds, from the live catalog, the cheapest plans or plan-plus-extras combinations that cover what the customer needs, at list price. Call it once, as soon as you know what the customer needs and befor... (truncated by the inspector) |
| get_policy | b9751b0b-0ca9-4643-8a53-62fef5a1fcbe | Returns today's discount policy (maximum discount, allowed steps, commitment rule, whether the setup fee can be waived) and Nimbus's company facts and rules. Call it only in two cases: right before yo... (truncated by the inspector) |

Allowed or not: the README's table lists prompt, initial message, tool descriptions, voice and own tests, and does not
mention the model or new tools. Javi states that changing the model and adding tools is allowed; we have no written
confirmation from the organisers.
