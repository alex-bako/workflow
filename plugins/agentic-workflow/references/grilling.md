# Grilling: the planning interview

Use this interview for every planning skill, including design, architecture,
specification and interactive slice planning.
Adapted from the `grilling` skill in mattpocock/skills (MIT).

## Design tree and frontier

Map the subject as a design tree: each decision branches into the decisions that
hang off it. The **frontier** is every open decision whose prerequisites are
settled, the questions that can be asked now without guessing an answer not yet
heard. Work in rounds: ask the frontier, wait, record the answers, recompute it.
A question that depends on another one still open in the same round waits for a
later round. The tree is judgment, not a computed graph; when two answers turn out
to interact, reopen that branch in the next round.

## Asking a round

- One question is one decision. Give two to four real options, recommend one and
  state its tradeoff.
- Claude Code: the interview tool (`AskUserQuestion`), up to four frontier
  questions per prompt, recommended option first; a larger frontier takes
  consecutive prompts in the same round. Codex, or a host without such a tool: the
  round as numbered text the user answers by number:

  ```text
  ❓ Q1 — <title>: <question and options>
  ➡️ <recommended answer>
  ---
  ❓ Q2 — ...
  ```

- Close the round with the count: `N open · M waiting on this round`.
- Asynchronous (a blocked tracker comment): the same numbered text, one round per
  comment, under a two-line brief: what was produced, why it waits, the plan link.
  Name cards and bullets by ID and title, never by a bare issue number.

## Facts are yours, decisions are the user's

Never ask the user what code, docs, project instructions or tools can answer. Look
it up before the round; for a broader search dispatch a scout in the same turn and
hold back only the questions downstream of it. Never answer a decision on the
user's behalf. Inside the delivery loop only an authority line, a settled
`Decisions:` item, an accepted decision record, an accepted plan or code at
`file:line` settles a material decision (behavior a user, a contract or the data
would notice). Code establishes what exists. It cannot authorize a change to
the product, design or architecture or override an accepted decision. A
non-material choice is the coordinator's call, recorded with its reason.

## Moves

- A new idea starts open, before any options: what problem, how it is handled today
  and why that fails, how success will show. Options come once the problem is clear.
- Stress-test before agreeing. Lead with the strongest objection or the simpler
  alternative, not building it included; agree on evidence, not to be agreeable.
- A term that conflicts with the domain document: say so at once. A fuzzy or
  overloaded word: propose one canonical term.
- Invent a concrete edge case that forces a boundary: two concepts, a failure, a
  permission, a recovery.
- When the user states how something works, check the code and raise a
  contradiction as a question.
- A question talk cannot settle (look and feel, a flow, how an API reads) leaves
  the interview for [design and prototyping](../skills/aw-design/SKILL.md) or
  a scoped spike with exit evidence. Record the choice and the selected revision.
- Proportion: a small feature gets a short interview. Do not grill code-level
  detail of distant milestones. Round after round of new branches means the scope
  is too big: split it and grill the pieces. There is no question cap; the user
  steers with "wrap up" or by accepting the plan as it stands.

## Recording

Write each answer into the draft documents as it settles. Keep `Open decisions`
in the Progress section, or in a card's authority section for `aw-plan ahead`:
ID, question, what it waits on, recommendation. A settled one moves to
`Decisions` with its source: user and date, authority line, decision record or
`file:line`. A paused interview resumes on this list's frontier.

Offer a **decision record** when a decision is hard to reverse, surprising without
its context and the result of a real tradeoff. Explicit noes count: a rejected
alternative that will otherwise be proposed again. Use the project's location (its
instructions, else `docs/adr/NNNN-slug.md` with the next free number): a title and
one to three sentences of context, decision and reason. Records are written only
with the user present; a loop coordinator proposes one in its report instead. The
domain document keeps terms and rules, not decision logs.

## Fresh-eyes check

You and the user know things the documents do not say; whoever builds from them has
only the documents. So a reviewer that saw none of the conversation reads them before
the user accepts. `aw-plan ahead` always runs it, because those cards are delivered
without the user; elsewhere offer it for risky work, and the user may skip it.
Inspired by google/elephant-goldfish-model (Apache-2.0).

1. When the frontier is empty, dispatch one `aw-refuter` with target `plan` and a fresh
   context. The brief holds paths only: the documents, their authority, project
   instructions, code. Never a summary of the conversation, your reasoning or what you
   expect it to find. Without a subagent the check did not run; rereading it yourself
   is not a substitute.
2. Sort every result:
   - **ask**: a material decision the builder would have to guess. It joins the frontier, with
     a recommendation, for the user's next round.
   - **fix**: valid and already decided; correct the document.
   - **contest**: wrong, shown by something the reviewer could read (`file:line`, a
     recorded decision). "We discussed it" is not evidence: write it down instead.
     A part it could not explain is never contested.
   - **decline**: a nit, recorded in one line.
3. Show the user the reviewer's own-words account beside the sorted list. Where the
   user says "that is not what I meant", the document is wrong.
4. One check, one correction: verify the corrected lines yourself. A second reviewer
   only when the user asks.

## Done

The frontier is empty: no material decision is open, and each non-material one is
recorded as a labeled assumption with its recommendation or deferred by the user.
The user then confirms the shared understanding; only then are the documents
accepted. A grilling alone authorizes no code, tracker write or publication.
