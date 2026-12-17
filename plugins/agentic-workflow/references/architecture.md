# Architecture for operator review

Give the operator one page to open. Put the overview and database schema near
the top with a short plain-language walkthrough. Use the app's visual format
or fenced Mermaid in Markdown. Keep editable sources in the app. Render and
inspect both views with local tooling when available. Check legibility, labels
and links. Supply an export or adjacent text and tables for readers without
a renderer. Report an unverified render honestly. Never upload private diagrams.

## System overview

1. State the problem, actors, must-have behavior, quality goals and constraints.
   Estimate workload, peak traffic, growth and storage only where they influence
   decisions. Show inputs and simple arithmetic. Label unknowns and assumptions.
2. Draw a system-level view (`flowchart`). Identify clients, entry points,
   trust boundaries, services or modules, stores and external systems. Distinguish
   existing, proposed and changing elements. Label edges with actions or contracts.
   Make data ownership and synchronous versus asynchronous work clear. Keep
   deployment boundaries distinct from logical modules.
3. Walk one critical request and response, then a failure or concurrent operation.
   Show API shape, permission checks, writes, transaction scope and recovery.
   Add a sequence diagram only if ordering is difficult to see.
4. Deep-dive on the likely bottleneck or highest risk. Show how to measure it,
   a scaling trigger, alternatives and cost. Include migration, rollback and
   operational signals. Avoid speculative infrastructure. Tie choices to the
   requirements and ask the operator to resolve material tradeoffs.

## Database schema

- Inspect the real migrations, models and query paths. Draw the affected data
  model (`erDiagram` for relational data). Label entities, typed fields, PKs,
  FKs, optionality and relationship cardinalities. Mark proposed changes.
  Spell out composite keys, uniqueness, nullability and deletion rules in text
  when the diagram cannot express them. Identify the owner of each record.
- Map each important read/write to its lookup key, index and invariant. Explain
  tenant isolation, concurrent updates, retention and lifecycle as relevant.
  Distinguish a logical proposal from an executable migration. Check that the
  overview's stores, API names and schema agree.
- For document, key-value or local storage show the equivalent shapes, keys,
  references, access paths and consistency rules. For a stateless system, say
  where transient state lives and why no database is needed. Never invent tables
  to fill a template.
- With existing documentation link the exact current diagrams and show the
  change. If a durable model is required but missing, propose it for review.
  Preserve open decisions until explicitly settled.
