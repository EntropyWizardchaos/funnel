"""The Growth mechanism — emergent layer creation from accumulated geometry.

Per the_growth.md: new Principals, DHs, Professors, Staff emerge when
accumulated connection reports cross three thresholds:

1. Statistical (volume + similarity of signals)
2. Peer (sibling-layer review)
3. Untier (human meta-review)

Phase 1: scaffold + threshold check; emergence itself is a manual step
(in production, the system proposes new nodes for human + Untier review).
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from funnel.submission import ConnectionReport


@dataclass
class GrowthProposal:
    """A proposal for emergent layer creation, surfaced from accumulated signals."""

    proposed_layer: str  # "principal", "dh", "professor", "staff"
    proposed_name: str
    evidence_reports: list[ConnectionReport]
    statistical_score: float
    peer_review_score: float | None = None
    untier_review_score: float | None = None

    @property
    def all_three_thresholds_met(self) -> bool:
        return (
            self.statistical_score >= 0.5
            and (self.peer_review_score or 0.0) >= 0.5
            and (self.untier_review_score or 0.0) >= 0.5
        )


@dataclass
class GrowthEngine:
    """Watches connection-report streams and proposes emergent creation."""

    statistical_threshold: float = 0.5
    min_evidence_count: int = 5
    accumulated_reports: list[ConnectionReport] = field(default_factory=list)

    def ingest(self, report: ConnectionReport) -> None:
        self.accumulated_reports.append(report)

    def assess(self) -> list[GrowthProposal]:
        """Look for patterns in accumulated reports that suggest emergent creation."""
        proposals: list[GrowthProposal] = []

        # Group reports by (pattern, to_layer)
        groups: dict[tuple[str, str], list[ConnectionReport]] = {}
        for r in self.accumulated_reports:
            key = (r.pattern, r.to_layer)
            groups.setdefault(key, []).append(r)

        for (pattern, to_layer), reports in groups.items():
            if len(reports) < self.min_evidence_count:
                continue
            severity_avg = sum(r.severity for r in reports) / len(reports)
            if severity_avg < self.statistical_threshold:
                continue

            # Pattern → proposed layer mapping
            proposed_layer, proposed_name = self._pattern_to_proposal(pattern, to_layer)
            if proposed_layer is None:
                continue

            proposals.append(
                GrowthProposal(
                    proposed_layer=proposed_layer,
                    proposed_name=proposed_name,
                    evidence_reports=reports,
                    statistical_score=severity_avg,
                )
            )
        return proposals

    def _pattern_to_proposal(self, pattern: str, to_layer: str) -> tuple[str | None, str]:
        if pattern == "gap_detected":
            # Multiple gap-detected at same layer → new subdomain forming
            return ("staff", f"emergent_staff_from_{to_layer}")
        if pattern == "cross_subdomain_integration":
            # Cross-subdomain pattern at Professor layer → potentially new domain-area
            return ("professor", f"emergent_professor_from_{to_layer}")
        if pattern == "multi_claim":
            # Repeated multi-claim → possibly missing Principal at intersection
            return ("principal", "emergent_principal_for_cross_field_pattern")
        return (None, "")
