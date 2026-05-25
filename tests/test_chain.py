"""Smoke tests for the chain.

Run:
    python -m pytest tests/   # or
    python -m tests.test_chain
"""

from __future__ import annotations

import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except (AttributeError, Exception):
    pass


def test_sparc_submission_reaches_pop_with_novelty_flag() -> None:
    from examples.sparc_submission import build_chain, build_sparc_submission

    chain = build_chain()
    submission = build_sparc_submission()
    result = chain.submit(submission)

    # Mascot evaluated
    mascot_eval = result.score_stack.by_layer("mascot")
    assert mascot_eval is not None, "Mascot should have evaluated"
    assert mascot_eval.score > 0.5, "Known user should have decent identity confidence"

    # Tribunal claimed by at least Science
    tribunal_eval = result.score_stack.by_layer("principal_tribunal")
    assert tribunal_eval is not None, "Tribunal should have evaluated"
    claims = tribunal_eval.extras.get("claims", [])
    claim_names = [c[0] for c in claims]
    assert "Science" in claim_names, f"Science should claim SPARC; got {claim_names}"

    # Gap-as-detector should fire at Staff
    staff_eval = next(
        (e for e in result.score_stack.evals if e.layer.startswith("staff:")),
        None,
    )
    assert staff_eval is not None, "Staff should have evaluated"
    assert "novelty_protection_track" in staff_eval.flags, (
        f"SPARC should trigger gap-as-detector; flags={staff_eval.flags}"
    )

    # PoP should reach a verdict
    pop_eval = next(
        (e for e in result.score_stack.evals if e.layer.startswith("pop:")),
        None,
    )
    assert pop_eval is not None, "PoP should have evaluated"
    assert pop_eval.extras.get("verdict") in ("confirm", "request_data", "challenge")

    # Aide should have spawned for novelty-flagged submission
    assert len(result.aide_reports) >= 1, "Staff should have spawned at least one Aide"

    # Connection reports should include gap_detected from Staff -> Professor
    gap_reports = [
        cr for cr in result.connection_reports if cr.pattern == "gap_detected"
    ]
    assert gap_reports, "Gap-detected connection report should be generated"


def test_alien_cascade_claims_multiple_principals() -> None:
    from examples.alien_cascade import build_alien_submission, build_multi_principal_chain

    chain = build_multi_principal_chain()
    submission = build_alien_submission()
    result = chain.submit(submission)

    tribunal_eval = result.score_stack.by_layer("principal_tribunal")
    assert tribunal_eval is not None
    claims = tribunal_eval.extras.get("claims", [])
    claim_names = [c[0] for c in claims]
    assert len(claim_names) >= 2, (
        f"Alien-life submission should multi-claim; got {claim_names}"
    )
    assert "Science" in claim_names
    assert "Ethics" in claim_names

    # Multi-claim should produce a lateral connection report
    multi_claim_reports = [
        cr for cr in result.connection_reports if cr.pattern == "multi_claim"
    ]
    assert multi_claim_reports, "multi_claim connection report should be generated"


def test_orphan_submission_escalates_to_untier() -> None:
    """A submission no Principal claims should escalate to Untier."""
    from examples.sparc_submission import build_chain
    from funnel.submission import Submission

    chain = build_chain()
    orphan = Submission(
        title="Untitled",
        body="zxcvbnm lkjhgfdsa qwertyuiop. Random nonsense without keywords.",
        authors=["unknown"],
    )
    result = chain.submit(orphan)

    assert result.halted_at is not None
    assert "orphan" in (result.halt_reason or "").lower()
    assert chain.untier.escalation_log, "Untier should receive escalation"
    assert any(
        "orphan" in esc.reason.lower() for esc in chain.untier.escalation_log
    )


def test_score_stack_summary_is_readable() -> None:
    from examples.sparc_submission import build_chain, build_sparc_submission

    chain = build_chain()
    result = chain.submit(build_sparc_submission())
    summary = result.score_stack.summary()
    assert "mascot" in summary
    assert "principal_tribunal" in summary
    assert "pop:" in summary


if __name__ == "__main__":
    tests = [
        ("SPARC reaches PoP with novelty flag", test_sparc_submission_reaches_pop_with_novelty_flag),
        ("Alien cascade claims multiple Principals", test_alien_cascade_claims_multiple_principals),
        ("Orphan escalates to Untier", test_orphan_submission_escalates_to_untier),
        ("Score stack summary readable", test_score_stack_summary_is_readable),
    ]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  PASS  {name}")
        except AssertionError as e:
            print(f"  FAIL  {name}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR {name}: {type(e).__name__}: {e}")
            failed += 1
    print()
    print(f"{len(tests) - failed} / {len(tests)} passed")
    sys.exit(0 if failed == 0 else 1)
