"""Render a submission's actual traversal as a highlighted path on the layout.

Takes a Submission with a populated pathway_log + ScoreStack and draws which
layers it touched, color-coded by verdict/flags.

Run:
    python -m viz.flow_trace   # uses SPARC submission by default
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from funnel.submission import ScoreStack, Submission


COLOR_ACTIVE = ("#fff59d", "#f57f17")   # touched — yellow
COLOR_CONFIRM = ("#c8e6c9", "#2e7d32")  # PoP confirmed — green
COLOR_NOVEL = ("#f8bbd0", "#c2185b")    # novelty-flagged — pink
COLOR_CHALLENGE = ("#ffcdd2", "#c62828") # PoP challenged — red
COLOR_INACTIVE = ("#f5f5f5", "#bdbdbd")  # not touched — gray


def render_trace(
    submission: Submission,
    score_stack: ScoreStack,
    output_path: str = "funnel_trace.png",
) -> None:
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis("off")

    ax.text(7, 9.5, "Submission Trace", ha="center", fontsize=16, fontweight="bold")
    ax.text(7, 9.15, submission.title[:80], ha="center", fontsize=9, style="italic")

    layers_touched = {e["layer"] for e in submission.pathway_log}

    def color_for(layer_name: str) -> tuple[str, str]:
        if layer_name not in layers_touched:
            return COLOR_INACTIVE
        eval_ = score_stack.by_layer(layer_name)
        if eval_ is None:
            return COLOR_ACTIVE
        if "novelty_protection_track" in eval_.flags:
            return COLOR_NOVEL
        if eval_.layer.startswith("pop:"):
            verdict = eval_.extras.get("verdict")
            if verdict == "confirm":
                return COLOR_CONFIRM
            if verdict == "challenge":
                return COLOR_CHALLENGE
        return COLOR_ACTIVE

    def draw_box(cx, cy, w, h, title, sub, fc, ec):
        box = FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle="round,pad=0.08",
                             fc=fc, ec=ec, linewidth=2.0)
        ax.add_patch(box)
        ax.text(cx, cy + h/2 - 0.22, title, ha="center", va="top",
                fontsize=10, fontweight="bold")
        if sub:
            ax.text(cx, cy - 0.05, sub, ha="center", va="center",
                    fontsize=7, style="italic", color="#333")

    # Chain layers in order from the score-stack
    y_positions = [8.0, 6.7, 5.4, 4.1, 2.8, 1.5]
    layer_pretty_names = {
        "mascot": ("Mascot", "identity"),
        "principal_tribunal": ("Principal Tribunal", "field claim"),
    }

    # Walk the score stack and draw each layer
    cx = 7.0
    for i, eval_ in enumerate(score_stack.evals):
        if i >= len(y_positions):
            break
        cy = y_positions[i]
        fc, ec = color_for(eval_.layer)
        title = self_label(eval_.layer)
        sub = f"score={eval_.score:.2f}"
        if eval_.flags:
            sub += f"\n[{', '.join(eval_.flags)[:30]}]"
        draw_box(cx, cy, 6.0, 0.95, title, sub, fc, ec)

        # Connect to previous layer
        if i > 0:
            prev_y = y_positions[i - 1]
            arrow = FancyArrowPatch((cx, prev_y - 0.48), (cx, cy + 0.48),
                                     arrowstyle="-|>", mutation_scale=14,
                                     color="#555", linewidth=1.8)
            ax.add_patch(arrow)

    # Legend
    ax.text(0.5, 0.9, "Color key:", fontsize=9, fontweight="bold")
    legend_items = [
        (COLOR_ACTIVE, "touched (standard pass)"),
        (COLOR_NOVEL, "novelty-flagged at Staff"),
        (COLOR_CONFIRM, "PoP CONFIRMED"),
        (COLOR_CHALLENGE, "PoP challenged"),
        (COLOR_INACTIVE, "not touched"),
    ]
    for i, ((fc, ec), label) in enumerate(legend_items):
        box = FancyBboxPatch((0.5, 0.55 - i*0.18), 0.4, 0.13, boxstyle="round,pad=0.02",
                              fc=fc, ec=ec, linewidth=1.5)
        ax.add_patch(box)
        ax.text(1.0, 0.62 - i*0.18, label, fontsize=8, va="center")

    plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="white")
    print(f"Saved trace to {output_path}")
    plt.close(fig)


def self_label(layer_id: str) -> str:
    """Make a chain-position label from a layer identifier."""
    if layer_id == "mascot":
        return "1. Mascot"
    if layer_id == "principal_tribunal":
        return "2. Principal Tribunal"
    if layer_id.startswith("dh:"):
        return f"3. DH: {layer_id.split(':')[-1]}"
    if layer_id.startswith("professor:"):
        return f"4. Professor: {layer_id.split(':')[-1]}"
    if layer_id.startswith("staff:"):
        return f"5. Staff AI: {layer_id.split(':')[-1]}"
    if layer_id.startswith("pop:"):
        return f"6. PoP: {layer_id.split(':')[-1]}"
    return layer_id


def main() -> None:
    """Render the SPARC trace by default."""
    from examples.sparc_submission import build_chain, build_sparc_submission

    chain = build_chain()
    submission = build_sparc_submission()
    result = chain.submit(submission)
    render_trace(submission, result.score_stack, output_path="funnel_trace_sparc.png")


if __name__ == "__main__":
    main()
