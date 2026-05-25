"""Structural layout of the Funnel — six-layer chain with Tribunal + side-structures.

Renders a static diagram showing:
  - The six-layer chain (Mascot -> Principal -> DH -> Professor -> Staff -> PoP)
  - Tribunal of Principals at intake (multi-claim normal)
  - Aide side-structure (Staff-spawned, routes direct to PoP)
  - Untier as escalation target from every layer
  - Bidirectional flow (equal-weight arrows per sister feedback on v3)

Outputs: funnel_layout.png in the current directory.

Run:
    python -m viz.structural_layout
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

# Color palette
COLOR_USER = ("#fff3e0", "#e65100")
COLOR_MASCOT = ("#e8f5e9", "#2e7d32")
COLOR_AI = ("#e3f2fd", "#1565c0")
COLOR_POP = ("#fce4ec", "#ad1457")
COLOR_AIDE = ("#f3e5f5", "#6a1b9a")
COLOR_UNTIER = ("#fffde7", "#f57f17")
COLOR_HUMAN_HYBRID = ("#e0f2f1", "#00695c")  # for Professor (hybrid AI+human)

DOWNSTREAM_COLOR = "#1976d2"
UPSTREAM_COLOR = "#43a047"


def draw_box(ax, cx, cy, w, h, title, subtitle, fc, ec, title_size=11, sub_size=8):
    box = FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="round,pad=0.08", fc=fc, ec=ec, linewidth=2.0,
    )
    ax.add_patch(box)
    ax.text(cx, cy + h / 2 - 0.25, title, ha="center", va="top",
            fontsize=title_size, fontweight="bold")
    if subtitle:
        ax.text(cx, cy - 0.1, subtitle, ha="center", va="center",
                fontsize=sub_size, style="italic", color="#333")


def draw_arrow(ax, x1, y1, x2, y2, color=DOWNSTREAM_COLOR, width=2.0, dashed=False, alpha=0.85):
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>", mutation_scale=16, color=color,
        linewidth=width, linestyle="dashed" if dashed else "solid",
        alpha=alpha,
    )
    ax.add_patch(arrow)


def render(output_path: str = "funnel_layout.png") -> None:
    fig, ax = plt.subplots(figsize=(20, 14))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)
    ax.axis("off")

    # Title
    ax.text(10, 13.4, "The Funnel — Six-Layer Chain Architecture",
            ha="center", fontsize=18, fontweight="bold")
    ax.text(10, 13.0, "Mascot -> Principal Tribunal -> DH -> Professor -> Staff -> PoP",
            ha="center", fontsize=11, style="italic", color="#555")

    # User
    draw_box(ax, 2.5, 12.0, 2.6, 0.8, "User", "submits work", *COLOR_USER)

    # Mascot
    draw_box(ax, 2.5, 10.5, 2.6, 0.8, "Mascot", "identity + Flight Recorder", *COLOR_MASCOT)

    # Principal Tribunal — 3 example Principals at intake (multi-claim)
    tribunal_y = 8.7
    tribunal_x = [5.0, 8.0, 11.0]
    tribunal_names = ["Science", "Ethics", "Environmental"]
    for x, name in zip(tribunal_x, tribunal_names):
        draw_box(ax, x, tribunal_y, 2.4, 0.8, f"Principal: {name}", "claims / declines", *COLOR_AI)
    # Tribunal label
    ax.text(8.0, 9.5, "Principal Tribunal (multi-claim is normal)",
            ha="center", fontsize=10, fontweight="bold", color="#1565c0")

    # Three-column layout — one chain per claiming Principal
    col_x = tribunal_x  # [5.0, 8.0, 11.0]
    dh_labels = ["DH: Physics", "DH: Bioethics", "DH: Planetary Sci."]
    prof_labels = [
        ("Professor", "Cosmology"),
        ("Professor", "Contact Ethics"),
        ("Professor", "Habitable Worlds"),
    ]
    staff_labels = [
        ("Staff AI", "Dark Matter"),
        ("Staff AI", "First-Contact"),
        ("Staff AI", "Exoplanet Env."),
    ]

    # DH layer
    dh_y = 7.1
    for x, lbl in zip(col_x, dh_labels):
        draw_box(ax, x, dh_y, 2.4, 0.7, lbl, "sub-field", *COLOR_AI)

    # Professor layer (default-present + growable)
    prof_y = 5.5
    for x, (t, s) in zip(col_x, prof_labels):
        draw_box(ax, x, prof_y, 2.4, 0.8, t, s, *COLOR_HUMAN_HYBRID, sub_size=8)
    ax.text(8.0, 6.5, "[Battlefield deployment point]", ha="center", fontsize=8,
            color="#00695c", style="italic")

    # Staff AI layer
    staff_y = 3.9
    for x, (t, s) in zip(col_x, staff_labels):
        draw_box(ax, x, staff_y, 2.4, 0.7, t, s, *COLOR_AI)

    # PoP layer
    pop_y = 2.2
    for x in col_x:
        draw_box(ax, x, pop_y, 2.4, 0.8, "PoP", "humans · verify + DISCOVER", *COLOR_POP)

    # Side-structures
    draw_box(ax, 15.5, 3.9, 3.4, 0.8, "Aide", "Staff-spawned · direct to PoP",
             *COLOR_AIDE, sub_size=8)
    draw_box(ax, 15.5, 6.5, 3.4, 1.5,
             "Untier", "human meta-layer\nNO AI parallel\nrotating Tribunal\nreceives all escalations",
             *COLOR_UNTIER, sub_size=8, title_size=12)

    # Downstream arrows (submission flow)
    draw_arrow(ax, 2.5, 11.6, 2.5, 10.9)
    # Mascot to Tribunal (fan out)
    for x in tribunal_x:
        draw_arrow(ax, 2.5, 10.1, x, 9.1, color=DOWNSTREAM_COLOR, width=1.8)
    # Tribunal to DHs (column-aligned)
    for x in col_x:
        draw_arrow(ax, x, 8.3, x, 7.45)
    # DH to Professor
    for x in col_x:
        draw_arrow(ax, x, 6.75, x, 5.9)
    # Professor to Staff
    for x in col_x:
        draw_arrow(ax, x, 5.1, x, 4.25)
    # Staff to PoP
    for x in col_x:
        draw_arrow(ax, x, 3.55, x, 2.6)

    # Staff to Aide (lateral, only from one Staff for visual clarity)
    draw_arrow(ax, 12.2, 3.9, 13.8, 3.9, color="#6a1b9a", width=1.6)
    # Aide to PoP (direct — v2 architecture)
    draw_arrow(ax, 14.5, 3.5, 12.2, 2.4, color="#6a1b9a", width=1.6)

    # Upstream connection-reports (EQUAL WEIGHT per sister feedback)
    # Render on every column so the bidirectional flow is visible everywhere
    for x in col_x:
        upstream_pairs = [
            (x, 2.6, x, 3.55),   # PoP -> Staff
            (x, 4.25, x, 5.1),   # Staff -> Professor
            (x, 5.9, x, 6.75),   # Professor -> DH
            (x, 7.45, x, 8.3),   # DH -> Principal
        ]
        for x1, y1, x2, y2 in upstream_pairs:
            draw_arrow(ax, x1 - 0.4, y1 + 0.05, x2 - 0.4, y2 - 0.05,
                       color=UPSTREAM_COLOR, width=2.0)

    # Untier escalation arrows — every layer can escalate (from rightmost column)
    for y in [tribunal_y, dh_y, prof_y, staff_y, pop_y]:
        draw_arrow(ax, 12.4, y, 13.8, 6.4, color="#f57f17", width=1.4, dashed=True, alpha=0.5)

    # Legend
    legend_x = 1.0
    legend_y = 0.8
    ax.text(legend_x, legend_y + 0.4, "Legend:", fontsize=10, fontweight="bold")

    def legend_arrow(y, color, label, width=2.0, dashed=False):
        draw_arrow(ax, legend_x, y, legend_x + 0.6, y, color=color, width=width, dashed=dashed)
        ax.text(legend_x + 0.8, y, label, fontsize=9, va="center")

    legend_arrow(legend_y + 0.05, DOWNSTREAM_COLOR, "Submission flow (downstream)")
    legend_arrow(legend_y - 0.3, UPSTREAM_COLOR, "Connection reports (upstream)")
    legend_arrow(legend_y - 0.65, "#6a1b9a", "Aide investigation channel")
    legend_arrow(legend_y - 1.0, "#f57f17", "Untier escalation", dashed=True)

    # Save
    plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="white")
    print(f"Saved layout to {output_path}")
    plt.close(fig)


def main() -> None:
    render()


if __name__ == "__main__":
    main()
