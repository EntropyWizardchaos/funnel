"""The PoP (Pool of Professionals) — Layer 6.

Human judgment AND discovery. Where the field works the field.
Per PoP_v2.md.

For Phase 1 demo, "human votes" are simulated via rule-based decisions on the
upstream score-stack. Real version: actual humans vote via UI.

Discovery-stays-human is encoded by tracking the verification-vs-discovery time
budget per PoP roster — Aide-flood triggers throttling at upstream Staff.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from uuid import uuid4

from funnel.layers.base import Layer, LayerResult
from funnel.submission import AideReport, LayerEval, ScoreStack, Submission, Verdict


@dataclass
class PoPMember:
    """One human PoP member. Mocked for the demo."""

    member_id: str
    name: str
    expertise_tags: list[str] = field(default_factory=list)
    voting_history: list[dict[str, Any]] = field(default_factory=list)
    rotated_in_at: datetime = field(default_factory=datetime.utcnow)
    is_battlefield_general: bool = False  # came up via Battlefield → Professor → PoP pipeline


@dataclass
class PoPRoster(Layer):
    """One PoP roster per subdomain.

    Voting is public; reasoning logged; capture-watch enforced (not in demo).
    """

    subdomain: str
    members: list[PoPMember] = field(default_factory=list)
    quorum: int = 3
    discovery_time_pct: float = 0.5  # half of PoP capacity reserved for discovery work
    aide_flood_threshold: int = 5  # if pending Aide reports exceed this, flag throttle to Staff

    pending_aide_reports: list[AideReport] = field(default_factory=list)

    @property
    def name(self) -> str:  # type: ignore[override]
        return f"pop:{self.subdomain}"

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        # Use score-stack to drive simulated votes
        staff_eval = next((e for e in reversed(score_stack.evals) if e.layer.startswith("staff:")), None)
        if staff_eval is None:
            # No staff eval reached us — escalate to Untier
            eval_ = LayerEval(
                layer=self.name,
                score=0.0,
                reasoning="no Staff evaluation in score-stack; cannot vote",
                flags=["missing_upstream"],
            )
            return LayerResult(eval=eval_, escalations=["untier_missing_upstream"], halt=True)

        composite = staff_eval.score
        is_novel = staff_eval.extras.get("is_novel_shaped", False)

        # Simulate per-member votes
        votes: list[dict[str, Any]] = []
        for member in self.members[: self.quorum] if len(self.members) >= self.quorum else self.members:
            v = self._simulate_vote(member, submission, composite, is_novel)
            votes.append(v)
            member.voting_history.append({
                "submission_id": submission.submission_id,
                "verdict": v["verdict"],
                "reasoning": v["reasoning"],
                "at": datetime.utcnow().isoformat(),
            })

        confirm_count = sum(1 for v in votes if v["verdict"] == Verdict.CONFIRM)
        challenge_count = sum(1 for v in votes if v["verdict"] == Verdict.CHALLENGE)
        request_count = sum(1 for v in votes if v["verdict"] == Verdict.REQUEST_DATA)

        # Majority confirm = confirmed
        verdict: Verdict
        if confirm_count > len(votes) / 2:
            verdict = Verdict.CONFIRM
        elif challenge_count > len(votes) / 2:
            verdict = Verdict.CHALLENGE
        elif request_count > 0:
            verdict = Verdict.REQUEST_DATA
        else:
            verdict = Verdict.PENDING

        flags: list[str] = []
        # Discovery-erosion watch
        if len(self.pending_aide_reports) > self.aide_flood_threshold:
            flags.append("aide_flood_throttle_required")

        # If novelty-flagged AND PoP confirms, that's a SURPRISE — feed back to Staff
        # for self-calibration (closes Iris's surprise-rate loop).
        surprise_signal = is_novel and verdict == Verdict.CONFIRM

        submission.log_pathway(
            self.name,
            "pop_vote_complete",
            {
                "verdict": verdict.value,
                "votes": [
                    {"member": v["member"], "verdict": v["verdict"].value, "reasoning": v["reasoning"]}
                    for v in votes
                ],
                "surprise_signal": surprise_signal,
            },
        )

        eval_ = LayerEval(
            layer=self.name,
            score={
                Verdict.CONFIRM: 1.0,
                Verdict.REQUEST_DATA: 0.5,
                Verdict.PENDING: 0.3,
                Verdict.CHALLENGE: 0.0,
            }[verdict],
            reasoning=(
                f"verdict={verdict.value} | "
                f"confirms={confirm_count} challenges={challenge_count} requests={request_count} | "
                f"novel_flagged={is_novel} surprise={surprise_signal}"
            ),
            flags=flags,
            extras={
                "verdict": verdict.value,
                "votes": votes,
                "surprise_signal": surprise_signal,
            },
        )

        # If novelty-confirmed, generate calibration feedback to Staff
        from funnel.submission import ConnectionReport

        connection_reports: list[ConnectionReport] = []
        if surprise_signal:
            connection_reports.append(
                ConnectionReport(
                    from_layer=self.name,
                    to_layer=staff_eval.layer,
                    pattern="surprise_rate_signal",
                    evidence_submission_ids=[submission.submission_id],
                    severity=0.8,
                    description=(
                        f"PoP confirmed novelty-flagged submission. "
                        f"Staff should update gap profile."
                    ),
                )
            )

        return LayerResult(
            eval=eval_,
            route_to=[],
            connection_reports=connection_reports,
            halt=True,  # chain ends at PoP
            halt_reason=f"chain complete with verdict={verdict.value}",
        )

    def _simulate_vote(
        self,
        member: PoPMember,
        submission: Submission,
        composite: float,
        is_novel: bool,
    ) -> dict[str, Any]:
        """Mocked human voting — rule-based.

        Real version: actual human reads submission + score-stack + Aide reports.
        """
        # Battlefield Generals weight novelty higher (they cracked their way in)
        novelty_weight = 0.3 if member.is_battlefield_general else 0.15

        # Calcified-consensus check: if all senior members vote together, novelty needs strong signal
        score = composite + (novelty_weight if is_novel else 0.0)

        if score > 0.55:
            verdict = Verdict.CONFIRM
            reasoning = f"composite={composite:.2f} + novelty_weight={novelty_weight if is_novel else 0.0:.2f} = pass"
        elif score < 0.25:
            verdict = Verdict.CHALLENGE
            reasoning = f"composite={composite:.2f}; insufficient signal"
        else:
            verdict = Verdict.REQUEST_DATA
            reasoning = f"composite={composite:.2f}; need more data to decide"

        return {
            "member": member.name,
            "verdict": verdict,
            "reasoning": reasoning,
        }
