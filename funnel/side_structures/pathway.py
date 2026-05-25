"""The Pathway — user-facing audit trail.

Per the_pathway.md: "the door is never locked, it's just specific about what it
opens for." Every layer logs its reasoning to the submission's pathway. The user
can see why their submission was routed/scored/declined where it was.

Phase 1: text rendering of submission.pathway_log.
"""

from __future__ import annotations

from funnel.submission import Submission


def render_pathway(submission: Submission) -> str:
    """Render the user-facing audit trail for a submission."""
    lines = []
    lines.append(f"Pathway log for: {submission.title}")
    lines.append(f"Submitted by: {submission.authors}")
    lines.append(f"Mascot ID: {submission.mascot_id}")
    lines.append("-" * 70)
    for event in submission.pathway_log:
        ts = event["timestamp"]
        lines.append(f"[{ts}] [{event['layer']}] {event['event']}")
        for k, v in event["detail"].items():
            lines.append(f"    {k}: {v}")
    lines.append("-" * 70)
    if submission.novelty_flagged:
        lines.append("*** NOVELTY-PROTECTION TRACK FLAG FIRED ***")
        lines.append("This submission matched the gap profile at Staff layer — routed for human review.")
    return "\n".join(lines)
