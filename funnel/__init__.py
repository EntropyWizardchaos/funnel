"""Funnel — six-layer chain for credential-bypassed knowledge submission and curation."""

from funnel.submission import Submission, ScoreStack, ConnectionReport
from funnel.living_document import LivingDocument
from funnel.chain import Chain

__version__ = "0.1.0"
__all__ = ["Submission", "ScoreStack", "ConnectionReport", "LivingDocument", "Chain"]
