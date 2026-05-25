"""The Live Tree — user-facing visualization of the submission's traversal.

Per the_live_tree.md: bridges Pathway and Mascot. Shows the submission
flowing through the chain in real time as nodes claim/decline.

Phase 1: ASCII tree rendering. Real version: animated graph in app/web.
"""

from __future__ import annotations

from dataclasses import dataclass

from funnel.submission import ScoreStack, Submission


@dataclass
class LiveTreeRenderer:
    """Renders the Funnel's traversal as a live tree for the user."""

    def render(self, submission: Submission, score_stack: ScoreStack) -> str:
        """ASCII rendering of the chain showing where the submission went."""
        lines = []
        lines.append(f"=" * 70)
        lines.append(f"Live Tree: {submission.title}")
        lines.append(f"Submission ID: {submission.submission_id}")
        lines.append(f"=" * 70)

        for event in submission.pathway_log:
            indent = self._indent_for_layer(event["layer"])
            detail_str = self._summarize_detail(event["detail"])
            lines.append(f"{indent}├─ [{event['layer']}] {event['event']}")
            if detail_str:
                lines.append(f"{indent}│    {detail_str}")

        lines.append("=" * 70)
        return "\n".join(lines)

    def _indent_for_layer(self, layer: str) -> str:
        # Visual depth based on chain position
        depth_map = {
            "mascot": 0,
            "principal_tribunal": 2,
            "dh:": 4,
            "professor:": 6,
            "staff:": 8,
            "pop:": 10,
        }
        for prefix, depth in depth_map.items():
            if layer == prefix or layer.startswith(prefix):
                return " " * depth
        return ""

    def _summarize_detail(self, detail: dict) -> str:
        if not detail:
            return ""
        parts = []
        for k, v in list(detail.items())[:4]:  # cap at 4 fields per event
            if isinstance(v, list):
                v = v[:3]
            parts.append(f"{k}={v}")
        return ", ".join(parts)
