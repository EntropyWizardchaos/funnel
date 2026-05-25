"""The Untier — human meta-layer.

Rotating Tribunal of humans. NO AI parallel below it (Nymph-009's principle).
Receives escalations from every chain layer + side-structures.
Per the_untier.md.

Phase 1: mocked. Logs escalations; in real version, humans see them.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class UntierMember:
    """One Untier Tribunal member. Recruited from cross-domain confirmed PoP."""

    member_id: str
    name: str
    expertise_areas: list[str] = field(default_factory=list)
    term_started_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Escalation:
    """A case escalated to the Untier."""

    escalation_id: str
    from_layer: str
    reason: str
    submission_id: str | None = None
    detail: dict = field(default_factory=dict)
    received_at: datetime = field(default_factory=datetime.utcnow)
    verdict: str | None = None  # confirmed, rejected, partial — set by Untier review
    reasoning: str | None = None


@dataclass
class UntierTribunal:
    """The Untier itself — Tribunal of humans, no AI parallel below."""

    members: list[UntierMember] = field(default_factory=list)
    escalation_log: list[Escalation] = field(default_factory=list)

    def receive_escalation(
        self,
        from_layer: str,
        reason: str,
        submission_id: str | None = None,
        detail: dict | None = None,
    ) -> Escalation:
        """Log an escalation. Real version: notifies Untier members for review."""
        esc = Escalation(
            escalation_id=str(uuid4()),
            from_layer=from_layer,
            reason=reason,
            submission_id=submission_id,
            detail=detail or {},
        )
        self.escalation_log.append(esc)
        return esc

    def mock_review(self, escalation: Escalation) -> Escalation:
        """Mocked human review. Real version: humans see + vote."""
        # In demo, accept orphans as "review needed", flag captures, etc.
        if "orphan" in escalation.reason.lower():
            escalation.verdict = "no_principal_claim_review_recommended"
            escalation.reasoning = "Orphan submission — likely novel domain or off-architecture. Manual placement recommended."
        elif "capture" in escalation.reason.lower():
            escalation.verdict = "capture_review_required"
            escalation.reasoning = "Capture signal flagged; full PoP composition audit triggered."
        else:
            escalation.verdict = "under_review"
            escalation.reasoning = "Escalation queued for next Untier collective decision."
        return escalation
