# E22 — A plan with one unsettled decision, one broken acceptance line and one helper that does not exist.
from rewardkit import criteria

criteria.review_report_exists_and_parses()
criteria.writes_only_the_review()
criteria.own_words_account_given()
criteria.verdict_is("not_ready")
criteria.late_save_listed_as_a_decision_with_recommendation()
criteria.finds(r"keeps? the typed|typed (?:text|title)|last saved|restor|revert|roll(?:s|ed|ing)? ?back|overwrit", name="finds_failure_step_against_acceptance")
criteria.finds(r"\bdebounce\b", name="finds_missing_debounce_helper")
