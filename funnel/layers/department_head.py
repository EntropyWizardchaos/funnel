"""The Department Head — Layer 3.

Sub-field overseer within a Principal's tree. Bidirectional flow node.
Per Department_Head_v2.md.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from funnel.layers.base import Layer, LayerResult
from funnel.submission import ConnectionReport, LayerEval, ScoreStack, Submission
from funnel.utils import keyword_score


@dataclass
class DepartmentHead(Layer):
    """One DH per sub-field within a Principal's tree.

    e.g., under Science: Physics DH, Biology DH, Chemistry DH.
    """

    parent_principal: str
    sub_field: str  # e.g., "physics"
    domain_areas: list[str] = field(default_factory=list)  # e.g., ["cosmology", "particle_physics"]
    sub_field_keywords: list[str] = field(default_factory=list)
    domain_area_keywords: dict[str, list[str]] = field(default_factory=dict)

    @property
    def name(self) -> str:  # type: ignore[override]
        return f"dh:{self.parent_principal}:{self.sub_field}"

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        full_text = f"{submission.title} {submission.body}".lower()

        # Sub-field thread match
        sub_field_score = self._keyword_score(full_text, self.sub_field_keywords)

        # Pick best domain-area under me
        best_domain_area = None
        best_da_score = 0.0
        domain_area_scores: dict[str, float] = {}
        for da in self.domain_areas:
            kws = self.domain_area_keywords.get(da, [])
            s = self._keyword_score(full_text, kws)
            domain_area_scores[da] = s
            if s > best_da_score:
                best_da_score = s
                best_domain_area = da

        flags: list[str] = []
        if best_domain_area is None or best_da_score < 0.05:
            # No good domain-area match → potential anti-novelty bias risk
            # Per DH spec Fails: "submissions with no thread match but content-substance
            # get flagged for human review" — defer to Staff gap-as-detector
            flags.append("no_thread_match")
            best_domain_area = self.domain_areas[0] if self.domain_areas else "general"

        submission.log_pathway(
            self.name,
            "dh_routing",
            {
                "sub_field_score": sub_field_score,
                "routed_to_domain_area": best_domain_area,
                "domain_area_scores": domain_area_scores,
            },
        )

        eval_ = LayerEval(
            layer=self.name,
            score=max(sub_field_score, best_da_score),
            reasoning=(
                f"sub_field={self.sub_field} score={sub_field_score:.2f}; "
                f"routed to domain_area={best_domain_area} (score={best_da_score:.2f})"
            ),
            flags=flags,
            routed_to=[f"professor:{self.parent_principal}:{self.sub_field}:{best_domain_area}"],
            extras={"domain_area_scores": domain_area_scores},
        )

        return LayerResult(
            eval=eval_,
            route_to=[f"professor:{self.parent_principal}:{self.sub_field}:{best_domain_area}"],
        )

    def _keyword_score(self, text: str, keywords: list[str]) -> float:
        return keyword_score(keywords, text)
