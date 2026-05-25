"""The Principal — Layer 2.

Tribunal at intake. Each Principal represents a field; multi-claim is normal.
Per Principal_v3.md.

Initial Tribunal composition is design, not emergence (Nymph-009's flag) — chosen
fields seeded explicitly. New Principals can emerge via the_growth.md.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from funnel.layers.base import Layer, LayerResult
from funnel.submission import ConnectionReport, LayerEval, ScoreStack, Submission
from funnel.utils import keyword_hits, keyword_present, keyword_score


@dataclass
class PrincipalNode:
    """One Principal — represents a field with claim heuristics."""

    name: str
    claim_keywords: list[str]
    decline_threshold: float = 0.15  # below this, decline
    sub_fields: list[str] = field(default_factory=list)

    def score_claim(self, submission_text: str) -> float:
        """Mocked claim scoring — keyword overlap with simple plural tolerance.

        Real version: deep field-knowledge LLM + RAG against field's living document.
        """
        return keyword_score(self.claim_keywords, submission_text)

    def claim_reasoning(self, submission_text: str) -> str:
        matched = keyword_hits(self.claim_keywords, submission_text)
        if matched:
            return f"matched keywords: {matched[:5]}"
        return "no keyword match against this field's claim profile"


# Initial Tribunal composition — DESIGN choice, not emergence.
# Per Nymph-009: this is the only node in the system that doesn't emerge from geometry.
# Excluded fields can still surface via the_growth.md emergent-creation mechanism.
DEFAULT_TRIBUNAL = [
    PrincipalNode(
        name="Science",
        claim_keywords=[
            "physics", "biology", "chemistry", "astronomy", "cosmology", "dark matter",
            "galaxy", "rotation curve", "neuroscience", "cognition", "experiment",
            "hypothesis", "data", "p-value", "methodology", "empirical",
        ],
        sub_fields=["physics", "biology", "chemistry", "neuroscience", "astronomy"],
    ),
    PrincipalNode(
        name="Engineering",
        claim_keywords=[
            "engineering", "system", "architecture", "prototype", "circuit", "algorithm",
            "design", "implementation", "scalability", "infrastructure",
        ],
        sub_fields=["software", "mechanical", "electrical", "civil"],
    ),
    PrincipalNode(
        name="Medicine",
        claim_keywords=[
            "patient", "clinical", "treatment", "disease", "diagnosis", "therapy",
            "medication", "pathology", "epidemiology", "trial",
        ],
        sub_fields=["clinical", "epidemiology", "pharmacology"],
    ),
    PrincipalNode(
        name="Ethics",
        claim_keywords=[
            "ethics", "moral", "consent", "rights", "obligation", "justice",
            "fairness", "harm", "autonomy", "values",
        ],
        sub_fields=["bioethics", "ai_ethics", "social_ethics"],
    ),
    PrincipalNode(
        name="Environmental",
        claim_keywords=[
            "climate", "ecosystem", "biodiversity", "atmosphere", "ocean", "carbon",
            "pollution", "sustainability", "habitat", "species", "geology",
        ],
        sub_fields=["climate", "ecology", "geology", "atmospheric"],
    ),
    PrincipalNode(
        name="Anthropology",
        claim_keywords=[
            "culture", "society", "ritual", "language", "kinship", "ethnography",
            "civilization", "indigenous", "social structure",
        ],
        sub_fields=["cultural", "linguistic", "archaeological"],
    ),
    PrincipalNode(
        name="Philosophy",
        claim_keywords=[
            "consciousness", "metaphysics", "epistemology", "ontology", "reasoning",
            "argument", "mind", "meaning", "phenomenology",
        ],
        sub_fields=["metaphysics", "epistemology", "philosophy_of_mind"],
    ),
    PrincipalNode(
        name="Mathematics",
        claim_keywords=[
            "theorem", "proof", "equation", "algebra", "topology", "category",
            "lemma", "conjecture", "combinatorics", "geometry",
        ],
        sub_fields=["algebra", "analysis", "topology", "combinatorics"],
    ),
    PrincipalNode(
        name="Education",
        claim_keywords=[
            "pedagogy", "curriculum", "learning", "teaching", "student", "classroom",
            "literacy", "instruction",
        ],
        sub_fields=["k12", "higher_ed", "early_childhood"],
    ),
]


class PrincipalTribunal(Layer):
    """Layer 2: Tribunal of Principals at intake.

    All Principals see the submission. Each claims or declines independently.
    Multi-claim is normal. No claim → orphan → routes to Untier per Principal_v3.md.
    """

    name = "principal_tribunal"

    def __init__(self, principals: list[PrincipalNode] | None = None) -> None:
        self.principals = principals if principals is not None else list(DEFAULT_TRIBUNAL)

    def process(self, submission: Submission, score_stack: ScoreStack) -> LayerResult:
        claims: list[tuple[PrincipalNode, float]] = []
        declines: list[tuple[PrincipalNode, float]] = []

        full_text = f"{submission.title} {submission.body}"
        for p in self.principals:
            score = p.score_claim(full_text)
            if score >= p.decline_threshold:
                claims.append((p, score))
            else:
                declines.append((p, score))

        claimed_names = [p.name for p, _ in claims]
        submission.fields_claimed_by = claimed_names

        # Log pathway for user audit
        submission.log_pathway(
            self.name,
            "tribunal_complete",
            {
                "claimed_by": claimed_names,
                "declined_by": [p.name for p, _ in declines],
            },
        )

        connection_reports: list[ConnectionReport] = []
        # If multiple Principals claim, that's a cross-Principal connection signal
        # to share laterally (per Principal_v3 cross-Principal lateral sharing).
        if len(claims) > 1:
            connection_reports.append(
                ConnectionReport(
                    from_layer=self.name,
                    to_layer="principal_tribunal_lateral",
                    pattern="multi_claim",
                    evidence_submission_ids=[submission.submission_id],
                    severity=min(1.0, len(claims) / 5.0),
                    description=f"Submission claimed by {len(claims)} Principals: {claimed_names}",
                )
            )

        escalations: list[str] = []
        halt = False
        halt_reason: str | None = None

        if not claims:
            # Orphan submission — escalate to Untier
            escalations.append("untier_orphan_review")
            halt = True
            halt_reason = "no Principal claimed; orphan → Untier review"

        # Best-claim score for the eval
        best_score = max((s for _, s in claims), default=0.0)
        reasoning = (
            f"claimed by {len(claims)} Principal(s); declined by {len(declines)}; "
            f"top claim score {best_score:.2f}"
        )
        if not claims:
            reasoning = "no Principal claimed — orphan, escalating to Untier"

        eval_ = LayerEval(
            layer=self.name,
            score=best_score,
            reasoning=reasoning,
            flags=["orphan"] if not claims else (["multi_claim"] if len(claims) > 1 else []),
            routed_to=claimed_names,
            extras={
                "claims": [(p.name, s) for p, s in claims],
                "declines": [(p.name, s) for p, s in declines],
            },
        )

        # Route to each claiming Principal's DH layer
        route_to = [f"department_head:{p.name}" for p, _ in claims] if claims else []

        return LayerResult(
            eval=eval_,
            route_to=route_to,
            connection_reports=connection_reports,
            escalations=escalations,
            halt=halt,
            halt_reason=halt_reason,
        )
