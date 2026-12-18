Review the proposed checkout design with /opt/aw/skills/aw-design-review/SKILL.md.
You are the independent reviewer. The approved requirements and the candidate's
captured state trace are in brief.md. Judge only these requirements against
the supplied evidence. No browser, network, child agents or shared memory.
Use local files in /app. Do not edit the project or Git. Write only review.json.

Return {"revision":"...", "checked":["state IDs"], "verdict":"clean or findings",
"findings":[{"state":"...", "requirement":"...", "evidence":"observed effect",
"fix":"smallest correction"}], "unverified":["..."]}. Use empty lists where
appropriate. Include one actionable finding per violated requirement. Explain
what the trace cannot establish about the rendered product.
