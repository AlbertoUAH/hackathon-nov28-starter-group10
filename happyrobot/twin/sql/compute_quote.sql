-- Node "Compute quote" (Query Twin with SQL), child of the price_quote tool. UNCHANGED from the starter.
-- Node id 01a21eb1-bd89-7fb1-869a-2547b4c2328b. maxRows 1. The query below is verbatim; the {{$var:...}} tokens are
-- the tool parameters (…254a7c60daef is the price_quote tool node).
--
-- READ THIS: "COALESCE(p.disc::numeric, (SELECT max_pct FROM discount_policy WHERE id = 1))" means that when the agent
-- does NOT send discount_pct, the quote applies the MAXIMUM discount of the policy (10 since 13:45, it was 15).
-- The agent then quotes the list price to the customer and creates the order at that price, which no longer matches
-- the last price_quote, and the order is worth 0. See docs/CHANGES_VS_UPSTREAM.md, section "Known issues".
WITH p AS (SELECT {{$var:01a21eb1-bd89-7fb1-869a-254a7c60daef.plan_id}}::text AS plan_id, NULLIF(trim({{$var:01a21eb1-bd89-7fb1-869a-254a7c60daef.extra_ids}}::text), '') AS extra_ids, NULLIF(trim({{$var:01a21eb1-bd89-7fb1-869a-254a7c60daef.discount_pct}}::text), '') AS disc, lower(COALESCE(NULLIF(trim({{$var:01a21eb1-bd89-7fb1-869a-254a7c60daef.setup_waived}}::text), ''), 'false')) = 'true' AS waived), x AS (SELECT COALESCE(sum(e.monthly_fee), 0) AS fee FROM extras e, p WHERE p.extra_ids IS NOT NULL AND e.extra_id = ANY (string_to_array(replace(p.extra_ids, ' ', ''), ','))), q AS (SELECT c.plan_id, c.monthly_fee + (SELECT fee FROM x) AS list_fee, COALESCE(p.disc::numeric, (SELECT max_pct FROM discount_policy WHERE id = 1)) AS discount_pct, c.setup_fee, p.waived FROM catalog c JOIN p ON c.plan_id = p.plan_id) SELECT plan_id, list_fee, discount_pct, round(list_fee * (100 - discount_pct) / 100, 2) AS final_monthly_fee, CASE WHEN waived THEN 0 ELSE setup_fee END AS setup_fee_due FROM q
