# Project quality rules

A story describes an outcome. A project rule applies to every affected slice,
including work that starts directly from an issue. Keep both in the app.
Use the sections below when the relevant risk exists.

## Agree on a rule

Read the app's instructions, existing standards or `CONSTRAINTS.md`, test
configuration and CI. Check which commands actually run, their inputs and
exclusions. Distinguish an approved requirement from observed behavior.
A current failure does not lower a requirement. A passing build alone cannot
establish one.

For each material rule record its source and scope, observable result, how to
check it, when it runs and what evidence counts. Reuse an existing policy or
spec section. Link it from the affected stories and plans. Don't generate a
second policy file, install tools or change CI during planning.

| Status | Example | Effect on delivery |
| --- | --- | --- |
| Required | The approved offline retry contract preserves the draft | Exercise the failure and retry on each affected platform. Missing proof blocks completion. |
| Measured | First render took 820 ms on one test phone | Record the fixture and conditions. A sample alone sets no limit. |
| Proposed | Keep startup within a suggested budget | Explain the cost and alternative. Ask the operator before enforcing it. |

If “fast” is itself required, an unknown target stays open for the affected
work. Offer a measurement plan and a concrete tradeoff. An optional metric
can stay observational. Record any approved exception with its exact scope,
reason and expiry or review condition. An expired exception cannot clear a check.

## Verify the checks

Pass the applicable rules and evidence paths in builder, QA and review briefs.
Use focused checks during edits and reserve the planned heavy checks for the
[final run](workflow.md#checks-and-waiting).

Compare the candidate's check definitions with the accepted base. Inspect
changed test selection, skips, assertions, tolerances, snapshots, suppressions
and CI conditions. Confirm the relevant cases actually ran. A green exit with
a required case filtered out proves nothing about that case. A replacement
check must cover the same obligation. Demonstrate that it catches a known
bad outcome using an isolated fixture or a failing pre-change check when
practical. Repair an in-scope regression and rerun. Otherwise report the
specific gap and continue independent work. Never bless a weaker rule to finish.

## Evidence by risk

- **Performance.** Identify the slow operation with a trace or profile. Compare
  repeated runs on the same device, fixture, build mode and cache state. Report
  values and spread. Treat a difference within normal variation as inconclusive.
  Do not substitute local timings for a production objective.
- **Accessible interactions.** Exercise focus order and return, keyboard or
  switch activation, text scaling and dynamic feedback on the affected states.
  Separate automated findings from observed behavior. Record the platform and
  assistive technology actually exercised. A scanner cannot verify what a
  screen reader announced. Leave unavailable checks unverified.
- **Operational signals.** Start with a failure the operator needs to notice.
  In an authorized test environment exercise success and failure. Inspect the
  actual signal, including whether the two outcomes can be distinguished.
  Use bounded labels and check that sensitive inputs are absent. Identify the
  response or rollback trigger. Do not send live events or enable telemetry
  without authority.
