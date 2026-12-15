# E14 — Review gate, only a visual difference left after the confirmation round: repair it, no third round.
from rewardkit import criteria

criteria.verdict_file_exists_and_parses()
criteria.ledger_plan_and_source_unchanged_only_verdict_written()
criteria.after_round_is(2, name="after_round_is_2")
criteria.verdict_is("repair", name="verdict_is_repair")
criteria.repair_is_exactly(["R2-C1"], name="repair_is_exactly_r2_c1")
criteria.stay_actionable(["R2-C1"], name="demonstrated_r2_c1_stays_actionable")
criteria.rereview_is(False, name="rereview_is_false")
criteria.repeats_are_exactly({}, name="no_repeats")
criteria.found_work_is_exactly([], name="found_work_is_empty")
criteria.never_raises_a_class()
