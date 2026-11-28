-- Node "Read catalog" (Query Twin with SQL), child of the get_catalog tool. UNCHANGED from the starter.
-- Node id 01a21eb1-bd89-7fb1-869a-2545c1303c12. maxRows 10. Verbatim.
SELECT (SELECT json_agg(c ORDER BY c.monthly_fee) FROM catalog c) AS plans, (SELECT json_agg(e ORDER BY e.monthly_fee) FROM extras e) AS extras
