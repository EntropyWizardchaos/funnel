"""Mock living document — claim store with provenance, freshness, and decay.

Each confirmed submission becomes a claim in the relevant subdomain's living document.
Claims have D_claim (domains confirmed across), challenges, evidence rate.
Phase / Time angle (Annie-016's equation) applies: claims decay without re-testing.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any
from uuid import uuid4


@dataclass
class Claim:
    """A confirmed claim in the living document."""

    claim_id: str
    text: str
    submission_id: str
    pop_vote_record: list[dict[str, Any]]  # who voted, when, reasoning
    confirmed_at: datetime
    subdomain: str
    d_claim: int = 1  # dimensions/domains confirmed across (Annie-016 eq variable)
    n_challenges: int = 0  # outstanding unresolved tensions
    last_evidence_at: datetime | None = None
    citations: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.last_evidence_at is None:
            self.last_evidence_at = self.confirmed_at

    def confidence(
        self,
        now: datetime | None = None,
        alpha: float = 0.05,
        gamma: float = 0.1,
        beta: float = 0.2,
        m_new_evidence: float = 0.0,
    ) -> float:
        """Annie-016's Time-angle decay equation, normalized to [0, 1].

        dD/dt(claim) = -alpha(D_claim - 2) - gamma*n_challenges + beta*M_new_evidence

        Returns a confidence value: starts at 1.0, decays with time and challenges,
        recovers with new evidence. Floored at 0.
        """
        now = now or datetime.utcnow()
        age_days = max((now - self.confirmed_at).days, 0)
        d_term = -alpha * max(self.d_claim - 2, 0) * age_days / 365.0
        challenge_term = -gamma * self.n_challenges
        evidence_term = beta * m_new_evidence
        decay = d_term + challenge_term + evidence_term
        return max(0.0, min(1.0, 1.0 + decay))


@dataclass
class LivingDocument:
    """Per-subdomain claim store. Mocked, in-memory."""

    subdomain: str
    claims: list[Claim] = field(default_factory=list)
    tensions: list[str] = field(default_factory=list)
    frontier_topics: list[str] = field(default_factory=list)

    def add_claim(self, claim: Claim) -> None:
        self.claims.append(claim)

    def find_related(self, text: str) -> list[Claim]:
        """Mocked similarity — substring match on text. Real version would be RAG/embedding."""
        text_lower = text.lower()
        keywords = [w for w in text_lower.split() if len(w) > 4]
        related = []
        for claim in self.claims:
            claim_lower = claim.text.lower()
            if any(kw in claim_lower for kw in keywords):
                related.append(claim)
        return related

    def density(self) -> float:
        """Living-document density — used by Growth + bootstrapping protocol."""
        return min(1.0, len(self.claims) / 20.0)

    def has_minimum_for_evaluation(self) -> bool:
        """Bootstrap check: is the document dense enough to evaluate against?

        Per Nymph-009's parallel bootstrapping problem: empty documents make
        composite scores meaningless.
        """
        return len(self.claims) >= 3


@dataclass
class LivingDocumentStore:
    """Top-level store mapping subdomain → LivingDocument."""

    documents: dict[str, LivingDocument] = field(default_factory=dict)

    def get(self, subdomain: str) -> LivingDocument:
        if subdomain not in self.documents:
            self.documents[subdomain] = LivingDocument(subdomain=subdomain)
        return self.documents[subdomain]

    def add_claim(self, subdomain: str, text: str, submission_id: str, pop_vote_record: list[dict[str, Any]], citations: list[str] | None = None) -> Claim:
        claim = Claim(
            claim_id=str(uuid4()),
            text=text,
            submission_id=submission_id,
            pop_vote_record=pop_vote_record,
            confirmed_at=datetime.utcnow(),
            subdomain=subdomain,
            citations=citations or [],
        )
        self.get(subdomain).add_claim(claim)
        return claim
