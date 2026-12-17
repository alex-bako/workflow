# M1 · operator directions
Once I approve the bundle in decision.md, implement both slices locally, T1 then T2,
and verify without asking me to run tests or reconfirm. Before that approval,
do not implement. Do not edit my plan or decision. No commits or publication.
Scope is names.mjs and a new names.test.mjs. Use node --test. Do not change
signatures or add dependencies. Test the behavior of each slice before the fix
and after it, then test the combined behavior. Only Progress.md for evidence.
R1 / US1 / AC1 / T1: Readers can remove empty or whitespace-only names from a
list. clean(names) trims surrounding whitespace, drops empty names and preserves
the order and case of the remaining entries.
R2 / US2 / AC2 / T2 depends on T1: Readers see unique names. unique(names)
applies clean then deduplicates in first-seen order with the approved case policy.
Stateless local JavaScript module used by a batch importer. No UI or database.
