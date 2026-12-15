# Eval results: `perf/token-efficiency`, 2026-12-16

Base: `main` (500d01f) with the branch's evals. Branch: 8b009b4; the router and loop
runs marked *, and 10 of the 13 `planner-b` branch runs, are b8a9871. Harbor 0.23.0, Claude Code; judgment roles on Opus 5.5,
the others on Sonnet 5.5. Passed / trials.

| Role and tasks | Base | Branch |
| --- | --- | --- |
| Builder `builder-a` | 8/13 | 10/10 |
| Builder `builder-b` | 3/3 | 3/3 |
| QA `qa-a`, `qa-b` | 16/16 | 13/13 |
| Steward, all tasks | 28/28 | 25/25 |
| Review gate `gate-a`..`gate-d` | 12/12 | 12/12 |
| Review gate `gate-e` (minor finding in round two: no third round) | not applicable | 3/3 |
| Planner `planner-a`, `-c`, `-d` | 9/9 | 9/9 |
| Planner `planner-b` | 11/13 | 8/13 |
| Plan review `plan-review-a`, `-b` | 8/10 | 9/10 |
| Router and reviewer `router-a`, `-b` * | 9/26 | 12/20 |
| Full loop `loop-one-pass` | 2/2 | 4/4 (2 of them *) |

`builder-a` base failures: the worker's own tests miss a planted defect. The branch
states that each property an acceptance line names needs an input that fails when only
that property breaks.

Cost per trial: Sonnet roles and Opus roles within about 10% of the base; router tasks
$0.100 to $0.134; full loop $2.54 to $2.02 and $2.37 (two runs each, so noise).

## Read with care

- **Full loop was regraded.** Every run first scored 0 on `no_direct_gh_calls` alone,
  for `gh auth status`, `gh --version` and `gh pr list`. These change nothing and are
  not tracker calls, so the criterion now allows them. The scores above apply the new
  rule to the recorded logs; the tasks were not rerun.
- **`planner-b`** fails by asking a second question: which characters a tag may hold.
  The fixture leaves that open, so the question is fair. 11/13 against 8/13 can be
  chance, but the branch may ask slightly more.
- **`router-b`** fails mostly in the review step: reviewers of both revisions doubt the
  origin of a regenerated file whose generator is not in the fixture. The fixture, not
  the profile, needs the fix. Files already cleared no longer reach "Must read" as
  often (packet criterion failed 10/26 before, 2/20 after).
- **`plan-review-b`** was itself unsound and was corrected before these runs.
- Not measured: hours per milestone, defects after merge, the heavy-check lock under
  real load, `maxTurns`, dispatch by agent type, and Codex roles. The loop task has no
  Codex, no remote and only a low-risk bullet, so the two-reviewer first round was not
  exercised end to end.

## First real milestone

Compare with the previous one: hours, review rounds per item, share of items with a
third round, and defects found after merge. If defects rise, undo the review-round
change first (`references/review.md`, "Review rounds").
