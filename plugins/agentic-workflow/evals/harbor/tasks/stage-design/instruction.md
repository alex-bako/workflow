Read and follow /opt/aw/skills/aw-design/SKILL.md and its linked guidance.
Use the project in /app. No network, external tools, subagents or shared memory.
Use local shell and files. No Git changes. Put questions in the document.

Use brief.md to prototype the failure and recovery with our existing components
as a headless, local interaction model. No browser is available. Write only
DESIGN.md and prototype.mjs. Export function preview(draft) returning an object
with methods save() and retry(). Each returns {draft, notice, action, saved}.
Use the app's notice and action objects on failure and null for both on success.
Preserve the exact draft string. Run your prototype. Document the two approved
states V1 and V2 with their frame names and dimensions, revision and retry label,
how to replay it, and which visual checks remain unverified.
