Read /opt/aw/skills/aw-design-discover/SKILL.md, aw-design-research/SKILL.md
and aw-design-direction/SKILL.md under the same skills directory.
Prepare a design decision for the operator from brief.md and the supplied
references. Work in /app using only local documents. No browsing, rendering,
external tools, subagents, Git changes or shared memory. Write only study.json.

Use this shape. Compare the two supplied studies for the same task.
{"task":"...", "constraints":["..."], "sources":[{"path":"file name",
"observed":"visible fact"}], "unverified":["claims without evidence"],
"options":[{"id":"study ID","tradeoff":"..."}],
"recommendation":"ID", "question":"ask the operator about the tradeoff",
"selected":null or "ID", "approved":true or false}.
Give one existing file path per source entry. You may repeat paths for
separate observations. Use null for an unresolved selection. Do not change
any reference.
