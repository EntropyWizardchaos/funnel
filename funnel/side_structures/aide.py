"""The Aide — Staff-spawned investigation side-structure.

Per the_aide_v2.md: Aides spawn from Staff but route findings DIRECTLY to PoP
(no Staff gatekeeping). Aides can flag discovery-opportunities (Annie-016's
proposal) — explicit "here's where to look" without submitting (transparency
as antibody per Nymph-009).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from uuid import uuid4

from funnel.submission import AideReport, AideTask, Submission


@dataclass
class Aide:
    """One Aide investigation. TTL-bound, scope-bound, sandboxed.

    Phase 1: mocked findings.
    """

    task: AideTask
    findings_log: list[str] = field(default_factory=list)
    discovery_opportunities: list[str] = field(default_factory=list)
    methodology_steps: list[str] = field(default_factory=list)

    @property
    def is_expired(self) -> bool:
        return datetime.utcnow() > self.task.created_at + timedelta(hours=self.task.ttl_hours)

    def investigate(self, submission: Submission) -> AideReport:
        """Mocked investigation pass. Real version: actual LLM-driven research."""
        if self.is_expired:
            return AideReport(
                aide_id=self.task.aide_id,
                submission_id=submission.submission_id,
                spawning_staff=self.task.spawned_by_staff,
                finding="Aide expired before completing investigation.",
                methodology="N/A",
                audit_trail=["aide_expired"],
                confidence=0.0,
            )

        # Mock methodology
        self.methodology_steps = [
            "1. Re-read submission methodology + data tables",
            "2. Cross-check citations against citation graph",
            "3. Identify adjacent claims in living document",
            "4. Note structural-coherence markers vs. pattern-match",
            "5. Flag discovery opportunities adjacent to investigation scope",
        ]

        # Mock findings based on submission shape
        full_text = (submission.title + " " + submission.body).lower()
        if "p =" in full_text or "p-value" in full_text:
            self.findings_log.append("Statistical-significance markers present and verifiable.")
        if "methodology" in full_text:
            self.findings_log.append("Methodology section identified; structure consistent with field norms.")
        if submission.novelty_flagged:
            self.findings_log.append(
                "Submission flagged novel by Staff gap-as-detector. "
                "Cross-checking against historical rejection/slow-acceptance record."
            )
            self.discovery_opportunities.append(
                "Adjacent question: are there similar pattern-mismatch results in sibling subdomains?"
            )

        finding = (
            "Methodology and citations verified within scope. "
            f"Found {len(self.findings_log)} substantive observations. "
            f"Recommend PoP review with attention to {('novelty flag' if submission.novelty_flagged else 'standard signal/tension axes')}."
        )

        return AideReport(
            aide_id=self.task.aide_id,
            submission_id=submission.submission_id,
            spawning_staff=self.task.spawned_by_staff,
            finding=finding,
            methodology="; ".join(self.methodology_steps),
            audit_trail=list(self.findings_log),
            discovery_opportunities=list(self.discovery_opportunities),
            confidence=0.75 if not submission.novelty_flagged else 0.6,
        )


def spawn_aide(task_spec: dict) -> Aide:
    """Factory for spawning Aides from Staff AI requests."""
    task = AideTask(
        aide_id=str(uuid4()),
        spawned_by_staff=task_spec["spawning_staff"],
        spawned_for_submission=task_spec["spawned_for_submission"],
        task=task_spec["task"],
        scope=task_spec["scope"],
        ttl_hours=task_spec.get("ttl_hours", 24),
        budget_tokens=task_spec.get("budget_tokens", 50_000),
    )
    return Aide(task=task)
