"""The Professor — Layer 4.

Domain-area integrator within a sub-field. Default-present + growable.
Per Layers/Professor.md.

Substrate is human-heavy (Battlefield Generals + PoP rotations); AI assistant
surfaces cross-subdomain patterns for the human Professor to investigate.
For Phase 1 demo, we run the AI-assistant logic only and mark the human-touch
points explicitly.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from funnel.layers.base import Layer, LayerResult
from funnel.submission import ConnectionReport, LayerEval, ScoreStack, Submission
from funnel.utils import keyword_score


@dataclass
class Professor(Layer):
    """One Professor per domain-area within a sub-field.

    e.g., under Physics DH: Cosmology Professor, Particle Physics Professor.
    """

    parent_principal: str
    parent_sub_field: str
    domain_area: str  # e.g., "cosmology"
    subdomains: list[str] = field(default_factory=list)  # e.g., ["dark_matter", "cmb", "galaxy_formation"]
    domain_area_keywords: list[str] = field(default_factory=list)
    subdomain_keywords: dict[str, list[str]] = field(default_factory=dict)
    deployed_generals: list[str] = field(default_factory=list)  # Battlefield deployment roster
    integration_gap_profile: list[str] = field(default_factory=list)  # cross-subdomain patterns this Prof doesn't recognize

    @property
    def name(self) -> str:  # type: ignore[override]
        return f"professor:{self.parent_principal}:{self.parent_sub_field}:{self.domain_area}"

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        full_text = f"{submission.title} {submission.body}".lower()

        # Domain-area integration check — does this touch the integration-level frontier?
        da_score = self._keyword_score(full_text, self.domain_area_keywords)

        # Pick best subdomain under me
        best_subdomain = None
        best_sd_score = 0.0
        subdomain_scores: dict[str, float] = {}
        for sd in self.subdomains:
            kws = self.subdomain_keywords.get(sd, [])
            s = self._keyword_score(full_text, kws)
            subdomain_scores[sd] = s
            if s > best_sd_score:
                best_sd_score = s
                best_subdomain = sd

        # Integration-level gap detection (multi-subdomain pattern not in profile)
        flags: list[str] = []
        cross_subdomain_hits = sum(1 for s in subdomain_scores.values() if s > 0.05)
        if cross_subdomain_hits >= 2:
            flags.append("cross_subdomain_integration")

        # Note the integration-level gap: if NO subdomain matches but the
        # domain-area touch score is high, this is potentially a novel pattern
        # at the integration level (Iris's gap-as-detector at Professor scope).
        if da_score > 0.1 and best_sd_score < 0.05:
            flags.append("integration_gap_candidate")

        if best_subdomain is None:
            best_subdomain = self.subdomains[0] if self.subdomains else "general"

        submission.log_pathway(
            self.name,
            "professor_integration",
            {
                "domain_area": self.domain_area,
                "domain_area_score": da_score,
                "routed_to_subdomain": best_subdomain,
                "subdomain_scores": subdomain_scores,
                "deployed_generals_count": len(self.deployed_generals),
            },
        )

        connection_reports: list[ConnectionReport] = []
        if cross_subdomain_hits >= 2:
            # Aggregate cross-subdomain pattern → upstream report to DH
            connection_reports.append(
                ConnectionReport(
                    from_layer=self.name,
                    to_layer=f"dh:{self.parent_principal}:{self.parent_sub_field}",
                    pattern="cross_subdomain_integration",
                    evidence_submission_ids=[submission.submission_id],
                    severity=min(1.0, cross_subdomain_hits / 5.0),
                    description=(
                        f"Submission touches {cross_subdomain_hits} subdomains under "
                        f"{self.domain_area}: {[k for k, v in subdomain_scores.items() if v > 0.05]}"
                    ),
                )
            )

        eval_ = LayerEval(
            layer=self.name,
            score=max(da_score, best_sd_score),
            reasoning=(
                f"domain_area={self.domain_area} score={da_score:.2f}; "
                f"routed to subdomain={best_subdomain} (score={best_sd_score:.2f}); "
                f"cross-subdomain hits={cross_subdomain_hits}"
            ),
            flags=flags,
            routed_to=[f"staff:{self.parent_principal}:{self.parent_sub_field}:{self.domain_area}:{best_subdomain}"],
            extras={
                "subdomain_scores": subdomain_scores,
                "cross_subdomain_hits": cross_subdomain_hits,
            },
        )

        return LayerResult(
            eval=eval_,
            route_to=[f"staff:{self.parent_principal}:{self.parent_sub_field}:{self.domain_area}:{best_subdomain}"],
            connection_reports=connection_reports,
        )

    def _keyword_score(self, text: str, keywords: list[str]) -> float:
        return keyword_score(keywords, text)
