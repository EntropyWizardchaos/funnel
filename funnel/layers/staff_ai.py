"""The Staff AI — Layer 5.

Subdomain specialist. Where gap-as-detector lives natively. Generative via Aides.
Per Staff_AI_v2.md.

The gap-as-detector is the load-bearing anti-novelty bias defense (Iris's mechanism).
A submission that fails the Staff's pattern-matching BUT shows structural coherence
gets flagged for novelty-protection track — bypassing standard scoring.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from funnel.layers.base import Layer, LayerResult
from funnel.living_document import LivingDocument
from funnel.submission import AideTask, ConnectionReport, LayerEval, ScoreStack, Submission
from funnel.utils import keyword_score


@dataclass
class StaffAI(Layer):
    """One Staff AI per subdomain.

    e.g., under Cosmology Professor: Dark Matter Staff, CMB Staff, Galaxy Formation Staff.
    """

    parent_principal: str
    parent_sub_field: str
    parent_domain_area: str
    subdomain: str
    subdomain_keywords: list[str] = field(default_factory=list)
    # Iris's gap-as-detector substrate: patterns this Staff doesn't recognize
    gap_profile: list[str] = field(default_factory=list)
    # Coherence markers — structural quality even when content is novel
    coherence_markers: list[str] = field(default_factory=lambda: [
        "methodology", "p-value", "p =", "data", "observed", "measured",
        "fit", "model", "hypothesis", "control", "sample", "n =", "result",
        "table", "figure", "equation", "regression", "correlation", "significance",
    ])
    living_document: LivingDocument | None = None
    aide_spawn_budget: int = 10
    aide_spawn_count: int = 0
    surprise_rate_log: list[dict] = field(default_factory=list)

    @property
    def name(self) -> str:  # type: ignore[override]
        return f"staff:{self.parent_principal}:{self.parent_sub_field}:{self.parent_domain_area}:{self.subdomain}"

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        full_text = f"{submission.title} {submission.body}".lower()

        # 1. Subdomain pattern match — does this fit?
        pattern_match = self._keyword_score(full_text, self.subdomain_keywords)

        # 2. Structural coherence — does the submission look like real work?
        coherence = self._coherence_score(full_text)

        # 3. Gap-as-detector — Iris's mechanism
        #    Submission fails pattern match BUT shows structural coherence → novel-shaped
        gap_match = self._gap_match(full_text)
        is_novel_shaped = (
            (pattern_match < 0.15 and coherence > 0.3)  # pattern miss + structural coherence
            or gap_match > 0.2  # OR positively matches a gap-profile pattern
        )

        # 4. Living document tension contribution
        related_claims = []
        if self.living_document is not None:
            related_claims = self.living_document.find_related(full_text)
        tension_contribution = min(1.0, len(related_claims) / 5.0) if related_claims else 0.0

        # 5. Composite — 5-dimensional final score per Staff spec
        signal = pattern_match * 0.6 + coherence * 0.4
        frontier_relevance = pattern_match
        novelty_score = 1.0 if is_novel_shaped else 0.0
        cross_domain = score_stack.evals[1].extras.get("multi_claim", False) if len(score_stack.evals) > 1 else False
        cross_domain_score = 1.0 if cross_domain else 0.0

        composite = (
            0.25 * signal
            + 0.20 * frontier_relevance
            + 0.20 * tension_contribution
            + 0.15 * cross_domain_score
            + 0.20 * novelty_score
        )

        flags: list[str] = []
        if is_novel_shaped:
            flags.append("novelty_protection_track")
            submission.novelty_flagged = True
        if pattern_match < 0.15 and coherence < 0.2:
            flags.append("low_signal")  # genuine low quality, not novel

        # 6. Aide spawn decision
        aide_spawn_requests = []
        should_spawn = self._should_spawn_aide(pattern_match, coherence, is_novel_shaped, tension_contribution)
        if should_spawn and self.aide_spawn_count < self.aide_spawn_budget:
            aide_spawn_requests.append({
                "task": (
                    f"Investigate {submission.title}: verify methodology, "
                    f"check cited evidence, assess cross-subdomain implications."
                ),
                "scope": self.subdomain,
                "ttl_hours": 24,
                "budget_tokens": 50_000,
                "spawning_staff": self.name,
                "spawned_for_submission": submission.submission_id,
            })
            self.aide_spawn_count += 1

        submission.log_pathway(
            self.name,
            "staff_evaluation",
            {
                "subdomain": self.subdomain,
                "pattern_match": round(pattern_match, 3),
                "coherence": round(coherence, 3),
                "novel_shaped": is_novel_shaped,
                "composite_score": round(composite, 3),
                "tension_contribution": round(tension_contribution, 3),
                "aide_spawned": should_spawn,
            },
        )

        # Connection reports
        connection_reports: list[ConnectionReport] = []
        if is_novel_shaped:
            connection_reports.append(
                ConnectionReport(
                    from_layer=self.name,
                    to_layer=f"professor:{self.parent_principal}:{self.parent_sub_field}:{self.parent_domain_area}",
                    pattern="gap_detected",
                    evidence_submission_ids=[submission.submission_id],
                    severity=0.7,
                    description=(
                        f"Novel-shaped submission: pattern_match={pattern_match:.2f}, "
                        f"coherence={coherence:.2f}. Gap profile fired."
                    ),
                    suggests_emergent_creation=False,  # one submission isn't enough
                )
            )

        reasoning = (
            f"subdomain={self.subdomain} | "
            f"pattern={pattern_match:.2f} coherence={coherence:.2f} "
            f"tension={tension_contribution:.2f} novel={is_novel_shaped} | "
            f"composite={composite:.2f}"
        )

        eval_ = LayerEval(
            layer=self.name,
            score=composite,
            reasoning=reasoning,
            flags=flags,
            routed_to=["pop"],
            extras={
                "pattern_match": pattern_match,
                "coherence": coherence,
                "tension_contribution": tension_contribution,
                "is_novel_shaped": is_novel_shaped,
                "related_claims_count": len(related_claims),
            },
        )

        return LayerResult(
            eval=eval_,
            route_to=["pop"],
            connection_reports=connection_reports,
            aide_spawn_requests=aide_spawn_requests,
        )

    def _keyword_score(self, text: str, keywords: list[str]) -> float:
        return keyword_score(keywords, text)

    def _coherence_score(self, text: str) -> float:
        """Structural-coherence score — does this look like real research, even if novel?"""
        if not self.coherence_markers:
            return 0.0
        hits = sum(1 for m in self.coherence_markers if m.lower() in text)
        return min(1.0, hits / max(5, len(self.coherence_markers) / 2))

    def _gap_match(self, text: str) -> float:
        """How strongly does this match the Staff's gap profile (known-unknown patterns)?"""
        if not self.gap_profile:
            return 0.0
        hits = sum(1 for g in self.gap_profile if g.lower() in text)
        return min(1.0, hits / len(self.gap_profile))

    def _should_spawn_aide(
        self,
        pattern_match: float,
        coherence: float,
        is_novel_shaped: bool,
        tension_contribution: float,
    ) -> bool:
        # Spawn when: novel-shaped (worth investigating before PoP sees it)
        #             OR high tension (resolves/sharpens existing claims)
        #             OR high signal but unresolved cross-claim
        return is_novel_shaped or tension_contribution > 0.5 or (pattern_match > 0.4 and coherence > 0.5)
