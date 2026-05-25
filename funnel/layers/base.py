"""Base Layer abstraction.

Every chain layer (Mascot/Principal/DH/Professor/Staff/PoP) has the same
shape per the seed specs: receives a submission + upstream score-stack,
weighs it, produces routing + evaluation + optional connection-reports.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from funnel.submission import ConnectionReport, LayerEval, Submission, ScoreStack


@dataclass
class LayerResult:
    """One layer's full output for a submission pass."""

    eval: "LayerEval"
    route_to: list[str] = field(default_factory=list)
    connection_reports: list["ConnectionReport"] = field(default_factory=list)
    escalations: list[str] = field(default_factory=list)  # untier escalations
    aide_spawn_requests: list[dict] = field(default_factory=list)
    halt: bool = False  # if true, chain stops here (e.g., declined at Principal)
    halt_reason: str | None = None


class Layer(ABC):
    """Abstract layer interface."""

    name: str = "layer"

    @abstractmethod
    def process(self, submission: "Submission", score_stack: "ScoreStack") -> LayerResult:
        """Receive + Weigh + Produce, returning a LayerResult."""
        raise NotImplementedError
