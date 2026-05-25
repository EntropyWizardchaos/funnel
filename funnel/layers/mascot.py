"""The Mascot — Layer 1.

User-facing AI sprite. Identity verification + Flight Recorder (trajectory signature).
Per Mascot_v3.md.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from funnel.layers.base import Layer, LayerResult
from funnel.submission import LayerEval, ScoreStack, Submission


@dataclass
class TrajectorySignature:
    """Mascot's Flight Recorder — submission history pattern for the user.

    Used downstream as immune signal (Mascot_v2 framing).
    """

    mascot_id: str
    submissions_count: int
    first_submission_at: datetime
    typical_subdomains: list[str] = field(default_factory=list)
    rate_anomaly: bool = False  # too-fast submission pattern flag
    manufactured_history_flag: bool = False


@dataclass
class MockMascotProfile:
    """Mocked user identity for the demo."""

    mascot_id: str
    user_name: str
    submissions: list[str] = field(default_factory=list)
    typical_subdomains: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)


class Mascot(Layer):
    """Layer 1: user-facing identity + Flight Recorder.

    Verifies the user, attaches identity-confidence, generates trajectory signature.
    Does NOT evaluate the submission's content — just the provenance.
    """

    name = "mascot"

    def __init__(self, profile: MockMascotProfile) -> None:
        self.profile = profile

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        submission.mascot_id = self.profile.mascot_id
        submission.log_pathway(
            self.name,
            "submission_intake",
            {"mascot_id": self.profile.mascot_id, "user": self.profile.user_name},
        )

        identity_confidence = self._verify_identity()
        trajectory = self._build_trajectory()

        flags: list[str] = []
        if trajectory.rate_anomaly:
            flags.append("rate_anomaly")
        if trajectory.manufactured_history_flag:
            flags.append("manufactured_history")

        eval_ = LayerEval(
            layer=self.name,
            score=identity_confidence,
            reasoning=(
                f"identity={identity_confidence:.2f}; "
                f"prior_submissions={trajectory.submissions_count}; "
                f"typical_subdomains={trajectory.typical_subdomains[:3] or 'none'}"
            ),
            flags=flags,
            extras={
                "trajectory_signature": {
                    "submissions_count": trajectory.submissions_count,
                    "typical_subdomains": trajectory.typical_subdomains,
                    "rate_anomaly": trajectory.rate_anomaly,
                    "manufactured_history": trajectory.manufactured_history_flag,
                }
            },
        )

        # Track this submission in Mascot history
        self.profile.submissions.append(submission.submission_id)

        return LayerResult(eval=eval_, route_to=["principal"])

    def _verify_identity(self) -> float:
        """Mocked identity check. Real version: cryptographic + behavioral."""
        if self.profile.submissions:
            return 0.95  # known user
        return 0.7  # first-time user (legitimate but not yet validated)

    def _build_trajectory(self) -> TrajectorySignature:
        return TrajectorySignature(
            mascot_id=self.profile.mascot_id,
            submissions_count=len(self.profile.submissions),
            first_submission_at=self.profile.created_at,
            typical_subdomains=list(self.profile.typical_subdomains),
            rate_anomaly=False,  # mocked: no anomaly detection
            manufactured_history_flag=False,
        )
